"""Unit tests for script.omnisearch (pure Python, no Kodi runtime needed).

Covers:
- Settings schema, defaults, URL normalization, and zero-credential audit
- OmniSearchClient HTTP->HTTPS redirect handling, cookie login, auto re-login on 401,
  error redaction, search/discover/detail/more_like/cover/Hermes endpoints
- StateStore (saved queue & recent searches) and CoverCache (download, lookup, clear)
- XML skin & settings.xml validity
"""

import http.server
import json
import os
import re
import socketserver
import sys
import tempfile
import threading
import unittest
import xml.etree.ElementTree as ET
from urllib.parse import parse_qs, urlsplit

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ADDON_DIR = os.path.join(ROOT, 'script.omnisearch')
sys.path.insert(0, ADDON_DIR)

from resources.lib import api, cache, config  # noqa: E402


class _MockOmniHandler(http.server.BaseHTTPRequestHandler):
    valid_user = 'alice'
    valid_pass = 'secret-pass'
    valid_cookie = 'tok-12345'
    require_auth = True
    last_hermes_payload = None
    last_download_payload = None
    downloads = []

    def log_message(self, format, *args):
        pass

    def _send_json(self, code, obj, extra_headers=None):
        body = json.dumps(obj).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        if extra_headers:
            for k, v in extra_headers.items():
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def _is_authed(self):
        if not self.require_auth:
            return True
        cookie = self.headers.get('Cookie') or ''
        return ('omnisearch_session=' + self.valid_cookie) in cookie

    def do_GET(self):
        parsed = urlsplit(self.path)
        path = parsed.path
        qs = parse_qs(parsed.query)

        if path == '/health':
            self._send_json(200, {'ok': True})
            return

        if not self._is_authed():
            self._send_json(401, {'ok': False, 'error': 'Authentication required'})
            return

        if path == '/api/auth/me':
            self._send_json(200, {'authenticated': True, 'user': self.valid_user})
        elif path == '/api/status':
            self._send_json(200, {
                'total': 15,
                'sources': {
                    'audiobooks': {'online': True, 'count': 5},
                    'movies': {'online': True, 'count': 6},
                    'music': {'online': True, 'count': 4},
                },
                'hermes': {'online': True, 'configured': True, 'model': 'hermes-agent'},
            })
        elif path == '/api/discover':
            self._send_json(200, {
                'shelves': {
                    'audiobooks': [{'uid': 'audiobooks:1', 'source': 'audiobooks', 'idx': 1, 'title': 'Dune'}],
                    'movies': [{'uid': 'movies:2', 'source': 'movies', 'idx': 2, 'title': 'Blade Runner'}],
                    'music': [],
                },
                'topGenres': ['Science Fiction', 'Drama'],
            })
        elif path == '/api/search':
            q = (qs.get('q') or [''])[0]
            self._send_json(200, {
                'query': q,
                'totalMs': 42.5,
                'results': [
                    {'uid': 'audiobooks:1', 'source': 'audiobooks', 'idx': 1, 'title': 'Neuromancer', 'score': 0.82, 'matchPct': 82},
                ],
                'bySource': {'audiobooks': []},
            })
        elif path == '/api/detail/audiobooks/1':
            self._send_json(200, {
                'uid': 'audiobooks:1', 'source': 'audiobooks', 'idx': 1,
                'title': 'Neuromancer', 'description': 'Classic cyberpunk novel.',
            })
        elif path == '/api/more_like/audiobooks/1':
            self._send_json(200, {
                'seed': {'uid': 'audiobooks:1', 'source': 'audiobooks', 'idx': 1, 'title': 'Neuromancer'},
                'results': [{'uid': 'movies:2', 'source': 'movies', 'idx': 2, 'title': 'Blade Runner', 'score': 0.77, 'matchPct': 77}],
                'bySource': {'movies': [{'uid': 'movies:2', 'source': 'movies', 'idx': 2, 'title': 'Blade Runner'}]},
            })
        elif path == '/api/hermes/downloads':
            self._send_json(200, {'ok': True, 'jobs': list(self.downloads), 'activeCount': sum(1 for j in self.downloads if j.get('active'))})
        elif path.startswith('/media/movies/covers/'):
            blob = b'RIFF\x10\x00\x00\x00WEBPVP8 fake'
            self.send_response(200)
            self.send_header('Content-Type', 'image/webp')
            self.send_header('Content-Length', str(len(blob)))
            self.end_headers()
            self.wfile.write(blob)
        else:
            self._send_json(404, {'error': 'Not found'})

    def do_POST(self):
        parsed = urlsplit(self.path)
        path = parsed.path
        length = int(self.headers.get('Content-Length') or 0)
        raw = self.rfile.read(length)

        if path == '/login':
            form = parse_qs(raw.decode('utf-8'))
            user = (form.get('username') or [''])[0]
            pw = (form.get('password') or [''])[0]
            if user.lower() == self.valid_user and pw == self.valid_pass:
                self.send_response(302)
                self.send_header('Location', '/')
                self.send_header('Set-Cookie', 'omnisearch_session=%s; HttpOnly; Path=/' % self.valid_cookie)
                self.end_headers()
            else:
                html_err = b'<div class="login-error" role="alert">Invalid username or password.</div>'
                self.send_response(200)
                self.send_header('Content-Type', 'text/html')
                self.send_header('Content-Length', str(len(html_err)))
                self.end_headers()
                self.wfile.write(html_err)
            return

        if not self._is_authed():
            self._send_json(401, {'ok': False, 'error': 'Authentication required'})
            return

        body = json.loads(raw.decode('utf-8') or '{}')
        if path == '/api/hermes/recommend':
            _MockOmniHandler.last_hermes_payload = body
            self._send_json(200, {
                'ok': True,
                'intro': 'Great cyberpunk picks.',
                'libraryCheck': 'Verified against Jellyfin.',
                'recommendations': [{
                    'title': 'Ghost in the Shell',
                    'creator': 'Mamoru Oshii',
                    'year': 1995,
                    'category': 'movies',
                    'mediaType': 'movie',
                    'reason': 'Essential philosophical cyberpunk.',
                }],
                'message': '1. **Ghost in the Shell**',
                'elapsedMs': 1200,
                'categories': ['movies'],
            })
        elif path == '/api/hermes/download':
            _MockOmniHandler.last_download_payload = body
            job = {
                'runId': 'run_abc123',
                'title': body['title'],
                'creator': body.get('creator', ''),
                'year': body.get('year'),
                'category': body.get('category', 'movies'),
                'mediaType': body.get('mediaType', 'movie'),
                'status': 'running',
                'output': '',
                'error': '',
                'createdAt': 1700000000.0,
                'updatedAt': 1700000000.0,
                'active': True,
            }
            _MockOmniHandler.downloads = [job]
            self._send_json(202, {'ok': True, 'job': job})
        elif path == '/api/hermes/downloads/run_abc123/stop':
            for j in _MockOmniHandler.downloads:
                if j['runId'] == 'run_abc123':
                    j['status'] = 'stopped'
                    j['active'] = False
            self._send_json(200, {'ok': True})
        elif path == '/api/hermes/downloads/clear':
            before = len(_MockOmniHandler.downloads)
            _MockOmniHandler.downloads = [j for j in _MockOmniHandler.downloads if j.get('active')]
            self._send_json(200, {'ok': True, 'cleared': before - len(_MockOmniHandler.downloads)})
        else:
            self._send_json(404, {'error': 'Not found'})

    def do_DELETE(self):
        if not self._is_authed():
            self._send_json(401, {'ok': False, 'error': 'Authentication required'})
            return
        if self.path == '/api/hermes/downloads/run_abc123':
            _MockOmniHandler.downloads = [j for j in _MockOmniHandler.downloads if j['runId'] != 'run_abc123']
            self._send_json(200, {'ok': True})
        else:
            self._send_json(404, {'ok': False})


class TestConfigAndAudit(unittest.TestCase):
    def test_url_normalization(self):
        self.assertEqual(config.normalise_url(''), '')
        self.assertEqual(config.normalise_url('http://omnisearch.example.com/'), 'http://omnisearch.example.com')
        self.assertEqual(config.normalise_url('https://omnisearch.example.com///'), 'https://omnisearch.example.com')
        self.assertEqual(config.normalise_url('omnisearch.example.com'), 'https://omnisearch.example.com')
        self.assertEqual(config.normalise_url('192.168.1.50:8320'), 'http://192.168.1.50:8320')
        self.assertEqual(config.normalise_url('localhost:8320/'), 'http://localhost:8320')

    def test_defaults_have_no_credentials(self):
        defaults = {s['id']: s['default'] for s in config.all_settings()}
        self.assertEqual(defaults['server_url'], '')
        self.assertEqual(defaults['username'], '')
        self.assertEqual(defaults['password'], '')

    def test_no_hardcoded_credentials_in_addon_files(self):
        with open(os.path.join(ADDON_DIR, 'resources', 'settings.xml'), 'r', encoding='utf-8') as f:
            settings_xml = f.read()
        tree = ET.fromstring(settings_xml)
        for sid in ('server_url', 'username', 'password'):
            node = tree.find('.//setting[@id="%s"]/default' % sid)
            self.assertIsNotNone(node, 'Missing default for %s' % sid)
            self.assertEqual((node.text or '').strip(), '', 'Non-empty default for %s' % sid)
        url_re = re.compile(r'https?://[^\s"\'<>)]+')
        allowed_hosts = ('omnisearch.example.com', 'github.com', '192.168.1.10:8320')
        for folder, dirs, files in os.walk(ADDON_DIR):
            dirs[:] = [d for d in dirs if d != '__pycache__']
            for name in files:
                if not name.endswith(('.py', '.xml', '.po', '.txt', '.md')):
                    continue
                full = os.path.join(folder, name)
                with open(full, 'r', encoding='utf-8', errors='replace') as f:
                    text = f.read()
                for url in url_re.findall(text):
                    self.assertTrue(
                        any(h in url for h in allowed_hosts),
                        'Unexpected hardcoded URL %r in %s' % (url, full),
                    )

    def test_xml_files_are_valid(self):
        for rel in (
            'addon.xml',
            os.path.join('resources', 'settings.xml'),
            os.path.join('resources', 'skins', 'Default', '1080i', 'omnisearch.xml'),
        ):
            ET.parse(os.path.join(ADDON_DIR, rel))


class TestClientAndCache(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        socketserver.TCPServer.allow_reuse_address = True
        cls.httpd = socketserver.TCPServer(('127.0.0.1', 0), _MockOmniHandler)
        cls.port = cls.httpd.server_address[1]
        cls.base_url = 'http://127.0.0.1:%d' % cls.port
        cls.thread = threading.Thread(target=cls.httpd.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()
        cls.httpd.server_close()

    def setUp(self):
        _MockOmniHandler.require_auth = True
        _MockOmniHandler.downloads = []
        _MockOmniHandler.last_hermes_payload = None
        _MockOmniHandler.last_download_payload = None

    def test_auth_flow_and_all_endpoints(self):
        with tempfile.TemporaryDirectory() as tmp:
            sess_file = os.path.join(tmp, 'session.json')
            client = api.OmniSearchClient(
                self.base_url, username='alice', password='secret-pass', session_path=sess_file,
            )
            st = client.status()
            self.assertEqual(st['total'], 15)
            self.assertTrue(os.path.isfile(sess_file))
            # Ensure session.json never contains password
            with open(sess_file, 'r', encoding='utf-8') as f:
                self.assertNotIn('secret-pass', f.read())

            disc = client.discover(n=4)
            self.assertIn('Science Fiction', disc['topGenres'])

            srch = client.search('cyberpunk', k=6, sources=('audiobooks', 'movies'))
            self.assertEqual(srch['results'][0]['title'], 'Neuromancer')

            det = client.detail('audiobooks', 1)
            self.assertEqual(det['description'], 'Classic cyberpunk novel.')

            rel = client.more_like('audiobooks', 1, k=4)
            self.assertEqual(rel['results'][0]['title'], 'Blade Runner')

            # Hermes recommend + download lifecycle
            rec_res = client.hermes_recommend({'mode': 'item', 'categories': ['movies']})
            self.assertTrue(rec_res['ok'])
            self.assertEqual(rec_res['recommendations'][0]['title'], 'Ghost in the Shell')

            dl_res = client.hermes_download('Ghost in the Shell', creator='Mamoru Oshii', year=1995, category='movies')
            self.assertTrue(dl_res['ok'])
            self.assertEqual(dl_res['job']['runId'], 'run_abc123')

            dls = client.hermes_downloads()
            self.assertEqual(dls['activeCount'], 1)

            client.hermes_stop_download('run_abc123')
            dls2 = client.hermes_downloads()
            self.assertEqual(dls2['activeCount'], 0)

            cleared = client.hermes_clear_downloads()
            self.assertEqual(cleared['cleared'], 1)

            # Cover cache
            cc = cache.CoverCache(os.path.join(tmp, 'covers'), enabled=True)
            local = cc.ensure(client, '/media/movies/covers/test.webp')
            self.assertTrue(os.path.isfile(local))
            self.assertEqual(cc.lookup('/media/movies/covers/test.webp'), local)
            cc.clear()
            self.assertEqual(cc.lookup('/media/movies/covers/test.webp'), '')
            cc.close()

    def test_invalid_password_raises_auth_error(self):
        client = api.OmniSearchClient(self.base_url, username='alice', password='wrong-password')
        with self.assertRaises(api.AuthError) as ctx:
            client.status()
        self.assertIn('Invalid username or password', str(ctx.exception))
        self.assertNotIn('wrong-password', str(ctx.exception))

    def test_auto_relogin_after_stale_cookie(self):
        with tempfile.TemporaryDirectory() as tmp:
            sess_file = os.path.join(tmp, 'session.json')
            with open(sess_file, 'w', encoding='utf-8') as f:
                json.dump({
                    'configured_url': self.base_url,
                    'active_url': self.base_url,
                    'username': 'alice',
                    'cookie_name': 'omnisearch_session',
                    'cookie_value': 'stale-expired-cookie',
                    'domain': '127.0.0.1',
                    'path': '/',
                }, f)
            client = api.OmniSearchClient(
                self.base_url, username='alice', password='secret-pass', session_path=sess_file,
            )
            st = client.status()
            self.assertEqual(st['total'], 15)

    def test_state_store_persistence(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, 'state.json')
            s1 = cache.StateStore(p)
            item = {'uid': 'movies:2', 'source': 'movies', 'idx': 2, 'title': 'Blade Runner'}
            self.assertTrue(s1.toggle_save(item))
            self.assertTrue(s1.is_saved('movies:2'))
            s1.push_recent('cyberpunk')
            s1.push_recent('space opera')
            s1.push_recent('Cyberpunk')  # dedupes case-insensitively and moves to front

            s2 = cache.StateStore(p)
            self.assertTrue(s2.is_saved('movies:2'))
            self.assertEqual(s2.list_recent(), ['Cyberpunk', 'space opera'])
            self.assertFalse(s2.toggle_save(item))
            self.assertEqual(s2.list_saved(), [])


if __name__ == '__main__':
    unittest.main()
