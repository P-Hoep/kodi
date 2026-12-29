"""Kodi runtime helpers: settings, profile paths, notifications, dialogs, and local playback lookup."""

import json
import os
from urllib.parse import urlencode

import xbmc
import xbmcaddon
import xbmcgui
import xbmcvfs

from . import api, cache, config


def addon():
    return xbmcaddon.Addon(config.ADDON_ID)


def addon_path():
    return xbmcvfs.translatePath(addon().getAddonInfo('path'))


def profile_dir():
    path = xbmcvfs.translatePath(addon().getAddonInfo('profile'))
    os.makedirs(path, exist_ok=True)
    return path


def session_path():
    return os.path.join(profile_dir(), 'session.json')


def state_path():
    return os.path.join(profile_dir(), 'state.json')


def covers_dir():
    path = os.path.join(profile_dir(), 'covers')
    os.makedirs(path, exist_ok=True)
    return path


def log(msg, level=xbmc.LOGINFO):
    xbmc.log('[%s] %s' % (config.ADDON_ID, msg), level)


def notify(message, heading=config.ADDON_NAME, icon=xbmcgui.NOTIFICATION_INFO, ms=3500):
    xbmcgui.Dialog().notification(heading, str(message), icon, ms)


def read_settings():
    a = addon()
    return config.read({
        'boolean': a.getSettingBool,
        'integer': a.getSettingInt,
        'string': a.getSettingString,
    })


def build_client(settings=None):
    s = settings if settings is not None else read_settings()
    return api.OmniSearchClient(
        server_url=s['server_url'],
        username=s['username'],
        password=s['password'],
        timeout=s['timeout'],
        hermes_timeout=s['hermes_timeout'],
        verify_ssl=s['verify_ssl'],
        session_path=session_path(),
    )


def open_settings():
    addon().openSettings()
    return read_settings()


def keyboard_input(heading, default=''):
    """Show Kodi's native on-screen keyboard; returns string or None if cancelled."""
    kb = xbmc.Keyboard(default or '', heading)
    kb.doModal()
    if kb.isConfirmed():
        return kb.getText().strip()
    return None


def _kodi_rpc(method, params=None):
    payload = {'jsonrpc': '2.0', 'id': 1, 'method': method}
    if params is not None:
        payload['params'] = params
    try:
        raw = xbmc.executeJSONRPC(json.dumps(payload))
        return json.loads(raw).get('result') or {}
    except Exception:
        return {}


def has_audioshelf_addon():
    return bool(xbmc.getCondVisibility('System.HasAddon(plugin.audio.audioshelf)'))


def find_kodi_playback(item):
    """Look up a Kodi-playable target for an OmniSearch item if available locally.

    Returns dict {'label': ..., 'kind': 'audiobook'|'file'|'tvshow', 'target': ...} or None.
    """
    if not item:
        return None
    source = item.get('source')
    title = (item.get('title') or '').strip()
    year = item.get('year')

    if source == 'audiobooks' and item.get('id') and has_audioshelf_addon():
        url = 'plugin://plugin.audio.audioshelf/?' + urlencode({
            'action': 'play',
            'id': str(item['id']),
            'mode': 'resume',
        })
        return {'label': 'Play in Audioshelf', 'kind': 'plugin_run', 'target': url}

    if source == 'movies' and title:
        media_type = item.get('mediaType') or 'movie'
        if media_type == 'series':
            res = _kodi_rpc('VideoLibrary.GetTVShows', {
                'filter': {'field': 'title', 'operator': 'is', 'value': title},
                'properties': ['title', 'year'],
            })
            shows = res.get('tvshows') or []
            if shows:
                return {
                    'label': 'Open Show in Kodi',
                    'kind': 'activate_tvshow',
                    'target': 'videodb://tvshows/titles/%d/' % shows[0]['tvshowid'],
                }
        else:
            res = _kodi_rpc('VideoLibrary.GetMovies', {
                'filter': {'field': 'title', 'operator': 'is', 'value': title},
                'properties': ['title', 'year', 'file'],
            })
            movies = res.get('movies') or []
            for mv in movies:
                if not year or mv.get('year') == year:
                    if mv.get('file'):
                        return {'label': 'Play Movie in Kodi', 'kind': 'play_file', 'target': mv['file']}
            if movies and movies[0].get('file'):
                return {'label': 'Play Movie in Kodi', 'kind': 'play_file', 'target': movies[0]['file']}

    if source == 'music' and title:
        res = _kodi_rpc('AudioLibrary.GetSongs', {
            'filter': {'field': 'title', 'operator': 'is', 'value': title},
            'properties': ['title', 'file'],
        })
        songs = res.get('songs') or []
        if songs and songs[0].get('file'):
            return {'label': 'Play Track in Kodi', 'kind': 'play_file', 'target': songs[0]['file']}

    return None


def launch_kodi_playback(target_info):
    if not target_info:
        return False
    kind = target_info.get('kind')
    target = target_info.get('target')
    if not target:
        return False
    if kind == 'plugin_run':
        xbmc.executebuiltin('RunPlugin(%s)' % target)
        return True
    if kind == 'play_file':
        xbmc.Player().play(target)
        return True
    if kind == 'activate_tvshow':
        xbmc.executebuiltin('ActivateWindow(Videos,%s,return)' % target)
        return True
    return False


# ---------------- Settings Action Entrypoints ----------------

def run_test_connection():
    s = read_settings()
    dlg = xbmcgui.Dialog()
    if not s['server_url']:
        dlg.ok(config.ADDON_NAME, 'Please enter your OmniSearch server URL first.')
        return
    client = build_client(s)
    client.clear_session()
    prog = xbmcgui.DialogProgress()
    prog.create(config.ADDON_NAME, 'Connecting to %s...' % s['server_url'])
    try:
        client.resolve_base_url(force=True)
        if s['username'] and s['password']:
            prog.update(40, 'Signing in as %s...' % s['username'])
            client.login(force=True)
        prog.update(75, 'Checking library & Hermes status...')
        st = client.status()
        prog.close()
        total = st.get('total', 0)
        sources = st.get('sources') or {}
        lines = [
            'Connected to: %s' % client.active_url,
            'Total indexed: %s items' % ('{:,}'.format(total)),
        ]
        for key in config.SOURCE_ORDER:
            info = sources.get(key) or {}
            label = config.SOURCE_META[key]['label']
            if info.get('online'):
                lines.append('  - %s: %s items (online)' % (label, '{:,}'.format(info.get('count', 0))))
            else:
                lines.append('  - %s: offline' % label)
        hermes = st.get('hermes') or {}
        if hermes.get('online') and hermes.get('configured'):
            lines.append('  - Hermes AI: online (%s)' % (hermes.get('model') or 'ready'))
        elif hermes.get('online'):
            lines.append('  - Hermes AI: online (API key not configured on server)')
        else:
            lines.append('  - Hermes AI: offline')
        dlg.ok(config.ADDON_NAME + ' · Connected', '\n'.join(lines))
    except api.ApiError as exc:
        prog.close()
        dlg.ok(config.ADDON_NAME + ' · Connection Failed', str(exc))
    except Exception as exc:
        prog.close()
        log('Test connection failed: %s' % exc, xbmc.LOGERROR)
        dlg.ok(config.ADDON_NAME + ' · Connection Failed', str(exc))


def run_clear_cache():
    c = cache.CoverCache(covers_dir(), enabled=True)
    c.clear()
    c.close()
    sp = session_path()
    if os.path.exists(sp):
        try:
            os.remove(sp)
        except OSError:
            pass
    notify('Cleared cached covers and sign-in session.')
