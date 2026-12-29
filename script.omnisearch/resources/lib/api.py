"""OmniSearch HTTP API client built on Python stdlib urllib. No Kodi imports.

Handles:
- Automatic HTTP -> HTTPS redirect resolution via GET /health before POST /login
- Session cookie authentication (POST /login) with persistent cookie storage (never stores passwords)
- Transparent re-authentication on HTTP 401
- Servers running with or without authentication enabled
- All semantic search, discovery, detail, cross-library similarity, cover proxy,
  and Hermes recommendation / background download endpoints.
"""

import html
import http.cookiejar
import json
import os
import re
import ssl
import threading
import time
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import HTTPCookieProcessor, HTTPRedirectHandler, HTTPSHandler, Request, build_opener

from .config import normalise_url

USER_AGENT = 'OmniSearch-Kodi/1.0.0'
_LOGIN_ERR_RE = re.compile(r'class=["\']login-error["\'][^>]*>(.*?)</div>', re.DOTALL | re.IGNORECASE)
_TAG_RE = re.compile(r'<[^>]+>')


class ApiError(Exception):
    """Base error for OmniSearch API calls."""

    def __init__(self, message, status=None):
        super().__init__(message)
        self.status = status


class NotConfigured(ApiError):
    """Server URL is missing."""


class Unreachable(ApiError):
    """DNS, TCP, timeout, or TLS failure."""


class AuthError(ApiError):
    """Missing or rejected credentials."""


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def _build_ssl_context(verify_ssl=True):
    if not verify_ssl:
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        return ctx
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return ssl.create_default_context()


def _extract_login_error(body_text):
    m = _LOGIN_ERR_RE.search(body_text or '')
    if not m:
        return ''
    text = html.unescape(_TAG_RE.sub(' ', m.group(1)))
    return ' '.join(text.split()).strip()


def _extract_json_error(body_bytes, fallback):
    try:
        data = json.loads(body_bytes.decode('utf-8', errors='replace'))
        if isinstance(data, dict):
            err = data.get('error')
            if isinstance(err, dict) and err.get('message'):
                return str(err['message'])
            if err:
                return str(err)
    except Exception:
        pass
    return fallback


class OmniSearchClient:
    """Thread-safe REST client for an OmniSearch server."""

    def __init__(self, server_url, username='', password='', timeout=15,
                 hermes_timeout=240, verify_ssl=True, session_path=None):
        self.configured_url = normalise_url(server_url)
        self.active_url = self.configured_url
        self.username = (username or '').strip()
        self.password = password or ''
        self.timeout = max(5, int(timeout or 15))
        self.hermes_timeout = max(30, int(hermes_timeout or 240))
        self.verify_ssl = bool(verify_ssl)
        self.session_path = session_path

        self._lock = threading.Lock()
        self._auth_lock = threading.Lock()
        self._resolved = False
        self._jar = http.cookiejar.CookieJar()
        self._ssl_ctx = _build_ssl_context(self.verify_ssl)
        self._opener = build_opener(
            HTTPSHandler(context=self._ssl_ctx),
            HTTPCookieProcessor(self._jar),
        )
        self._no_redirect_opener = build_opener(
            HTTPSHandler(context=self._ssl_ctx),
            HTTPCookieProcessor(self._jar),
            _NoRedirect(),
        )
        self._load_session()

    def configured(self):
        return bool(self.configured_url)

    def _redact(self, text):
        s = str(text or '')
        if self.password:
            s = s.replace(self.password, '***')
        return s

    # ---------------- Persistent Session Cookie ----------------

    def _load_session(self):
        if not self.session_path or not self.configured_url:
            return
        try:
            with open(self.session_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            if not isinstance(data, dict):
                return
            if data.get('configured_url') != self.configured_url:
                return
            if (data.get('username') or '').lower() != self.username.lower():
                return
            expires = data.get('expires')
            if expires and float(expires) <= time.time() + 60:
                return
            if data.get('active_url'):
                self.active_url = normalise_url(data['active_url'])
                self._resolved = True
            name = data.get('cookie_name')
            value = data.get('cookie_value')
            domain = data.get('domain')
            if name and value and domain:
                cookie = http.cookiejar.Cookie(
                    version=0,
                    name=name,
                    value=value,
                    port=None,
                    port_specified=False,
                    domain=domain,
                    domain_specified=False,
                    domain_initial_dot=domain.startswith('.'),
                    path=data.get('path') or '/',
                    path_specified=True,
                    secure=bool(data.get('secure', False)),
                    expires=int(expires) if expires else None,
                    discard=False,
                    comment=None,
                    comment_url=None,
                    rest={'HttpOnly': None},
                    rfc2109=False,
                )
                self._jar.set_cookie(cookie)
        except Exception:
            pass

    def _save_session(self):
        if not self.session_path:
            return
        chosen = None
        for c in self._jar:
            if c.name == 'omnisearch_session' or chosen is None:
                chosen = c
        if not chosen:
            return
        payload = {
            'configured_url': self.configured_url,
            'active_url': self.active_url,
            'username': self.username.lower(),
            'cookie_name': chosen.name,
            'cookie_value': chosen.value,
            'domain': chosen.domain,
            'path': chosen.path,
            'secure': bool(chosen.secure),
            'expires': chosen.expires,
        }
        try:
            parent = os.path.dirname(self.session_path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            tmp = self.session_path + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as f:
                json.dump(payload, f)
            os.replace(tmp, self.session_path)
        except Exception:
            pass

    def clear_session(self):
        with self._auth_lock:
            self._jar.clear()
            self._resolved = False
            self.active_url = self.configured_url
            if self.session_path and os.path.exists(self.session_path):
                try:
                    os.remove(self.session_path)
                except OSError:
                    pass

    def _has_session_cookie(self):
        return any(c.name == 'omnisearch_session' for c in self._jar)

    # ---------------- Transport & Auth ----------------

    def resolve_base_url(self, force=False):
        """Follow any HTTP->HTTPS redirect via GET /health so POST /login hits the canonical origin."""
        if not self.configured_url:
            raise NotConfigured('OmniSearch server URL is not set. Open Settings to configure it.')
        with self._lock:
            if self._resolved and not force:
                return self.active_url
        req = Request(self.configured_url + '/health', headers={'User-Agent': USER_AGENT})
        try:
            with self._opener.open(req, timeout=self.timeout) as resp:
                final_url = resp.geturl()
                parsed = urlsplit(final_url)
                if parsed.scheme and parsed.netloc:
                    origin = '%s://%s' % (parsed.scheme, parsed.netloc)
                    with self._lock:
                        self.active_url = origin
                        self._resolved = True
                return self.active_url
        except HTTPError as exc:
            # Even if /health isn't 200, keep final URL if redirected
            final_url = getattr(exc, 'url', '') or ''
            parsed = urlsplit(final_url)
            if parsed.scheme and parsed.netloc:
                with self._lock:
                    self.active_url = '%s://%s' % (parsed.scheme, parsed.netloc)
                    self._resolved = True
                return self.active_url
            raise ApiError('Server returned HTTP %s on /health' % exc.code, status=exc.code)
        except URLError as exc:
            raise Unreachable('Could not reach %s: %s' % (self.configured_url, self._redact(exc.reason)))
        except Exception as exc:
            raise Unreachable('Connection failed: %s' % self._redact(exc))

    def login(self, force=False):
        """Authenticate with POST /login and store the session cookie."""
        base = self.resolve_base_url(force=force)
        with self._auth_lock:
            if not force and self._has_session_cookie():
                return True
            if not self.username or not self.password:
                raise AuthError('Username and password are required. Enter them in Add-on Settings.', status=401)
            self._jar.clear()
            body = urlencode({
                'username': self.username,
                'password': self.password,
                'next': '/',
            }).encode('utf-8')
            req = Request(
                base + '/login',
                data=body,
                headers={
                    'User-Agent': USER_AGENT,
                    'Content-Type': 'application/x-www-form-urlencoded',
                    'Accept': 'text/html,application/json',
                },
                method='POST',
            )
            try:
                with self._no_redirect_opener.open(req, timeout=self.timeout) as resp:
                    status = resp.getcode()
                    raw = resp.read().decode('utf-8', errors='replace')
            except HTTPError as exc:
                status = exc.code
                if status in (301, 302, 303, 307, 308):
                    location = exc.headers.get('Location') or ''
                    # A redirect away from /login (typically "/") with session cookie means success.
                    if self._has_session_cookie() and '/login' not in location:
                        self._save_session()
                        return True
                    # If redirected across schemes/hosts, follow once cleanly
                    if location.startswith('http://') or location.startswith('https://'):
                        parsed = urlsplit(location)
                        if parsed.scheme and parsed.netloc and parsed.path.rstrip('/') == '/login':
                            with self._lock:
                                self.active_url = '%s://%s' % (parsed.scheme, parsed.netloc)
                                self._resolved = True
                            return self.login(force=True)
                    if self._has_session_cookie():
                        self._save_session()
                        return True
                raw = exc.read().decode('utf-8', errors='replace')
                err_msg = _extract_login_error(raw) or ('Sign-in failed (HTTP %s).' % status)
                raise AuthError(err_msg, status=status)
            except URLError as exc:
                raise Unreachable('Could not reach %s: %s' % (base, self._redact(exc.reason)))
            except Exception as exc:
                raise Unreachable('Sign-in failed: %s' % self._redact(exc))

            if self._has_session_cookie():
                self._save_session()
                return True

            err_msg = _extract_login_error(raw) or 'Invalid username or password.'
            raise AuthError(err_msg, status=401)

    def _raw_request(self, method, path, params=None, json_body=None, timeout=None,
                     retry_auth=True, expect_json=True):
        base = self.resolve_base_url()
        url = base + path
        if params:
            clean_params = {k: v for k, v in params.items() if v is not None and v != ''}
            if clean_params:
                url += ('&' if '?' in url else '?') + urlencode(clean_params)

        data = None
        headers = {'User-Agent': USER_AGENT}
        if expect_json:
            headers['Accept'] = 'application/json'
        if json_body is not None:
            data = json.dumps(json_body).encode('utf-8')
            headers['Content-Type'] = 'application/json'

        # Proactively sign in if credentials are configured and we don't have a cookie yet
        if retry_auth and self.username and self.password and not self._has_session_cookie():
            self.login()

        req = Request(url, data=data, headers=headers, method=method)
        req_timeout = timeout or self.timeout
        try:
            with self._opener.open(req, timeout=req_timeout) as resp:
                raw = resp.read()
                ctype = resp.headers.get('Content-Type', '')
                # Guard against unexpected redirect to HTML /login page
                final_path = urlsplit(resp.geturl()).path or ''
                if final_path == '/login':
                    if retry_auth:
                        self.login(force=True)
                        return self._raw_request(
                            method, path, params=params, json_body=json_body,
                            timeout=timeout, retry_auth=False, expect_json=expect_json,
                        )
                    raise AuthError('Authentication required.', status=401)
                if not expect_json:
                    return raw, ctype
                try:
                    return json.loads(raw.decode('utf-8'))
                except ValueError as exc:
                    raise ApiError('Invalid JSON response from %s: %s' % (path, exc))
        except HTTPError as exc:
            raw_err = b''
            try:
                raw_err = exc.read()
            except Exception:
                pass
            if exc.code == 401 and retry_auth:
                if self.username and self.password:
                    self.login(force=True)
                    return self._raw_request(
                        method, path, params=params, json_body=json_body,
                        timeout=timeout, retry_auth=False, expect_json=expect_json,
                    )
                raise AuthError(
                    'This OmniSearch server requires authentication. Enter your username and password in Settings.',
                    status=401,
                )
            msg = _extract_json_error(raw_err, 'Server returned HTTP %s for %s' % (exc.code, path))
            if exc.code == 401:
                raise AuthError(msg, status=401)
            raise ApiError(self._redact(msg), status=exc.code)
        except URLError as exc:
            raise Unreachable('Could not reach %s: %s' % (base, self._redact(exc.reason)))
        except TimeoutError:
            raise Unreachable('Request timed out after %ss.' % req_timeout)
        except ApiError:
            raise
        except Exception as exc:
            raise ApiError(self._redact(exc))

    # ---------------- Public API Methods ----------------

    def health(self):
        base = self.resolve_base_url(force=True)
        req = Request(base + '/health', headers={'User-Agent': USER_AGENT})
        try:
            with self._opener.open(req, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode('utf-8'))
        except Exception as exc:
            raise Unreachable('Health check failed: %s' % self._redact(exc))

    def auth_me(self):
        return self._raw_request('GET', '/api/auth/me')

    def status(self):
        return self._raw_request('GET', '/api/status')

    def discover(self, n=6, genre=''):
        params = {'n': int(n)}
        if genre:
            params['genre'] = genre
        return self._raw_request('GET', '/api/discover', params=params)

    def search(self, query, k=12, sources=None):
        params = {'q': query, 'k': int(k)}
        if sources:
            params['sources'] = ','.join(sources) if isinstance(sources, (list, tuple, set)) else str(sources)
        return self._raw_request('GET', '/api/search', params=params)

    def detail(self, source, idx):
        return self._raw_request('GET', '/api/detail/%s/%d' % (quote(str(source), safe=''), int(idx)))

    def more_like(self, source, idx, k=10):
        return self._raw_request(
            'GET',
            '/api/more_like/%s/%d' % (quote(str(source), safe=''), int(idx)),
            params={'k': int(k)},
        )

    def fetch_cover(self, cover_path):
        if not cover_path:
            return b'', ''
        path = cover_path if cover_path.startswith('/') else '/' + cover_path
        return self._raw_request('GET', path, timeout=self.timeout, expect_json=False)

    def hermes_status(self):
        return self._raw_request('GET', '/api/hermes/status')

    def hermes_recommend(self, payload):
        return self._raw_request(
            'POST',
            '/api/hermes/recommend',
            json_body=payload,
            timeout=self.hermes_timeout,
        )

    def hermes_download(self, title, creator='', year=None, category='movies', media_type=''):
        body = {
            'title': title,
            'creator': creator or '',
            'year': year,
            'category': category,
            'mediaType': media_type or '',
        }
        return self._raw_request('POST', '/api/hermes/download', json_body=body, timeout=30)

    def hermes_downloads(self):
        return self._raw_request('GET', '/api/hermes/downloads')

    def hermes_stop_download(self, run_id):
        return self._raw_request(
            'POST',
            '/api/hermes/downloads/%s/stop' % quote(str(run_id), safe=''),
            json_body={},
        )

    def hermes_delete_download(self, run_id):
        return self._raw_request(
            'DELETE',
            '/api/hermes/downloads/%s' % quote(str(run_id), safe=''),
        )

    def hermes_clear_downloads(self):
        return self._raw_request('POST', '/api/hermes/downloads/clear', json_body={})
