"""Local disk cache for cover art and persistent user state (saved queue & recent searches).

No Kodi imports so everything is directly unit-testable.
"""

import hashlib
import json
import os
import shutil
import threading
import time
from concurrent.futures import ThreadPoolExecutor

MAX_RECENT = 12
MAX_COVER_FILES = 600


def _atomic_write_json(path, data):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


class StateStore:
    """Persists saved cross-media queue and recent search queries."""

    def __init__(self, path):
        self.path = path
        self._lock = threading.Lock()
        self.saved = []
        self.recent = []
        self._load()

    def _load(self):
        if not self.path or not os.path.isfile(self.path):
            return
        try:
            with open(self.path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            if isinstance(data, dict):
                self.saved = data.get('saved') if isinstance(data.get('saved'), list) else []
                self.recent = data.get('recent') if isinstance(data.get('recent'), list) else []
        except Exception:
            self.saved = []
            self.recent = []

    def _save(self):
        if not self.path:
            return
        try:
            _atomic_write_json(self.path, {'saved': self.saved, 'recent': self.recent})
        except Exception:
            pass

    def is_saved(self, uid):
        with self._lock:
            return any(it.get('uid') == uid for it in self.saved)

    def toggle_save(self, item):
        """Toggle bookmark state; returns True if now saved, False if removed."""
        uid = item.get('uid') or ('%s:%s' % (item.get('source', ''), item.get('idx', '')))
        with self._lock:
            for i, existing in enumerate(self.saved):
                if existing.get('uid') == uid:
                    self.saved.pop(i)
                    self._save()
                    return False
            self.saved.insert(0, {
                'uid': uid,
                'source': item.get('source', ''),
                'sourceLabel': item.get('sourceLabel', ''),
                'appName': item.get('appName', ''),
                'idx': item.get('idx', 0),
                'id': item.get('id'),
                'title': item.get('title') or 'Untitled',
                'subtitle': item.get('subtitle') or '',
                'mediaType': item.get('mediaType') or '',
                'year': item.get('year'),
                'genres': (item.get('genres') or [])[:4],
                'duration_ms': item.get('duration_ms'),
                'cover': item.get('cover') or '',
                'openUrl': item.get('openUrl'),
                'snippet': item.get('snippet') or '',
            })
            self._save()
            return True

    def clear_saved(self):
        with self._lock:
            self.saved = []
            self._save()

    def list_saved(self):
        with self._lock:
            return [dict(it) for it in self.saved]

    def push_recent(self, query):
        clean = (query or '').strip()
        if not clean:
            return
        with self._lock:
            self.recent = [clean] + [q for q in self.recent if q.lower() != clean.lower()]
            self.recent = self.recent[:MAX_RECENT]
            self._save()

    def list_recent(self):
        with self._lock:
            return list(self.recent)


class CoverCache:
    """Downloads authenticated OmniSearch cover artwork to local disk for Kodi display."""

    def __init__(self, cache_dir, enabled=True, max_files=MAX_COVER_FILES):
        self.cache_dir = cache_dir
        self.enabled = bool(enabled)
        self.max_files = max_files
        self._lock = threading.Lock()
        self._inflight = set()
        self._pool = ThreadPoolExecutor(max_workers=4)
        if self.cache_dir:
            os.makedirs(self.cache_dir, exist_ok=True)

    def _path_for(self, cover_path, content_type=''):
        digest = hashlib.sha256(cover_path.encode('utf-8')).hexdigest()[:24]
        ext = os.path.splitext(cover_path.split('?')[0])[1].lower()
        if ext not in ('.webp', '.jpg', '.jpeg', '.png'):
            if 'png' in content_type:
                ext = '.png'
            elif 'jpeg' in content_type or 'jpg' in content_type:
                ext = '.jpg'
            else:
                ext = '.webp'
        return os.path.join(self.cache_dir, digest + ext)

    def lookup(self, cover_path):
        """Return existing local path if cached, else empty string."""
        if not self.enabled or not cover_path or not self.cache_dir:
            return ''
        path = self._path_for(cover_path)
        if os.path.isfile(path) and os.path.getsize(path) > 0:
            return path
        return ''

    def ensure(self, client, cover_path):
        """Synchronously ensure cover is downloaded locally; returns local path or ''."""
        if not self.enabled or not cover_path or not self.cache_dir or client is None:
            return ''
        hit = self.lookup(cover_path)
        if hit:
            return hit
        try:
            data, ctype = client.fetch_cover(cover_path)
            if not data:
                return ''
            dst = self._path_for(cover_path, ctype)
            tmp = dst + '.tmp.%d' % threading.get_ident()
            with open(tmp, 'wb') as f:
                f.write(data)
            os.replace(tmp, dst)
            self._prune_if_needed()
            return dst
        except Exception:
            return ''

    def prefetch_async(self, client, cover_paths, on_ready=None):
        """Queue missing covers for background download, calling on_ready(cover_path, local_path)."""
        if not self.enabled or not self.cache_dir or client is None:
            return
        for raw in cover_paths:
            if not raw:
                continue
            hit = self.lookup(raw)
            if hit:
                if on_ready:
                    try:
                        on_ready(raw, hit)
                    except Exception:
                        pass
                continue
            with self._lock:
                if raw in self._inflight:
                    continue
                self._inflight.add(raw)
            self._pool.submit(self._worker, client, raw, on_ready)

    def _worker(self, client, cover_path, on_ready):
        try:
            local = self.ensure(client, cover_path)
            if local and on_ready:
                try:
                    on_ready(cover_path, local)
                except Exception:
                    pass
        finally:
            with self._lock:
                self._inflight.discard(cover_path)

    def _prune_if_needed(self):
        with self._lock:
            try:
                entries = [
                    os.path.join(self.cache_dir, name)
                    for name in os.listdir(self.cache_dir)
                    if not name.endswith('.tmp')
                ]
                if len(entries) <= self.max_files:
                    return
                entries.sort(key=lambda p: os.path.getmtime(p))
                for stale in entries[: len(entries) - int(self.max_files * 0.8)]:
                    try:
                        os.remove(stale)
                    except OSError:
                        pass
            except OSError:
                pass

    def clear(self):
        if not self.cache_dir or not os.path.isdir(self.cache_dir):
            return
        with self._lock:
            for name in os.listdir(self.cache_dir):
                full = os.path.join(self.cache_dir, name)
                try:
                    if os.path.isdir(full):
                        shutil.rmtree(full)
                    else:
                        os.remove(full)
                except OSError:
                    pass

    def close(self):
        try:
            self._pool.shutdown(wait=False)
        except Exception:
            pass
