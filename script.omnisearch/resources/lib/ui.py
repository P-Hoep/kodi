"""OmniSearch Kodi WindowXMLDialog controller.

Implements the complete OmniSearch experience for 10-foot Kodi navigation:
- Live library & Hermes status bar
- Federated semantic search, curated mood prompts, recent search history
- Discovery shelves with genre/vibe filtering & shuffle
- Cross-library "More Like This" similarity search
- Rich item detail view with synopsis, local Kodi playback lookup, and cross-library related shelf
- Local persistent Saved Queue (bookmarks)
- Hermes AI Assistant: item/category/all-viewable/follow-up recommendations,
  structured recommendation cards, one-click & manual background downloads,
  live download status polling, log viewer, stop/retry/dismiss/clear.
"""

import threading
import time
import traceback

import xbmc
import xbmcgui

from . import api, cache, config, kodi_bridge

ACTION_PREVIOUS_MENU = 10
ACTION_NAV_BACK = 92
ACTION_STOP = 13
ACTION_CONTEXT_MENU = 117
ACTION_MOVE_LEFT = 1
ACTION_MOVE_RIGHT = 2
ACTION_MOVE_UP = 3
ACTION_MOVE_DOWN = 4
ACTION_PAGE_UP = 5
ACTION_PAGE_DOWN = 6
ACTION_MOUSE_MOVE = 107
ACTION_MOUSE_WHEEL_UP = 104
ACTION_MOUSE_WHEEL_DOWN = 105

BACK_ACTIONS = (ACTION_PREVIOUS_MENU, ACTION_NAV_BACK)
NAV_ACTIONS = (
    ACTION_MOVE_LEFT, ACTION_MOVE_RIGHT, ACTION_MOVE_UP, ACTION_MOVE_DOWN,
    ACTION_PAGE_UP, ACTION_PAGE_DOWN, ACTION_MOUSE_MOVE,
    ACTION_MOUSE_WHEEL_UP, ACTION_MOUSE_WHEEL_DOWN,
)

# Control IDs matching omnisearch.xml
CID_SEARCH = 101
CID_DISCOVER = 102
CID_HERMES = 103
CID_SAVED = 104
CID_SETTINGS = 105
CID_EXIT = 106

CID_TAB_ALL = 201
CID_TAB_ABS = 202
CID_TAB_MOVIES = 203
CID_TAB_MUSIC = 204
CID_SORT_VIBE = 205
CID_PROMPTS = 206
CID_HERMES_VIEW = 207
CID_SHUFFLE_RESET = 208

CID_BROWSE_LIST = 300
CID_INSP_DETAIL = 310
CID_INSP_SIMILAR = 311
CID_INSP_HERMES = 312
CID_INSP_SAVE = 313
CID_INSP_PLAY = 314

CID_DET_HERMES = 401
CID_DET_SIMILAR = 402
CID_DET_SAVE = 403
CID_DET_PLAY = 404
CID_DET_BACK = 405
CID_DET_RELATED = 410

CID_HTAB_RECS = 501
CID_HTAB_DL = 502
CID_HBTN_FOLLOWUP = 503
CID_HBTN_SCOPE = 504
CID_HBTN_MANUAL_DL = 505
CID_HBTN_CLEAR = 506
CID_HBTN_BACK = 507
CID_HBTN_CANCEL = 508

CID_HREC_LIST = 510
CID_HREC_DL = 520
CID_HREC_SEARCH = 521
CID_HREC_FOLLOWUP = 522
CID_HREC_CROSS = 523
CID_HREC_FULL = 524

CID_HDL_LIST = 530
CID_HDL_REFRESH = 540
CID_HDL_ACTION = 541
CID_HDL_LOG = 542
CID_HDL_DISMISS = 543
CID_HDL_CLEAR = 544

CID_SETUP_SETTINGS = 601
CID_SETUP_RETRY = 602
CID_SETUP_CLOSE = 603


def fmt_duration(ms):
    if not ms or ms <= 0:
        return ''
    total_sec = int(round(ms / 1000.0))
    h = total_sec // 3600
    m = (total_sec % 3600) // 60
    s = total_sec % 60
    if h > 0:
        return '%dh %dm' % (h, m)
    if m >= 10:
        return '%dm' % m
    return '%d:%02d' % (m, s)


def fmt_relative_time(epoch_sec):
    if not epoch_sec:
        return ''
    diff = max(0, int(time.time() - float(epoch_sec)))
    if diff < 60:
        return '%ds ago' % diff
    if diff < 3600:
        return '%dm ago' % (diff // 60)
    if diff < 86400:
        return '%dh ago' % (diff // 3600)
    return '%dd ago' % (diff // 86400)


def badge_label(item):
    src = item.get('source') or item.get('category') or ''
    if src == 'movies':
        mtype = (item.get('mediaType') or '').lower()
        return 'TV Series' if mtype in ('series', 'tv') else 'Movie'
    return config.SOURCE_META.get(src, {}).get('badge') or src.title()


def source_colors(src):
    meta = config.SOURCE_META.get(src) or {}
    return meta.get('color', 'FF38BDF8'), meta.get('soft', '2E38BDF8')


def rec_key(title, category):
    return '%s::%s' % ((category or '').strip().lower(), (title or '').strip().lower())


def slim_item_for_hermes(item):
    return {
        'source': item.get('source', ''),
        'idx': item.get('idx', 0),
        'title': item.get('title') or 'Untitled',
        'subtitle': item.get('subtitle') or '',
        'mediaType': item.get('mediaType') or '',
        'year': item.get('year'),
        'genres': (item.get('genres') or [])[:5],
        'description': item.get('description') or item.get('snippet') or '',
    }


class OmniSearchWindow(xbmcgui.WindowXMLDialog):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._closed = threading.Event()
        self._state_lock = threading.Lock()
        self._settings = kodi_bridge.read_settings()
        self._client = kodi_bridge.build_client(self._settings)
        self._store = cache.StateStore(kodi_bridge.state_path())
        self._covers = cache.CoverCache(kodi_bridge.covers_dir(), enabled=self._settings['cache_covers'])

        # View & Browse State
        self._view = 'browse'
        self._browse_mode = 'discover'  # discover | search | similar | queue
        self._query = ''
        self._seed = None
        self._active_genre = ''
        self._top_genres = []
        self._filter_source = 'all'
        self._sort_idx = self._settings['default_sort']
        self._all_items = []
        self._visible_items = []
        self._discover_shelves = {}
        self._total_ms = 0.0
        self._status = None
        self._search_gen = 0

        # Detail State
        self._detail_stack = []
        self._detail_item = None
        self._detail_related = []
        self._detail_gen = 0
        self._detail_playback = None
        self._insp_playback = None
        self._last_insp_uid = ''

        # Hermes State
        self._hermes_tab = 'recs'  # recs | downloads
        self._hermes_busy = False
        self._hermes_gen = 0
        self._hermes_started_at = 0.0
        self._hermes_scope = ''
        self._hermes_intro = ''
        self._hermes_check = ''
        self._hermes_categories = list(config.SOURCE_ORDER)
        self._hermes_messages = []
        self._hermes_history = []
        self._hermes_recs = []
        self._hermes_downloads = []
        self._hermes_starting = set()
        self._last_hrec_idx = -1
        self._last_hdl_idx = -1

        self._poll_thread = None

    # ---------------- Window Lifecycle ----------------

    def onInit(self):
        self._update_top_buttons()
        self._set_prop('footer_hint', 'Select: Open Details · Right: Item Actions · C / Menu: Quick Menu · Back: Return')
        if not self._client.configured():
            self._show_setup(
                'Connect to your OmniSearch server',
                'Open Settings and enter your OmniSearch URL (for example https://omnisearch.example.com) '
                'along with your username and password.\n\n'
                'Credentials are stored only in Kodi\'s local add-on settings on this device.',
            )
            return
        self._set_view('browse')
        self._start_initial_load()

    def close(self):
        self._closed.set()
        self._covers.close()
        if self._poll_thread is not None and self._poll_thread.is_alive():
            try:
                self._poll_thread.join(timeout=1.5)
            except Exception:
                pass
        super().close()

    def _set_prop(self, name, value):
        if self._closed.is_set():
            return
        try:
            self.setProperty('os.' + name, '' if value is None else str(value))
        except Exception:
            pass

    def _set_view(self, view_name, focus_id=None):
        self._view = view_name
        self._set_prop('view', view_name)
        if focus_id:
            try:
                self.setFocusId(focus_id)
            except Exception:
                pass

    def _show_setup(self, title, body):
        self._set_prop('setup_title', title)
        self._set_prop('setup_body', body)
        self._set_view('setup', focus_id=CID_SETUP_SETTINGS)

    def _start_initial_load(self):
        self._set_prop('status_line', 'Connecting to %s...' % self._client.configured_url)
        self._set_prop('context_line', 'Loading discovery shelves...')
        self._set_prop('browse_empty', 'Connecting to OmniSearch...')
        self._spawn(self._boot_worker)
        if self._poll_thread is None or not self._poll_thread.is_alive():
            self._poll_thread = threading.Thread(target=self._background_ticker, daemon=True)
            self._poll_thread.start()

    def _spawn(self, target, *args, **kwargs):
        t = threading.Thread(target=target, args=args, kwargs=kwargs, daemon=True)
        t.start()
        return t

    def _boot_worker(self):
        try:
            self._client.resolve_base_url()
            if self._settings['username'] and self._settings['password']:
                self._client.login()
            st = self._client.status()
            self._status = st
            self._render_status_bar()
            self._load_discover_sync(genre='')
            self._refresh_downloads_sync()
        except api.NotConfigured as exc:
            self._show_setup('Server URL required', str(exc))
        except api.AuthError as exc:
            self._show_setup(
                'Sign-in failed',
                '%s\n\nCheck your username and password in Add-on Settings, then select Retry Connection.' % exc,
            )
        except api.ApiError as exc:
            self._show_setup(
                'Could not reach OmniSearch',
                '%s\n\nVerify your server URL in Add-on Settings and ensure OmniSearch is reachable.' % exc,
            )
        except Exception as exc:
            kodi_bridge.log(traceback.format_exc(), xbmc.LOGERROR)
            self._show_setup('Unexpected error', str(exc))

    def _background_ticker(self):
        """Updates Hermes elapsed timer and polls active Hermes downloads every 6s."""
        last_dl_poll = 0.0
        while not self._closed.is_set():
            now = time.time()
            if self._hermes_busy and self._hermes_started_at:
                secs = int(now - self._hermes_started_at)
                self._set_prop(
                    'hermes_scope',
                    'Hermes is curating & verifying your libraries... (%ds) — checking Audiobookshelf, Jellyfin & Navidrome' % secs,
                )
            has_active = any(j.get('active') for j in self._hermes_downloads)
            if has_active and (now - last_dl_poll >= 6.0) and self._view != 'setup':
                last_dl_poll = now
                self._refresh_downloads_sync(silent=True)
            self._closed.wait(1.0)

    # ---------------- Status & Top Bar ----------------

    def _render_status_bar(self):
        st = self._status
        if not st:
            self._set_prop('status_line', 'Connecting...')
            return
        total = st.get('total', 0)
        sources = st.get('sources') or {}
        short_names = {'audiobooks': 'Books', 'movies': 'Video', 'music': 'Music'}
        bits = ['[B]%s[/B]' % ('{:,}'.format(total))]
        for src in config.SOURCE_ORDER:
            info = sources.get(src) or {}
            col = config.SOURCE_META[src]['color']
            label = short_names[src]
            if info.get('online'):
                bits.append('[COLOR %s]%s %s[/COLOR]' % (col, label, '{:,}'.format(info.get('count', 0))))
            else:
                bits.append('[COLOR FF6C7896]%s off[/COLOR]' % label)
        hermes = st.get('hermes') or {}
        if hermes.get('online') and hermes.get('configured'):
            bits.append('[COLOR FFA78BFA]Hermes OK[/COLOR]')
        elif hermes.get('online'):
            bits.append('[COLOR FFF59E0B]Hermes key?[/COLOR]')
        else:
            bits.append('[COLOR FFF87171]Hermes off[/COLOR]')
        self._set_prop('status_line', ' · '.join(bits))
        self._update_top_buttons()

    def _update_top_buttons(self):
        q_label = ('Search: "%s"' % self._query[:14]) if self._query else 'Search...'
        self._set_prop('btn_search', q_label)
        active_dl = sum(1 for j in self._hermes_downloads if j.get('active'))
        self._set_prop('btn_hermes', 'Hermes (%d active)' % active_dl if active_dl else 'Hermes AI')
        self._set_prop('btn_saved', 'Saved (%d)' % len(self._store.list_saved()))

    # ---------------- Browse / Search / Discover / Similar / Queue ----------------

    def _load_discover_sync(self, genre=''):
        self._search_gen += 1
        gen = self._search_gen
        self._browse_mode = 'discover'
        self._query = ''
        self._seed = None
        self._active_genre = genre or ''
        self._filter_source = 'all'
        self._update_top_buttons()
        self._set_prop('context_line', 'Loading discovery shelves%s...' % (' (%s)' % genre if genre else ''))
        self._set_prop('timing_line', '')
        self._set_prop('browse_empty', 'Loading discovery shelves...')
        try:
            data = self._client.discover(n=8, genre=self._active_genre)
            if gen != self._search_gen or self._closed.is_set():
                return
            shelves = data.get('shelves') or {}
            self._discover_shelves = shelves
            if data.get('topGenres'):
                self._top_genres = list(data['topGenres'])
            merged = []
            # Interleave shelves so the couch view shows a rich cross-library mix immediately
            max_len = max((len(shelves.get(s) or []) for s in config.SOURCE_ORDER), default=0)
            for i in range(max_len):
                for src in config.SOURCE_ORDER:
                    lst = shelves.get(src) or []
                    if i < len(lst):
                        merged.append(lst[i])
            self._all_items = merged
            self._total_ms = 0.0
            self._render_browse_list()
        except api.ApiError as exc:
            if gen == self._search_gen:
                self._set_prop('browse_empty', 'Discovery unavailable: %s' % exc)
                self._set_prop('context_line', 'Discovery error')

    def _run_search(self, query):
        clean = (query or '').strip()
        if not clean:
            self._spawn(self._load_discover_sync, '')
            return
        self._search_gen += 1
        gen = self._search_gen
        self._browse_mode = 'search'
        self._query = clean
        self._seed = None
        self._filter_source = 'all'
        self._store.push_recent(clean)
        self._update_top_buttons()
        self._set_view('browse')
        self._set_prop('context_line', 'Searching "%s" across your libraries...' % clean)
        self._set_prop('timing_line', '')
        self._set_prop('browse_empty', 'Running semantic search for "%s"...' % clean)
        self._clear_list(CID_BROWSE_LIST)

        def worker():
            try:
                sources = config.enabled_sources(self._settings)
                k = self._settings['results_per_source']
                data = self._client.search(clean, k=k, sources=sources)
                if gen != self._search_gen or self._closed.is_set():
                    return
                self._all_items = data.get('results') or []
                self._total_ms = float(data.get('totalMs') or 0.0)
                self._render_browse_list()
                if self._visible_items:
                    try:
                        self.setFocusId(CID_BROWSE_LIST)
                    except Exception:
                        pass
            except api.ApiError as exc:
                if gen == self._search_gen:
                    self._set_prop('browse_empty', 'Search failed: %s' % exc)
                    self._set_prop('context_line', 'Search error')

        self._spawn(worker)

    def _run_more_like(self, source, idx, title_hint=''):
        self._search_gen += 1
        gen = self._search_gen
        self._browse_mode = 'similar'
        self._query = ''
        self._filter_source = 'all'
        self._update_top_buttons()
        self._set_view('browse')
        self._set_prop('context_line', 'Finding cross-library matches similar to "%s"...' % (title_hint or source))
        self._set_prop('timing_line', '')
        self._set_prop('browse_empty', 'Computing semantic similarity across all 3 libraries...')
        self._clear_list(CID_BROWSE_LIST)

        def worker():
            try:
                data = self._client.more_like(source, idx, k=10)
                if gen != self._search_gen or self._closed.is_set():
                    return
                self._seed = data.get('seed')
                self._all_items = data.get('results') or []
                self._total_ms = float(data.get('totalMs') or 0.0)
                self._render_browse_list()
                if self._visible_items:
                    try:
                        self.setFocusId(CID_BROWSE_LIST)
                    except Exception:
                        pass
            except api.ApiError as exc:
                if gen == self._search_gen:
                    self._set_prop('browse_empty', 'Could not load similar items: %s' % exc)

        self._spawn(worker)

    def _show_saved_queue(self):
        self._search_gen += 1
        self._browse_mode = 'queue'
        self._query = ''
        self._seed = None
        self._filter_source = 'all'
        self._all_items = self._store.list_saved()
        self._total_ms = 0.0
        self._update_top_buttons()
        self._set_view('browse')
        self._render_browse_list()
        if self._visible_items:
            try:
                self.setFocusId(CID_BROWSE_LIST)
            except Exception:
                pass

    def _filtered_sorted_items(self):
        items = list(self._all_items)
        if self._filter_source != 'all':
            items = [it for it in items if it.get('source') == self._filter_source]
        if self._browse_mode in ('search', 'similar'):
            sort_key = config.SORT_MODES[self._sort_idx][0]
            if sort_key == 'newest':
                items.sort(key=lambda x: (-(x.get('year') or 0), -(x.get('score') or 0.0)))
            elif sort_key == 'oldest':
                items.sort(key=lambda x: ((x.get('year') or 9999), -(x.get('score') or 0.0)))
            elif sort_key == 'title':
                items.sort(key=lambda x: (x.get('title') or '').lower())
            else:
                items.sort(key=lambda x: (-(x.get('score') or 0.0), (x.get('title') or '').lower()))
        return items

    def _make_media_listitem(self, item):
        src = item.get('source') or ''
        col, soft = source_colors(src)
        li = xbmcgui.ListItem(label=item.get('title') or 'Untitled')
        sub_bits = [item.get('subtitle') or '']
        if item.get('year'):
            sub_bits.append(str(item['year']))
        genres = item.get('genres') or []
        if genres:
            sub_bits.append(', '.join(genres[:2]))
        li.setLabel2('  ·  '.join(b for b in sub_bits if b))
        li.setProperty('uid', str(item.get('uid') or ''))
        li.setProperty('source', src)
        li.setProperty('idx', str(item.get('idx', 0)))
        li.setProperty('color', col)
        li.setProperty('soft', soft)
        li.setProperty('badge', badge_label(item))
        li.setProperty('snippet', item.get('snippet') or '')
        match_pct = item.get('matchPct')
        li.setProperty('match', ('%d%%' % match_pct) if match_pct else '')
        dur = fmt_duration(item.get('duration_ms'))
        li.setProperty('meta_right', dur or (item.get('appName') or ''))
        li.setProperty('saved_mark', 'Saved' if self._store.is_saved(item.get('uid')) else '')
        local_cover = self._covers.lookup(item.get('cover') or '')
        li.setArt({'thumb': local_cover or 'cover_placeholder.png'})
        return li

    def _clear_list(self, cid):
        try:
            self.getControl(cid).reset()
        except Exception:
            pass

    def _render_browse_list(self):
        counts = {'all': len(self._all_items), 'audiobooks': 0, 'movies': 0, 'music': 0}
        for it in self._all_items:
            s = it.get('source')
            if s in counts:
                counts[s] += 1

        def tab_lbl(key, text):
            prefix = '* ' if self._filter_source == key else ''
            return '%s%s (%d)' % (prefix, text, counts[key])

        self._set_prop('tab_all', tab_lbl('all', 'All'))
        self._set_prop('tab_abs', tab_lbl('audiobooks', 'Audiobooks'))
        self._set_prop('tab_movies', tab_lbl('movies', 'Movies & TV'))
        self._set_prop('tab_music', tab_lbl('music', 'Music'))

        if self._browse_mode == 'discover':
            vibe_txt = self._active_genre or 'All vibes'
            self._set_prop('btn_sort_vibe', 'Vibe: %s' % vibe_txt[:16])
            self._set_prop('btn_shuffle_reset', 'Shuffle Shelves')
            self._set_prop('context_line', 'Discovery Shelves  ·  Vibe: %s' % vibe_txt)
            self._set_prop('timing_line', '%d items shown' % len(self._all_items))
        elif self._browse_mode == 'search':
            sort_name = config.SORT_MODES[self._sort_idx][1]
            self._set_prop('btn_sort_vibe', 'Sort: %s' % sort_name)
            self._set_prop('btn_shuffle_reset', 'Clear Search')
            self._set_prop('context_line', 'Semantic Search: "%s"' % self._query)
            self._set_prop('timing_line', '%d matches in %d ms' % (len(self._all_items), int(round(self._total_ms))))
        elif self._browse_mode == 'similar':
            sort_name = config.SORT_MODES[self._sort_idx][1]
            self._set_prop('btn_sort_vibe', 'Sort: %s' % sort_name)
            self._set_prop('btn_shuffle_reset', 'Back to Discover')
            seed_title = (self._seed or {}).get('title') or 'Item'
            seed_src = config.SOURCE_META.get((self._seed or {}).get('source'), {}).get('label', '')
            self._set_prop('context_line', 'Similar to: %s (%s)' % (seed_title, seed_src))
            self._set_prop('timing_line', '%d matches in %d ms' % (len(self._all_items), int(round(self._total_ms))))
        else:
            self._set_prop('btn_sort_vibe', 'Saved Queue')
            self._set_prop('btn_shuffle_reset', 'Clear Saved')
            self._set_prop('context_line', 'Saved Cross-Media Queue (%d bookmarks)' % len(self._all_items))
            self._set_prop('timing_line', '')

        # Hermes viewable button label
        if self._filter_source != 'all':
            name = config.SOURCE_META[self._filter_source]['label']
            self._set_prop('btn_hermes_view', 'Ask Hermes (%s)' % name)
        else:
            self._set_prop('btn_hermes_view', 'Ask Hermes (Viewable)')

        visible = self._filtered_sorted_items()
        self._visible_items = visible

        try:
            ctrl = self.getControl(CID_BROWSE_LIST)
            ctrl.reset()
            for item in visible:
                ctrl.addItem(self._make_media_listitem(item))
        except Exception:
            pass

        if not visible:
            if self._browse_mode == 'queue':
                self._set_prop('browse_empty', 'Nothing saved yet. Press Save on any item to build your cross-media queue.')
            else:
                self._set_prop('browse_empty', 'No matching items in this view.')
            self._update_inspector(None)
        else:
            self._set_prop('browse_empty', '')
            self._update_inspector(visible[0])
            self._prefetch_list_covers(CID_BROWSE_LIST, visible)

    def _prefetch_list_covers(self, list_cid, items):
        cover_map = {}
        for pos, it in enumerate(items):
            cp = it.get('cover') or ''
            if cp:
                cover_map.setdefault(cp, []).append(pos)
        if not cover_map:
            return

        def on_ready(cp, local_path):
            if self._closed.is_set():
                return
            try:
                ctrl = self.getControl(list_cid)
                size = ctrl.size()
                for pos in cover_map.get(cp, ()):
                    if pos < size:
                        ctrl.getListItem(pos).setArt({'thumb': local_path})
            except Exception:
                pass
            # Also refresh inspector or detail cover if currently showing this item
            cur = self._selected_browse_item()
            if cur and cur.get('cover') == cp:
                self._set_prop('insp_cover', local_path)
            if self._detail_item and self._detail_item.get('cover') == cp:
                self._set_prop('det_cover', local_path)

        self._covers.prefetch_async(self._client, list(cover_map.keys()), on_ready=on_ready)

    def _selected_browse_item(self):
        if not self._visible_items:
            return None
        try:
            pos = self.getControl(CID_BROWSE_LIST).getSelectedPosition()
            if 0 <= pos < len(self._visible_items):
                return self._visible_items[pos]
        except Exception:
            pass
        return self._visible_items[0]

    def _update_inspector(self, item):
        if not item:
            self._last_insp_uid = ''
            self._insp_playback = None
            for k in ('insp_cover', 'insp_badge', 'insp_title', 'insp_sub', 'insp_meta',
                      'insp_desc', 'insp_save_btn', 'insp_play_btn'):
                self._set_prop(k, '')
            return
        self._last_insp_uid = item.get('uid') or ''
        local_cover = self._covers.lookup(item.get('cover') or '')
        self._set_prop('insp_cover', local_cover or 'cover_placeholder.png')
        self._set_prop('insp_badge', '%s  ·  %s' % (badge_label(item), item.get('appName') or ''))
        self._set_prop('insp_title', item.get('title') or 'Untitled')
        self._set_prop('insp_sub', item.get('subtitle') or '')
        meta_bits = []
        if item.get('year'):
            meta_bits.append(str(item['year']))
        dur = fmt_duration(item.get('duration_ms'))
        if dur:
            meta_bits.append(dur)
        if item.get('matchPct'):
            meta_bits.append('%d%% match' % item['matchPct'])
        if item.get('genres'):
            meta_bits.append(', '.join(item['genres'][:3]))
        self._set_prop('insp_meta', '  ·  '.join(meta_bits))
        desc = item.get('description') or item.get('snippet') or 'Open Full Details to view full synopsis and cross-library connections.'
        self._set_prop('insp_desc', desc)
        saved = self._store.is_saved(item.get('uid'))
        self._set_prop('insp_save_btn', 'Remove from Saved Queue' if saved else 'Save to Queue')
        pb = kodi_bridge.find_kodi_playback(item)
        self._insp_playback = pb
        self._set_prop('insp_play_btn', pb['label'] if pb else '')

    def _sync_inspector_from_list(self):
        if self._view == 'browse':
            item = self._selected_browse_item()
            if item and item.get('uid') != self._last_insp_uid:
                self._update_inspector(item)
        elif self._view == 'hermes':
            if self._hermes_tab == 'recs':
                try:
                    pos = self.getControl(CID_HREC_LIST).getSelectedPosition()
                except Exception:
                    pos = -1
                if pos != self._last_hrec_idx:
                    self._update_hermes_rec_inspector(pos)
            else:
                try:
                    pos = self.getControl(CID_HDL_LIST).getSelectedPosition()
                except Exception:
                    pos = -1
                if pos != self._last_hdl_idx:
                    self._update_hermes_dl_inspector(pos)

    # ---------------- Detail View ----------------

    def _open_detail(self, item, push_stack=True):
        if not item:
            return
        if push_stack and self._view == 'detail' and self._detail_item:
            self._detail_stack.append(self._detail_item)
        self._detail_gen += 1
        gen = self._detail_gen
        self._detail_item = dict(item)
        self._detail_related = []
        self._render_detail_fields(self._detail_item, loading=True)
        self._clear_list(CID_DET_RELATED)
        self._set_prop('det_rel_status', 'Finding cross-library connections...')
        self._set_view('detail', focus_id=CID_DET_HERMES)

        src = item.get('source')
        idx = int(item.get('idx', 0))

        def load_detail():
            try:
                full = self._client.detail(src, idx)
                if gen != self._detail_gen or self._closed.is_set():
                    return
                self._detail_item = full
                self._render_detail_fields(full, loading=False)
                if full.get('cover'):
                    local = self._covers.ensure(self._client, full['cover'])
                    if local and gen == self._detail_gen:
                        self._set_prop('det_cover', local)
            except api.ApiError as exc:
                if gen == self._detail_gen:
                    self._set_prop('det_desc', 'Could not fetch full metadata: %s' % exc)

        def load_related():
            try:
                rel = self._client.more_like(src, idx, k=4)
                if gen != self._detail_gen or self._closed.is_set():
                    return
                by_src = rel.get('bySource') or {}
                picks = []
                for s in config.SOURCE_ORDER:
                    picks.extend((by_src.get(s) or [])[:2])
                if not picks:
                    picks = (rel.get('results') or [])[:6]
                self._detail_related = picks[:6]
                ctrl = self.getControl(CID_DET_RELATED)
                ctrl.reset()
                for it in self._detail_related:
                    ctrl.addItem(self._make_media_listitem(it))
                if self._detail_related:
                    self._set_prop('det_rel_status', '%d cross-library matches' % len(self._detail_related))
                    self._prefetch_list_covers(CID_DET_RELATED, self._detail_related)
                else:
                    self._set_prop('det_rel_status', 'No related items found')
            except Exception:
                if gen == self._detail_gen:
                    self._set_prop('det_rel_status', 'Related items unavailable')

        self._spawn(load_detail)
        self._spawn(load_related)

    def _render_detail_fields(self, item, loading=False):
        local_cover = self._covers.lookup(item.get('cover') or '')
        self._set_prop('det_cover', local_cover or 'cover_placeholder.png')
        self._set_prop('det_badge', '%s  ·  %s' % (badge_label(item), item.get('appName') or ''))
        self._set_prop('det_title', item.get('title') or 'Untitled')
        self._set_prop('det_sub', item.get('subtitle') or '')
        meta_bits = []
        if item.get('year'):
            meta_bits.append(str(item['year']))
        dur = fmt_duration(item.get('duration_ms'))
        if dur:
            meta_bits.append(dur)
        if item.get('genres'):
            meta_bits.append(', '.join(item['genres'][:5]))
        if item.get('isbn'):
            meta_bits.append('ISBN %s' % item['isbn'])
        self._set_prop('det_meta', '  ·  '.join(meta_bits))
        desc = item.get('description') or item.get('snippet') or ('Loading full synopsis...' if loading else 'No synopsis available.')
        self._set_prop('det_desc', desc)
        saved = self._store.is_saved(item.get('uid'))
        self._set_prop('det_save_btn', 'Saved in Queue' if saved else 'Save to Queue')
        pb = kodi_bridge.find_kodi_playback(item)
        self._detail_playback = pb
        self._set_prop('det_play_btn', pb['label'] if pb else ('Open in %s' % (item.get('appName') or 'App')))

    def _toggle_save_item(self, item):
        if not item:
            return
        now_saved = self._store.toggle_save(item)
        kodi_bridge.notify(
            ('Saved "%s" to queue' if now_saved else 'Removed "%s" from queue') % (item.get('title') or 'Item')
        )
        self._update_top_buttons()
        if self._browse_mode == 'queue':
            self._all_items = self._store.list_saved()
            self._render_browse_list()
        else:
            # Refresh saved badge in browse list without losing scroll position
            try:
                ctrl = self.getControl(CID_BROWSE_LIST)
                uid = item.get('uid')
                for pos, it in enumerate(self._visible_items):
                    if it.get('uid') == uid and pos < ctrl.size():
                        ctrl.getListItem(pos).setProperty('saved_mark', 'Saved' if now_saved else '')
            except Exception:
                pass
            cur = self._selected_browse_item()
            if cur and cur.get('uid') == item.get('uid'):
                self._update_inspector(cur)
        if self._detail_item and self._detail_item.get('uid') == item.get('uid'):
            self._render_detail_fields(self._detail_item, loading=False)

    def _handle_play_item(self, item, pb):
        if pb:
            if kodi_bridge.launch_kodi_playback(pb):
                kodi_bridge.notify(pb['label'])
                return
        open_url = item.get('openUrl') or ''
        full_url = (self._client.active_url + open_url) if open_url.startswith('/') else open_url
        app_name = item.get('appName') or 'Media Server'
        xbmcgui.Dialog().ok(
            item.get('title') or config.ADDON_NAME,
            'This item was not matched in your local Kodi library.\n\n'
            'Source: %s\nPath: %s\nWeb link: %s' % (
                app_name,
                item.get('path') or '(server library item)',
                full_url or '(unavailable)',
            ),
        )

    # ---------------- Hermes Assistant (Recommendations & Downloads) ----------------

    def _open_hermes(self, tab=None):
        if tab:
            self._hermes_tab = tab
        self._set_prop('hermes_tab', self._hermes_tab)
        self._render_hermes_tabs()
        self._render_hermes_recs()
        self._render_hermes_downloads()
        if self._hermes_tab == 'recs':
            focus = CID_HREC_LIST if self._hermes_recs else CID_HTAB_RECS
        else:
            focus = CID_HDL_LIST if self._hermes_downloads else CID_HTAB_DL
        self._set_view('hermes', focus_id=focus)
        self._spawn(self._refresh_downloads_sync, True)

    def _render_hermes_tabs(self):
        active_dl = sum(1 for j in self._hermes_downloads if j.get('active'))
        rec_prefix = '* ' if self._hermes_tab == 'recs' else ''
        dl_prefix = '* ' if self._hermes_tab == 'downloads' else ''
        self._set_prop('htab_recs', '%sRecs (%d)' % (rec_prefix, len(self._hermes_recs)))
        dl_suffix = '%d active' % active_dl if active_dl else str(len(self._hermes_downloads))
        self._set_prop('htab_dl', '%sDownloads (%s)' % (dl_prefix, dl_suffix))
        self._set_prop('hbtn_clear_refresh', 'Clear Chat' if self._hermes_tab == 'recs' else 'Refresh')
        self._set_prop('hermes_busy', '1' if self._hermes_busy else '0')
        if not self._hermes_busy:
            self._set_prop(
                'hermes_scope',
                self._hermes_scope or 'Ask Hermes on any item, category, viewable shelf, or send a custom request.',
            )

    def _viewable_items_by_category(self):
        by_cat = {s: [] for s in config.SOURCE_ORDER}
        if self._browse_mode in ('search', 'similar', 'queue'):
            for it in self._visible_items:
                src = it.get('source')
                if src in by_cat:
                    by_cat[src].append(it)
        else:
            for s in config.SOURCE_ORDER:
                by_cat[s] = list(self._discover_shelves.get(s) or [])
        return by_cat

    def _viewable_categories(self):
        if self._browse_mode in ('search', 'similar', 'queue') and self._filter_source != 'all':
            return [self._filter_source]
        by_cat = self._viewable_items_by_category()
        non_empty = [s for s in config.SOURCE_ORDER if by_cat.get(s)]
        return non_empty or list(config.enabled_sources(self._settings))

    def _ask_hermes_for_item(self, item):
        src = item.get('source') if item.get('source') in config.SOURCE_META else 'movies'
        meta = config.SOURCE_META[src]
        payload = {
            'mode': 'item',
            'query': self._query or '',
            'categories': [src],
            'item': slim_item_for_hermes(item),
        }
        scope = 'Based on: %s (%s)' % (item.get('title') or 'Item', meta['label'])
        self._send_hermes_request(payload, scope, reset=True)

    def _ask_hermes_for_category(self, source):
        meta = config.SOURCE_META.get(source, {'label': source})
        by_cat = self._viewable_items_by_category()
        visible = [slim_item_for_hermes(it) for it in (by_cat.get(source) or [])[:12]]
        payload = {
            'mode': 'category',
            'query': self._query or '',
            'genre': self._active_genre or '',
            'seed': slim_item_for_hermes(self._seed) if self._seed else None,
            'categories': [source],
            'itemsByCategory': {source: visible},
        }
        scope = 'Category: %s' % meta['label']
        self._send_hermes_request(payload, scope, reset=True)

    def _ask_hermes_all_viewable(self):
        cats = self._viewable_categories()
        if len(cats) == 1:
            self._ask_hermes_for_category(cats[0])
            return
        by_cat = self._viewable_items_by_category()
        items_by_cat = {
            c: [slim_item_for_hermes(it) for it in (by_cat.get(c) or [])[:8]]
            for c in cats
        }
        names = ', '.join(config.SOURCE_META[c]['label'] for c in cats)
        payload = {
            'mode': 'all_viewable',
            'query': self._query or '',
            'genre': self._active_genre or '',
            'seed': slim_item_for_hermes(self._seed) if self._seed else None,
            'categories': cats,
            'itemsByCategory': items_by_cat,
        }
        self._send_hermes_request(payload, 'All Viewable: %s' % names, reset=True)

    def _ask_hermes_followup(self, prompt_text):
        clean = (prompt_text or '').strip()
        if not clean:
            return
        payload = {
            'mode': 'followup',
            'followUp': clean,
            'categories': list(config.SOURCE_ORDER),
            'scopeLabel': self._hermes_scope or 'Hermes Request',
            'history': list(self._hermes_history[-10:]),
        }
        self._send_hermes_request(payload, 'Follow-up: %s' % clean[:70], reset=False, user_text=clean)

    def _send_hermes_request(self, payload, scope_label, reset=True, user_text=''):
        self._hermes_gen += 1
        gen = self._hermes_gen
        if reset:
            self._hermes_messages = []
            self._hermes_history = []
            self._hermes_recs = []
            self._hermes_intro = ''
            self._hermes_check = ''
        self._hermes_busy = True
        self._hermes_started_at = time.time()
        self._hermes_scope = scope_label
        self._hermes_tab = 'recs'
        self._hermes_messages.append({'role': 'user', 'label': scope_label, 'content': user_text or scope_label})
        self._set_prop('hermes_tab', 'recs')
        self._set_prop('hermes_busy', '1')
        self._set_prop('hermes_intro', 'Waiting for Hermes AI...')
        self._set_prop('hermes_check', 'Verifying candidate titles against Audiobookshelf, Jellyfin & Navidrome...')
        self._set_prop('hermes_empty', 'Hermes is curating & verifying your libraries... this usually takes 15-60 seconds.')
        self._render_hermes_tabs()
        self._set_view('hermes', focus_id=CID_HBTN_CANCEL)

        def worker():
            try:
                data = self._client.hermes_recommend(payload)
                if gen != self._hermes_gen or self._closed.is_set():
                    return
                self._hermes_busy = False
                self._set_prop('hermes_busy', '0')
                if not data.get('ok'):
                    err = data.get('error') or 'Hermes returned an error.'
                    self._hermes_messages.append({'role': 'error', 'content': err})
                    self._set_prop('hermes_empty', 'Hermes Error: %s' % err)
                    self._set_prop('hermes_intro', 'Hermes Error')
                    self._set_prop('hermes_check', err)
                    self._render_hermes_tabs()
                    return

                elapsed_s = float(data.get('elapsedMs') or 0) / 1000.0
                cats = data.get('categories') or self._hermes_categories
                self._hermes_categories = cats
                cat_apps = ' · '.join(config.SOURCE_META.get(c, {}).get('app', c) for c in cats)
                self._hermes_scope = '%s  ·  Checked %s  ·  %.1fs' % (
                    data.get('scopeLabel') or scope_label,
                    cat_apps,
                    elapsed_s,
                )
                self._hermes_intro = data.get('intro') or ''
                self._hermes_check = data.get('libraryCheck') or ''
                recs = data.get('recommendations') or []
                self._hermes_recs = recs
                msg_text = data.get('message') or ''
                self._hermes_history.append({'role': 'user', 'content': data.get('promptSummary') or user_text or scope_label})
                self._hermes_history.append({'role': 'assistant', 'content': msg_text})
                self._hermes_messages.append({
                    'role': 'assistant',
                    'content': msg_text,
                    'intro': self._hermes_intro,
                    'libraryCheck': self._hermes_check,
                    'elapsedMs': data.get('elapsedMs'),
                })
                self._render_hermes_tabs()
                self._render_hermes_recs()
                if recs:
                    try:
                        self.setFocusId(CID_HREC_LIST)
                    except Exception:
                        pass
            except api.ApiError as exc:
                if gen != self._hermes_gen or self._closed.is_set():
                    return
                self._hermes_busy = False
                self._set_prop('hermes_busy', '0')
                self._hermes_messages.append({'role': 'error', 'content': str(exc)})
                self._set_prop('hermes_intro', 'Hermes Request Failed')
                self._set_prop('hermes_check', str(exc))
                self._set_prop('hermes_empty', 'Hermes request failed: %s' % exc)
                self._render_hermes_tabs()

        self._spawn(worker)

    def _find_job_for_rec(self, rec):
        key = rec_key(rec.get('title'), rec.get('category'))
        for j in self._hermes_downloads:
            if rec_key(j.get('title'), j.get('category')) == key:
                return j
        return None

    def _rec_download_badge(self, rec):
        key = rec_key(rec.get('title'), rec.get('category'))
        if key in self._hermes_starting:
            return 'Starting...', 'FF38BDF8', '6638BDF8'
        job = self._find_job_for_rec(rec)
        if job and job.get('active'):
            return 'Downloading in background', 'FF38BDF8', '6638BDF8'
        if job and job.get('status') == 'completed':
            return 'Completed · View Log', 'FF10B981', '6610B981'
        if job and job.get('status') in ('failed', 'stopped', 'cancelled', 'interrupted'):
            return 'Retry Download (%s)' % job.get('status'), 'FFF59E0B', '66F59E0B'
        return 'Download via Hermes', 'FF10B981', '5510B981'

    def _render_hermes_recs(self):
        self._set_prop('hermes_intro', self._hermes_intro or 'Ask Hermes for library-verified recommendations.')
        self._set_prop(
            'hermes_check',
            ('Library Check: %s' % self._hermes_check) if self._hermes_check else 'Every suggestion is verified against Audiobookshelf, Jellyfin & Navidrome.',
        )
        try:
            ctrl = self.getControl(CID_HREC_LIST)
            prev_pos = ctrl.getSelectedPosition()
            ctrl.reset()
            for rec in self._hermes_recs:
                cat = rec.get('category') or 'movies'
                col, soft = source_colors(cat)
                dl_txt, dl_col, dl_bg = self._rec_download_badge(rec)
                li = xbmcgui.ListItem(label=rec.get('title') or 'Untitled')
                meta_bits = [b for b in (rec.get('creator'), str(rec['year']) if rec.get('year') else '') if b]
                li.setLabel2('  ·  '.join(meta_bits))
                li.setProperty('color', col)
                li.setProperty('soft', soft)
                li.setProperty('badge', badge_label(rec))
                li.setProperty('reason', rec.get('reason') or '')
                li.setProperty('dl_badge', dl_txt)
                li.setProperty('dl_color', dl_col)
                li.setProperty('dl_bg', dl_bg)
                ctrl.addItem(li)
            if self._hermes_recs and 0 <= prev_pos < len(self._hermes_recs):
                ctrl.selectItem(prev_pos)
        except Exception:
            pass

        if not self._hermes_recs:
            if not self._hermes_busy:
                if self._hermes_messages and self._hermes_messages[-1].get('role') == 'assistant':
                    self._set_prop('hermes_empty', 'Hermes replied in prose. Select "View Full Hermes Response" on the right to read it.')
                else:
                    self._set_prop('hermes_empty', 'No recommendations yet. Pick "New Recs Scope..." or "Ask Follow-up / Custom" above.')
            self._update_hermes_rec_inspector(-1)
        else:
            self._set_prop('hermes_empty', '')
            self._update_hermes_rec_inspector(0)

    def _update_hermes_rec_inspector(self, pos):
        self._last_hrec_idx = pos
        if pos < 0 or pos >= len(self._hermes_recs):
            self._set_prop('hrec_badge', 'Hermes Assistant')
            self._set_prop('hrec_title', 'No recommendation selected')
            self._set_prop('hrec_meta', '')
            last_msg = self._hermes_messages[-1].get('content', '') if self._hermes_messages else ''
            self._set_prop('hrec_reason', last_msg or 'Select a recommendation on the left to inspect or download it via Hermes.')
            self._set_prop('hrec_dl_btn', 'Download via Hermes')
            return
        rec = self._hermes_recs[pos]
        cat = rec.get('category') or 'movies'
        app_name = config.SOURCE_META.get(cat, {}).get('app', cat)
        self._set_prop('hrec_badge', '%s  ·  Target: %s' % (badge_label(rec), app_name))
        self._set_prop('hrec_title', rec.get('title') or 'Untitled')
        meta_bits = [b for b in (rec.get('creator'), str(rec['year']) if rec.get('year') else '') if b]
        self._set_prop('hrec_meta', '  ·  '.join(meta_bits))
        self._set_prop('hrec_reason', rec.get('reason') or 'No explanation provided.')
        dl_txt, _c, _bg = self._rec_download_badge(rec)
        self._set_prop('hrec_dl_btn', dl_txt)

    def _trigger_hermes_download(self, rec):
        if not rec:
            return
        existing = self._find_job_for_rec(rec)
        if existing and (existing.get('active') or existing.get('status') == 'completed'):
            self._open_hermes(tab='downloads')
            return
        cat = rec.get('category') or 'movies'
        target_app = config.SOURCE_META.get(cat, {}).get('app', cat)
        if not xbmcgui.Dialog().yesno(
            'Download via Hermes',
            'Start background download in Hermes?\n\n'
            'Title: %s\nCreator: %s\nTarget: %s (%s)\n\n'
            'Hermes will search, download, file, and verify it automatically in the background.'
            % (rec.get('title') or '', rec.get('creator') or '-', target_app, badge_label(rec)),
        ):
            return
        key = rec_key(rec.get('title'), cat)
        self._hermes_starting.add(key)
        self._render_hermes_recs()

        def worker():
            try:
                res = self._client.hermes_download(
                    title=rec.get('title') or '',
                    creator=rec.get('creator') or '',
                    year=rec.get('year'),
                    category=cat,
                    media_type=rec.get('mediaType') or '',
                )
                self._hermes_starting.discard(key)
                if not res.get('ok'):
                    kodi_bridge.notify(res.get('error') or 'Download failed to start', icon=xbmcgui.NOTIFICATION_ERROR)
                    self._render_hermes_recs()
                    return
                job = res.get('job')
                if job:
                    self._hermes_downloads = [job] + [
                        j for j in self._hermes_downloads if j.get('runId') != job.get('runId')
                    ]
                note = 'Already downloading "%s"' if res.get('duplicate') else 'Started Hermes download: "%s"'
                kodi_bridge.notify(note % (rec.get('title') or ''))
                self._update_top_buttons()
                self._render_hermes_tabs()
                self._render_hermes_recs()
                self._render_hermes_downloads()
            except api.ApiError as exc:
                self._hermes_starting.discard(key)
                kodi_bridge.notify('Download error: %s' % exc, icon=xbmcgui.NOTIFICATION_ERROR)
                self._render_hermes_recs()

        self._spawn(worker)

    def _manual_hermes_download(self):
        title = kodi_bridge.keyboard_input('Download via Hermes — Title')
        if not title:
            return
        creator = kodi_bridge.keyboard_input('Creator / Author / Artist (optional)') or ''
        choices = [
            ('Movie (Jellyfin)', 'movies', 'movie'),
            ('TV Series (Jellyfin)', 'movies', 'tv'),
            ('Audiobook (Audiobookshelf)', 'audiobooks', 'audiobook'),
            ('Music Album (Navidrome)', 'music', 'album'),
        ]
        idx = xbmcgui.Dialog().select('Select Media Type', [c[0] for c in choices])
        if idx < 0:
            return
        _lbl, cat, mtype = choices[idx]
        self._trigger_hermes_download({
            'title': title,
            'creator': creator,
            'year': None,
            'category': cat,
            'mediaType': mtype,
        })

    def _refresh_downloads_sync(self, silent=False):
        try:
            data = self._client.hermes_downloads()
            if self._closed.is_set() or not data.get('ok'):
                return
            self._hermes_downloads = data.get('jobs') or []
            self._update_top_buttons()
            if self._view == 'hermes':
                self._render_hermes_tabs()
                self._render_hermes_downloads()
                if self._hermes_tab == 'recs':
                    self._render_hermes_recs()
        except Exception as exc:
            if not silent:
                kodi_bridge.notify('Could not refresh downloads: %s' % exc, icon=xbmcgui.NOTIFICATION_ERROR)

    def _render_hermes_downloads(self):
        jobs = self._hermes_downloads
        try:
            ctrl = self.getControl(CID_HDL_LIST)
            prev_pos = ctrl.getSelectedPosition()
            ctrl.reset()
            for j in jobs:
                cat = j.get('category') or 'movies'
                col, soft = source_colors(cat)
                status = (j.get('status') or 'unknown').lower()
                if j.get('active'):
                    st_lbl = 'Queued' if status == 'queued' else 'Downloading...'
                    st_col, st_bg = 'FF38BDF8', '6638BDF8'
                elif status == 'completed':
                    st_lbl = 'Completed'
                    st_col, st_bg = 'FF10B981', '6610B981'
                else:
                    st_lbl = status.title()
                    st_col, st_bg = 'FFF87171', '66F87171'

                li = xbmcgui.ListItem(label=j.get('title') or 'Untitled')
                sub_bits = [
                    j.get('creator') or '',
                    str(j['year']) if j.get('year') else '',
                    config.SOURCE_META.get(cat, {}).get('app', cat),
                ]
                li.setLabel2('  ·  '.join(b for b in sub_bits if b))
                li.setProperty('color', col)
                li.setProperty('soft', soft)
                li.setProperty('badge', badge_label(j))
                li.setProperty('status_label', st_lbl)
                li.setProperty('status_color', st_col)
                li.setProperty('status_bg', st_bg)
                li.setProperty('age', fmt_relative_time(j.get('createdAt')))
                ctrl.addItem(li)
            if jobs and 0 <= prev_pos < len(jobs):
                ctrl.selectItem(prev_pos)
        except Exception:
            pass

        if not jobs:
            self._set_prop('hdl_empty', 'No background downloads yet. Select "Download via Hermes" on any recommendation or use "Manual Download...".')
            self._update_hermes_dl_inspector(-1)
        else:
            self._set_prop('hdl_empty', '')
            self._update_hermes_dl_inspector(0)

    def _update_hermes_dl_inspector(self, pos):
        self._last_hdl_idx = pos
        if pos < 0 or pos >= len(self._hermes_downloads):
            self._set_prop('hdl_badge', 'Background Downloads')
            self._set_prop('hdl_title', 'No download selected')
            self._set_prop('hdl_meta', '')
            self._set_prop('hdl_log', 'Hermes downloads run durably on the server even after you close Kodi.')
            self._set_prop('hdl_action_btn', '')
            return
        j = self._hermes_downloads[pos]
        cat = j.get('category') or 'movies'
        app_name = config.SOURCE_META.get(cat, {}).get('app', cat)
        status = (j.get('status') or 'unknown').lower()
        self._set_prop('hdl_badge', '%s  ·  %s  ·  %s' % (badge_label(j), app_name, status.upper()))
        self._set_prop('hdl_title', j.get('title') or 'Untitled')
        meta_bits = [
            j.get('creator') or '',
            str(j['year']) if j.get('year') else '',
            fmt_relative_time(j.get('createdAt')),
            'Run %s' % (j.get('runId') or '')[:12],
        ]
        self._set_prop('hdl_meta', '  ·  '.join(b for b in meta_bits if b))
        if j.get('error'):
            log_text = 'ERROR:\n%s\n\n%s' % (j['error'], j.get('output') or '')
        elif j.get('output'):
            log_text = j['output']
        elif j.get('active'):
            log_text = 'Hermes is currently searching, downloading, and filing this title in the background...\n\nStatus refreshes automatically every 6 seconds.'
        else:
            log_text = 'No output log recorded.'
        self._set_prop('hdl_log', log_text)
        if j.get('active'):
            self._set_prop('hdl_action_btn', 'Stop Download')
        elif status != 'completed':
            self._set_prop('hdl_action_btn', 'Retry Download')
        else:
            self._set_prop('hdl_action_btn', '')

    def _selected_hermes_rec(self):
        if not self._hermes_recs:
            return None
        try:
            pos = self.getControl(CID_HREC_LIST).getSelectedPosition()
            if 0 <= pos < len(self._hermes_recs):
                return self._hermes_recs[pos]
        except Exception:
            pass
        return self._hermes_recs[0]

    def _selected_hermes_job(self):
        if not self._hermes_downloads:
            return None
        try:
            pos = self.getControl(CID_HDL_LIST).getSelectedPosition()
            if 0 <= pos < len(self._hermes_downloads):
                return self._hermes_downloads[pos]
        except Exception:
            pass
        return self._hermes_downloads[0]

    # ---------------- Interactive Pickers & Menus ----------------

    def _open_search_keyboard(self):
        query = kodi_bridge.keyboard_input('OmniSearch — Semantic Search', self._query)
        if query is not None:
            self._run_search(query)

    def _open_prompts_picker(self):
        recent = self._store.list_recent()
        entries = []
        values = []
        for q in recent:
            entries.append('[Recent]  %s' % q)
            values.append(q)
        for p in config.CURATED_PROMPTS:
            entries.append('[Prompt]  %s' % p)
            values.append(p)
        idx = xbmcgui.Dialog().select('Recent Searches & Mood Prompts', entries)
        if idx >= 0:
            self._run_search(values[idx])

    def _open_vibe_picker(self):
        entries = ['All vibes'] + list(self._top_genres)
        idx = xbmcgui.Dialog().select('Pick a Discovery Genre / Vibe', entries)
        if idx < 0:
            return
        chosen = '' if idx == 0 else entries[idx]
        self._spawn(self._load_discover_sync, chosen)

    def _open_hermes_scope_menu(self):
        options = [
            ('All Viewable Categories', 'all'),
            ('Audiobooks (Audiobookshelf)', 'audiobooks'),
            ('Movies & TV (Jellyfin)', 'movies'),
            ('Music (Navidrome)', 'music'),
            ('Custom Question to Hermes...', 'custom'),
        ]
        idx = xbmcgui.Dialog().select('Ask Hermes for Verified Recommendations', [o[0] for o in options])
        if idx < 0:
            return
        mode = options[idx][1]
        if mode == 'all':
            self._ask_hermes_all_viewable()
        elif mode == 'custom':
            text = kodi_bridge.keyboard_input('Ask Hermes (e.g. "cozy sci-fi audiobooks like Becky Chambers")')
            if text:
                self._ask_hermes_followup(text)
        else:
            self._ask_hermes_for_category(mode)

    def _open_item_context_menu(self, item):
        if not item:
            return
        saved = self._store.is_saved(item.get('uid'))
        pb = kodi_bridge.find_kodi_playback(item)
        actions = [
            ('Open Full Details', 'detail'),
            ('More Like This (All Libraries)', 'similar'),
            ('Ask Hermes for Recs (This Item)', 'hermes'),
            ('Remove from Saved Queue' if saved else 'Save to Queue', 'save'),
        ]
        if pb:
            actions.append((pb['label'], 'play'))
        idx = xbmcgui.Dialog().contextmenu([a[0] for a in actions])
        if idx < 0:
            return
        act = actions[idx][1]
        if act == 'detail':
            self._open_detail(item)
        elif act == 'similar':
            self._run_more_like(item['source'], item['idx'], item.get('title', ''))
        elif act == 'hermes':
            self._ask_hermes_for_item(item)
        elif act == 'save':
            self._toggle_save_item(item)
        elif act == 'play':
            self._handle_play_item(item, pb)

    def _open_settings_and_reload(self):
        self._settings = kodi_bridge.open_settings()
        self._sort_idx = self._settings['default_sort']
        self._covers.enabled = self._settings['cache_covers']
        self._client = kodi_bridge.build_client(self._settings)
        if not self._client.configured():
            self._show_setup(
                'Connect to your OmniSearch server',
                'Enter your OmniSearch server URL and credentials in Settings to begin.',
            )
            return
        self._set_view('browse', focus_id=CID_SEARCH)
        self._start_initial_load()

    # ---------------- Event Dispatch ----------------

    def onAction(self, action):
        aid = action.getId()
        if aid in NAV_ACTIONS:
            self._sync_inspector_from_list()
            return

        if aid == ACTION_CONTEXT_MENU and self._view == 'browse':
            self._open_item_context_menu(self._selected_browse_item())
            return

        if aid in BACK_ACTIONS:
            if self._view == 'detail':
                if self._detail_stack:
                    prev = self._detail_stack.pop()
                    self._open_detail(prev, push_stack=False)
                else:
                    self._set_view('browse', focus_id=CID_BROWSE_LIST)
                return
            if self._view == 'hermes':
                self._set_view('browse', focus_id=CID_BROWSE_LIST)
                return
            if self._view == 'browse' and self._browse_mode != 'discover':
                self._spawn(self._load_discover_sync, '')
                return
            self.close()

    def onClick(self, cid):
        # Top bar
        if cid == CID_SEARCH:
            self._open_search_keyboard()
        elif cid == CID_DISCOVER:
            self._set_view('browse')
            self._spawn(self._load_discover_sync, '')
        elif cid == CID_HERMES:
            self._open_hermes()
        elif cid == CID_SAVED:
            self._show_saved_queue()
        elif cid == CID_SETTINGS:
            self._open_settings_and_reload()
        elif cid == CID_EXIT or cid == CID_SETUP_CLOSE:
            self.close()

        # Setup view
        elif cid == CID_SETUP_SETTINGS:
            self._open_settings_and_reload()
        elif cid == CID_SETUP_RETRY:
            self._client = kodi_bridge.build_client(self._settings)
            self._client.clear_session()
            self._set_view('browse', focus_id=CID_SEARCH)
            self._start_initial_load()

        # Browse toolbar
        elif cid == CID_TAB_ALL:
            self._filter_source = 'all'
            self._render_browse_list()
        elif cid == CID_TAB_ABS:
            self._filter_source = 'audiobooks'
            self._render_browse_list()
        elif cid == CID_TAB_MOVIES:
            self._filter_source = 'movies'
            self._render_browse_list()
        elif cid == CID_TAB_MUSIC:
            self._filter_source = 'music'
            self._render_browse_list()
        elif cid == CID_SORT_VIBE:
            if self._browse_mode == 'discover':
                self._open_vibe_picker()
            elif self._browse_mode in ('search', 'similar'):
                self._sort_idx = (self._sort_idx + 1) % len(config.SORT_MODES)
                self._render_browse_list()
        elif cid == CID_PROMPTS:
            self._open_prompts_picker()
        elif cid == CID_HERMES_VIEW:
            self._open_hermes_scope_menu()
        elif cid == CID_SHUFFLE_RESET:
            if self._browse_mode == 'discover':
                self._spawn(self._load_discover_sync, self._active_genre)
            elif self._browse_mode == 'queue':
                if self._all_items and xbmcgui.Dialog().yesno('Saved Queue', 'Clear all saved bookmarks?'):
                    self._store.clear_saved()
                    self._all_items = []
                    self._update_top_buttons()
                    self._render_browse_list()
            else:
                self._spawn(self._load_discover_sync, '')

        # Browse list & inspector
        elif cid == CID_BROWSE_LIST:
            item = self._selected_browse_item()
            if item:
                self._detail_stack = []
                self._open_detail(item, push_stack=False)
        elif cid == CID_INSP_DETAIL:
            item = self._selected_browse_item()
            if item:
                self._detail_stack = []
                self._open_detail(item, push_stack=False)
        elif cid == CID_INSP_SIMILAR:
            item = self._selected_browse_item()
            if item:
                self._run_more_like(item['source'], item['idx'], item.get('title', ''))
        elif cid == CID_INSP_HERMES:
            item = self._selected_browse_item()
            if item:
                self._ask_hermes_for_item(item)
        elif cid == CID_INSP_SAVE:
            self._toggle_save_item(self._selected_browse_item())
        elif cid == CID_INSP_PLAY:
            self._handle_play_item(self._selected_browse_item(), self._insp_playback)

        # Detail view
        elif cid == CID_DET_HERMES:
            if self._detail_item:
                self._ask_hermes_for_item(self._detail_item)
        elif cid == CID_DET_SIMILAR:
            if self._detail_item:
                self._run_more_like(
                    self._detail_item['source'],
                    self._detail_item['idx'],
                    self._detail_item.get('title', ''),
                )
        elif cid == CID_DET_SAVE:
            self._toggle_save_item(self._detail_item)
        elif cid == CID_DET_PLAY:
            if self._detail_item:
                self._handle_play_item(self._detail_item, self._detail_playback)
        elif cid == CID_DET_BACK:
            if self._detail_stack:
                prev = self._detail_stack.pop()
                self._open_detail(prev, push_stack=False)
            else:
                self._set_view('browse', focus_id=CID_BROWSE_LIST)
        elif cid == CID_DET_RELATED:
            try:
                pos = self.getControl(CID_DET_RELATED).getSelectedPosition()
                if 0 <= pos < len(self._detail_related):
                    self._open_detail(self._detail_related[pos], push_stack=True)
            except Exception:
                pass

        # Hermes toolbar & views
        elif cid == CID_HTAB_RECS:
            self._open_hermes(tab='recs')
        elif cid == CID_HTAB_DL:
            self._open_hermes(tab='downloads')
        elif cid == CID_HBTN_FOLLOWUP:
            if self._hermes_busy:
                kodi_bridge.notify('Hermes is currently busy. Cancel or wait for it to finish.')
                return
            text = kodi_bridge.keyboard_input('Ask Hermes a follow-up or recommendation prompt')
            if text:
                self._ask_hermes_followup(text)
        elif cid == CID_HBTN_SCOPE:
            self._open_hermes_scope_menu()
        elif cid == CID_HBTN_MANUAL_DL:
            self._manual_hermes_download()
        elif cid == CID_HBTN_CLEAR:
            if self._hermes_tab == 'recs':
                self._hermes_gen += 1
                self._hermes_busy = False
                self._hermes_messages = []
                self._hermes_history = []
                self._hermes_recs = []
                self._hermes_intro = ''
                self._hermes_check = ''
                self._hermes_scope = ''
                self._render_hermes_tabs()
                self._render_hermes_recs()
            else:
                self._spawn(self._refresh_downloads_sync, False)
        elif cid == CID_HBTN_BACK:
            self._set_view('browse', focus_id=CID_BROWSE_LIST)
        elif cid == CID_HBTN_CANCEL:
            self._hermes_gen += 1
            self._hermes_busy = False
            self._set_prop('hermes_busy', '0')
            self._set_prop('hermes_scope', 'Request cancelled.')
            self._set_prop('hermes_empty', 'Request cancelled.')
            self._render_hermes_tabs()

        # Hermes Recommendations actions
        elif cid == CID_HREC_LIST or cid == CID_HREC_DL:
            self._trigger_hermes_download(self._selected_hermes_rec())
        elif cid == CID_HREC_SEARCH:
            rec = self._selected_hermes_rec()
            if rec:
                q = ' '.join(b for b in (rec.get('title'), rec.get('creator')) if b)
                self._run_search(q)
        elif cid == CID_HREC_FOLLOWUP:
            rec = self._selected_hermes_rec()
            if rec:
                default = 'More recommendations like "%s"' % (rec.get('title') or '')
                text = kodi_bridge.keyboard_input('Follow-up about %s' % (rec.get('title') or ''), default)
                if text:
                    self._ask_hermes_followup(text)
        elif cid == CID_HREC_CROSS:
            self._ask_hermes_followup(
                'Also recommend 2 movies/TV shows, 2 audiobooks, and 2 music albums with this same vibe '
                'that are not already in my libraries.'
            )
        elif cid == CID_HREC_FULL:
            chunks = []
            for m in self._hermes_messages:
                role = (m.get('role') or '').upper()
                chunks.append('[%s] %s' % (role, m.get('content') or ''))
            body = '\n\n---\n\n'.join(chunks) or 'No Hermes conversation yet.'
            xbmcgui.Dialog().textviewer('Hermes Conversation', body)

        # Hermes Downloads actions
        elif cid == CID_HDL_LIST or cid == CID_HDL_LOG:
            job = self._selected_hermes_job()
            if job:
                txt = (
                    'Title: %s\nCreator: %s\nCategory: %s\nStatus: %s\nRun ID: %s\n\n%s'
                    % (
                        job.get('title') or '',
                        job.get('creator') or '-',
                        badge_label(job),
                        job.get('status') or '',
                        job.get('runId') or '',
                        job.get('error') or job.get('output') or '(No output yet — still running in Hermes.)',
                    )
                )
                xbmcgui.Dialog().textviewer('Hermes Download Log', txt)
        elif cid == CID_HDL_REFRESH:
            self._spawn(self._refresh_downloads_sync, False)
        elif cid == CID_HDL_ACTION:
            job = self._selected_hermes_job()
            if not job:
                return
            if job.get('active'):
                if xbmcgui.Dialog().yesno('Stop Download', 'Stop active Hermes download for "%s"?' % job.get('title', '')):
                    def stop_worker():
                        try:
                            self._client.hermes_stop_download(job['runId'])
                            kodi_bridge.notify('Stopped download: %s' % job.get('title', ''))
                            self._refresh_downloads_sync(silent=True)
                        except api.ApiError as exc:
                            kodi_bridge.notify('Stop failed: %s' % exc, icon=xbmcgui.NOTIFICATION_ERROR)
                    self._spawn(stop_worker)
            else:
                self._trigger_hermes_download({
                    'title': job.get('title') or '',
                    'creator': job.get('creator') or '',
                    'year': job.get('year'),
                    'category': job.get('category') or 'movies',
                    'mediaType': job.get('mediaType') or '',
                })
        elif cid == CID_HDL_DISMISS:
            job = self._selected_hermes_job()
            if not job:
                return
            def dismiss_worker():
                try:
                    self._client.hermes_delete_download(job['runId'])
                    self._refresh_downloads_sync(silent=True)
                except api.ApiError as exc:
                    kodi_bridge.notify('Dismiss failed: %s' % exc, icon=xbmcgui.NOTIFICATION_ERROR)
            self._spawn(dismiss_worker)
        elif cid == CID_HDL_CLEAR:
            def clear_worker():
                try:
                    res = self._client.hermes_clear_downloads()
                    kodi_bridge.notify('Cleared %d finished downloads' % int(res.get('cleared') or 0))
                    self._refresh_downloads_sync(silent=True)
                except api.ApiError as exc:
                    kodi_bridge.notify('Clear failed: %s' % exc, icon=xbmcgui.NOTIFICATION_ERROR)
            self._spawn(clear_worker)


def run():
    win = OmniSearchWindow('omnisearch.xml', kodi_bridge.addon_path(), 'Default', '1080i')
    try:
        win.doModal()
    finally:
        del win
