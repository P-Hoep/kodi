"""OmniSearch settings schema, defaults, and URL normalization. No Kodi imports.

Credentials and server URL default to empty strings so nothing personal is ever
baked into the add-on or repository.
"""

import re

ADDON_ID = 'script.omnisearch'
ADDON_NAME = 'OmniSearch'

SOURCE_ORDER = ('audiobooks', 'movies', 'music')

SOURCE_META = {
    'audiobooks': {
        'label': 'Audiobooks',
        'app': 'Audiobookshelf',
        'badge': 'Audiobook',
        'color': 'FFF59E0B',
        'soft': '66F59E0B',
    },
    'movies': {
        'label': 'Movies & TV',
        'app': 'Jellyfin',
        'badge': 'Video',
        'color': 'FF38BDF8',
        'soft': '6638BDF8',
    },
    'music': {
        'label': 'Music',
        'app': 'Navidrome',
        'badge': 'Music',
        'color': 'FF10B981',
        'soft': '6610B981',
    },
}

HERMES_COLOR = 'FFA78BFA'
HERMES_SOFT = '2EA78BFA'

SORT_MODES = (
    ('score', 'Relevance'),
    ('newest', 'Newest first'),
    ('oldest', 'Oldest first'),
    ('title', 'Title A-Z'),
)

CURATED_PROMPTS = (
    'cozy mystery on a rainy night',
    'mind-bending sci-fi philosophy',
    'late night synthwave drive',
    'epic space opera adventure',
    'atmospheric cyberpunk noir',
    'melancholic indie folk acoustic',
    'psychological thriller plot twist',
    'sweeping historical drama',
    'relaxing ambient focus music',
    'witty heist caper',
)

CATEGORIES = [
    ('Server', [
        dict(id='server_url', type='string',
             label='OmniSearch server URL (e.g. https://omnisearch.example.com)', default=''),
        dict(id='username', type='string', label='Username', default=''),
        dict(id='password', type='string', label='Password', default='', hidden=True),
        dict(id='test_connection', type='action', label='Test connection & sign in...',
             data='RunScript(%s,test_connection)' % ADDON_ID),
        dict(id='timeout', type='slider', label='API timeout (seconds)',
             default=15, min=5, max=60, step=5),
        dict(id='hermes_timeout', type='slider', label='Hermes AI timeout (seconds)',
             default=240, min=60, max=360, step=30),
        dict(id='verify_ssl', type='boolean', label='Verify HTTPS SSL certificates', default=True),
    ]),
    ('Search & display', [
        dict(id='results_per_source', type='slider', label='Results per library',
             default=12, min=4, max=30, step=2),
        dict(id='source_audiobooks', type='boolean', label='Include Audiobooks (Audiobookshelf)', default=True),
        dict(id='source_movies', type='boolean', label='Include Movies & TV (Jellyfin)', default=True),
        dict(id='source_music', type='boolean', label='Include Music (Navidrome)', default=True),
        dict(id='default_sort', type='options', label='Default result sort', default=0,
             options=[name for _key, name in SORT_MODES]),
        dict(id='cache_covers', type='boolean', label='Cache cover artwork locally', default=True),
        dict(id='clear_cache', type='action', label='Clear cached covers and session',
             data='RunScript(%s,clear_cache)' % ADDON_ID),
    ]),
]

_IP_OR_LOCAL_RE = re.compile(r'^(localhost|\d{1,3}(?:\.\d{1,3}){3}|\[::1\]|[^/:]+:\d+)(?:/|$)', re.IGNORECASE)


def normalise_url(raw):
    """Normalise a user-entered OmniSearch base URL.

    Preserves explicit http:// or https:// schemes (the client resolves HTTP->HTTPS
    redirects automatically via /health). Adds http:// for local/IP/port addresses
    and https:// for bare domain names.
    """
    url = (raw or '').strip()
    if not url:
        return ''
    if '://' not in url:
        scheme = 'http://' if _IP_OR_LOCAL_RE.match(url) else 'https://'
        url = scheme + url
    return url.rstrip('/')


def all_settings():
    for _title, settings in CATEGORIES:
        for item in settings:
            if item['type'] not in ('action', 'group'):
                yield item


def read(getters):
    """Read settings via getter callables {'boolean', 'integer', 'string'}."""
    out = {}
    for item in all_settings():
        sid = item['id']
        try:
            if item['type'] == 'boolean':
                out[sid] = bool(getters['boolean'](sid))
            elif item['type'] == 'slider':
                out[sid] = min(item['max'], max(item['min'], int(getters['integer'](sid))))
            elif item['type'] == 'options':
                out[sid] = min(len(item['options']) - 1, max(0, int(getters['integer'](sid))))
            else:
                out[sid] = str(getters['string'](sid)).strip()
        except Exception:
            out[sid] = item['default']
    out['server_url'] = normalise_url(out.get('server_url', ''))
    return out


def enabled_sources(settings):
    """Return tuple of enabled source IDs from settings (falls back to all three)."""
    picks = [s for s in SOURCE_ORDER if settings.get('source_' + s, True)]
    return tuple(picks) if picks else SOURCE_ORDER
