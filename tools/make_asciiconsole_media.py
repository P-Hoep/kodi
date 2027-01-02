"""Generate all static fonts, CRT textures, UI icons, icon.png and fanart.jpg for skin.asciiconsole.

Run from the repository root:
    python3 tools/make_asciiconsole_media.py
"""

import math
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
SKIN = os.path.join(ROOT, 'skin.asciiconsole')
MEDIA = os.path.join(SKIN, 'media')
ICONS = os.path.join(MEDIA, 'icons')
FONTS = os.path.join(SKIN, 'fonts')
RESOURCES = os.path.join(SKIN, 'resources')
VAR_FONT = os.path.join(HERE, '.wordclock-fonts', 'JetBrainsMono[wght].ttf')


def ensure_dirs():
    for d in (MEDIA, ICONS, FONTS, RESOURCES):
        os.makedirs(d, exist_ok=True)


def build_fonts():
    """Instantiate static Regular, SemiBold, and Bold TTFs from JetBrainsMono[wght].ttf."""
    specs = [
        ('JetBrainsMono-Regular.ttf', 400),
        ('JetBrainsMono-SemiBold.ttf', 600),
        ('JetBrainsMono-Bold.ttf', 700),
    ]
    for filename, wght in specs:
        out_path = os.path.join(FONTS, filename)
        tt = TTFont(VAR_FONT)
        inst = instantiateVariableFont(tt, {'wght': wght}, inplace=False)
        inst.save(out_path)
    ofl_path = os.path.join(FONTS, 'OFL.txt')
    with open(ofl_path, 'w', encoding='utf-8') as f:
        f.write(
            "JetBrains Mono is licensed under the SIL Open Font License, Version 1.1.\n"
            "Copyright 2020 The JetBrains Mono Project Authors (https://github.com/JetBrains/JetBrainsMono).\n"
            "This Font Software is licensed under the SIL Open Font License, Version 1.1.\n"
            "See https://scripts.sil.org/OFL for full license terms.\n"
        )


def save_png(img, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path, 'PNG', optimize=True)


def build_core_textures():
    # 1. Pure white 4x4 (tinted via colordiffuse in XML)
    save_png(Image.new('RGBA', (4, 4), (255, 255, 255, 255)), os.path.join(MEDIA, 'white.png'))

    # 2. Pure black 4x4
    save_png(Image.new('RGBA', (4, 4), (0, 0, 0, 255)), os.path.join(MEDIA, 'black.png'))

    # 3. Top neon gradient rule: #00FF66 -> #00E5FF -> subtle fade (1920x6)
    w, h = 1920, 6
    grad = Image.new('RGBA', (w, h))
    px = grad.load()
    for x in range(w):
        t = x / (w - 1)
        if t < 0.55:
            u = t / 0.55
            r = int(0)
            g = int(255 * (1 - u) + 229 * u)
            b = int(102 * (1 - u) + 255 * u)
            a = 255
        else:
            u = (t - 0.55) / 0.45
            r = 0
            g = int(229 * (1 - u) + 255 * u)
            b = int(255 * (1 - u) + 102 * u)
            a = int(255 * (1 - 0.72 * u))
        for y in range(h):
            # Core bright 3px at top + subtle 3px glow below
            ya = a if y < 3 else int(a * (0.45 if y == 3 else 0.18 if y == 4 else 0.06))
            px[x, y] = (r, g, b, ya)
    save_png(grad, os.path.join(MEDIA, 'top-bar-gradient.png'))

    # 4. CRT horizontal scanlines overlay (white alpha, tinted by colordiffuse="scanline")
    # 8x1080 repeating every 4px: 1px phosphor line @ alpha 11/255, 3px transparent
    scan = Image.new('RGBA', (8, 1080), (0, 0, 0, 0))
    spx = scan.load()
    for y in range(0, 1080, 4):
        for x in range(8):
            spx[x, y] = (255, 255, 255, 11)
    save_png(scan, os.path.join(MEDIA, 'crt-scanlines.png'))

    # 5. Subtle CRT edge vignette (320x180)
    vw, vh = 320, 180
    vig = Image.new('RGBA', (vw, vh), (0, 0, 0, 0))
    vpx = vig.load()
    for y in range(vh):
        dy = (y / (vh - 1) - 0.5) * 2.0
        for x in range(vw):
            dx = (x / (vw - 1) - 0.5) * 2.0
            dist = math.sqrt(dx * dx * 0.85 + dy * dy)
            edge = max(0.0, min(1.0, (dist - 0.62) / 0.58))
            a = int((edge ** 2) * 115)
            vpx[x, y] = (0, 0, 0, a)
    save_png(vig, os.path.join(MEDIA, 'crt-vignette.png'))

    # 6. Sharp 9-slice border frame (32x32, 2px crisp white border, transparent interior)
    fb = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(fb)
    d.rounded_rectangle([0, 0, 31, 31], radius=3, outline=(255, 255, 255, 255), width=2)
    save_png(fb, os.path.join(MEDIA, 'frame-border.png'))

    # 7. Crisp thin 1px 9-slice border (32x32)
    ft = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(ft)
    d.rounded_rectangle([0, 0, 31, 31], radius=2, outline=(255, 255, 255, 255), width=1)
    save_png(ft, os.path.join(MEDIA, 'frame-thin.png'))

    # 8. Focus frame with crisp 3px border + soft outer phosphor glow (48x48, 9-slice border="12")
    # Inner bright frame sits at [6, 6, 41, 41] so glow bleeds cleanly outward
    glow_src = Image.new('RGBA', (48, 48), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow_src)
    gd.rounded_rectangle([6, 6, 41, 41], radius=3, outline=(255, 255, 255, 210), width=4)
    glow = glow_src.filter(ImageFilter.GaussianBlur(radius=3.5))
    cd = ImageDraw.Draw(glow)
    cd.rounded_rectangle([6, 6, 41, 41], radius=3, outline=(255, 255, 255, 255), width=3)
    save_png(glow, os.path.join(MEDIA, 'frame-focus.png'))

    # 9. Solid focus block with subtle rounded 3px corners (32x32, 9-slice border="6")
    fs = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(fs)
    d.rounded_rectangle([0, 0, 31, 31], radius=3, fill=(255, 255, 255, 255))
    save_png(fs, os.path.join(MEDIA, 'solid-rounded.png'))

    # 10. Progress bar background track (64x16, 1px white outline + faint interior)
    pt = Image.new('RGBA', (64, 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(pt)
    d.rectangle([0, 0, 63, 15], fill=(255, 255, 255, 28), outline=(255, 255, 255, 160), width=1)
    save_png(pt, os.path.join(MEDIA, 'progress-track.png'))

    # 11. Segmented ASCII-block progress fill (256x16, 10px solid blocks separated by 2px gaps)
    pf = Image.new('RGBA', (256, 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(pf)
    for x in range(2, 254, 12):
        d.rectangle([x, 2, min(x + 9, 253), 13], fill=(255, 255, 255, 255))
    save_png(pf, os.path.join(MEDIA, 'progress-fill.png'))

    # 12. Solid progress fill (32x16) for small/thin bars
    pfs = Image.new('RGBA', (32, 16), (255, 255, 255, 255))
    save_png(pfs, os.path.join(MEDIA, 'progress-solid.png'))

    # 13. Radio toggle buttons (64x32): [■] ON and [ ] OFF in sharp terminal style
    ron = Image.new('RGBA', (64, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(ron)
    d.rounded_rectangle([2, 3, 61, 28], radius=2, outline=(255, 255, 255, 255), width=2)
    d.rectangle([32, 7, 57, 24], fill=(255, 255, 255, 255))
    d.rectangle([8, 12, 24, 19], fill=(255, 255, 255, 90))
    save_png(ron, os.path.join(MEDIA, 'radio-on.png'))

    roff = Image.new('RGBA', (64, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(roff)
    d.rounded_rectangle([2, 3, 61, 28], radius=2, outline=(255, 255, 255, 160), width=2)
    d.rectangle([7, 7, 26, 24], fill=(255, 255, 255, 140))
    save_png(roff, os.path.join(MEDIA, 'radio-off.png'))

    # 14. Slider track & terminal block nib
    st = Image.new('RGBA', (160, 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(st)
    d.rectangle([0, 8, 159, 15], fill=(255, 255, 255, 45), outline=(255, 255, 255, 150), width=1)
    save_png(st, os.path.join(MEDIA, 'slider-track.png'))

    sn = Image.new('RGBA', (18, 28), (0, 0, 0, 0))
    d = ImageDraw.Draw(sn)
    d.rounded_rectangle([1, 1, 16, 26], radius=2, fill=(255, 255, 255, 255))
    save_png(sn, os.path.join(MEDIA, 'slider-nib.png'))

    # 15. OSD gradient fades (bottom & top)
    osdb = Image.new('RGBA', (16, 420), (0, 0, 0, 0))
    opx = osdb.load()
    for y in range(420):
        t = y / 419.0
        a = int((t ** 1.45) * 238)
        for x in range(16):
            opx[x, y] = (3, 6, 4, a)
    save_png(osdb, os.path.join(MEDIA, 'osd-fade-bottom.png'))

    osdt = osdb.transpose(Image.FLIP_TOP_BOTTOM)
    save_png(osdt, os.path.join(MEDIA, 'osd-fade-top.png'))

    # 16. Color button mask (64x32)
    cm = Image.new('RGBA', (64, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(cm)
    d.rounded_rectangle([4, 4, 59, 27], radius=2, fill=(255, 255, 255, 255))
    save_png(cm, os.path.join(MEDIA, 'color-mask.png'))

    # 17. Busy spinner ring (96x96 segmented arc)
    ring = Image.new('RGBA', (96, 96), (0, 0, 0, 0))
    d = ImageDraw.Draw(ring)
    d.arc([8, 8, 88, 88], start=0, end=270, fill=(255, 255, 255, 255), width=6)
    d.arc([18, 18, 78, 78], start=180, end=330, fill=(255, 255, 255, 130), width=3)
    save_png(ring, os.path.join(MEDIA, 'busy-ring.png'))

    # 18. Pointer cursors (32x32 sharp terminal arrow)
    ptr = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(ptr)
    d.polygon([(3, 2), (3, 26), (10, 19), (16, 29), (20, 27), (14, 17), (23, 17)], fill=(0, 255, 102, 255), outline=(3, 6, 4, 255))
    save_png(ptr, os.path.join(MEDIA, 'pointer.png'))


def draw_icon(name, fn, size=64):
    # Render at 2x for crisp antialiasing then downsample
    S = size * 2
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    fn(d, S)
    img = img.resize((size, size), Image.LANCZOS)
    save_png(img, os.path.join(ICONS, f'{name}.png'))


def build_icons():
    W = (255, 255, 255, 255)
    WD = (255, 255, 255, 180)

    def stroke_w(S):
        return max(4, S // 16)

    # Arrows / chevrons
    draw_icon('arrow-up', lambda d, S: d.polygon([(S*0.5, S*0.26), (S*0.78, S*0.70), (S*0.22, S*0.70)], fill=W))
    draw_icon('arrow-down', lambda d, S: d.polygon([(S*0.5, S*0.74), (S*0.78, S*0.30), (S*0.22, S*0.30)], fill=W))
    draw_icon('arrow-left', lambda d, S: d.polygon([(S*0.26, S*0.5), (S*0.72, S*0.22), (S*0.72, S*0.78)], fill=W))
    draw_icon('arrow-right', lambda d, S: d.polygon([(S*0.74, S*0.5), (S*0.28, S*0.22), (S*0.28, S*0.78)], fill=W))

    # Media transport
    draw_icon('play', lambda d, S: d.polygon([(S*0.30, S*0.20), (S*0.80, S*0.50), (S*0.30, S*0.80)], fill=W))

    def _pause(d, S):
        d.rectangle([S*0.26, S*0.22, S*0.44, S*0.78], fill=W)
        d.rectangle([S*0.56, S*0.22, S*0.74, S*0.78], fill=W)
    draw_icon('pause', _pause)

    draw_icon('stop', lambda d, S: d.rectangle([S*0.25, S*0.25, S*0.75, S*0.75], fill=W))

    def _rw(d, S):
        d.polygon([(S*0.16, S*0.50), (S*0.50, S*0.24), (S*0.50, S*0.76)], fill=W)
        d.polygon([(S*0.50, S*0.50), (S*0.84, S*0.24), (S*0.84, S*0.76)], fill=W)
    draw_icon('rw', _rw)

    def _ff(d, S):
        d.polygon([(S*0.50, S*0.50), (S*0.16, S*0.24), (S*0.16, S*0.76)], fill=W)
        d.polygon([(S*0.84, S*0.50), (S*0.50, S*0.24), (S*0.50, S*0.76)], fill=W)
    draw_icon('ff', _ff)

    def _prev(d, S):
        d.rectangle([S*0.20, S*0.24, S*0.32, S*0.76], fill=W)
        d.polygon([(S*0.36, S*0.50), (S*0.78, S*0.24), (S*0.78, S*0.76)], fill=W)
    draw_icon('prev', _prev)

    def _next(d, S):
        d.polygon([(S*0.64, S*0.50), (S*0.22, S*0.24), (S*0.22, S*0.76)], fill=W)
        d.rectangle([S*0.68, S*0.24, S*0.80, S*0.76], fill=W)
    draw_icon('next', _next)

    # Subtitles (CC box)
    def _subs(d, S):
        sw = stroke_w(S)
        d.rounded_rectangle([S*0.14, S*0.24, S*0.86, S*0.76], radius=6, outline=W, width=sw)
        d.line([(S*0.26, S*0.54), (S*0.54, S*0.54)], fill=W, width=sw)
        d.line([(S*0.62, S*0.54), (S*0.74, S*0.54)], fill=W, width=sw)
        d.line([(S*0.26, S*0.65), (S*0.42, S*0.65)], fill=W, width=sw)
        d.line([(S*0.50, S*0.65), (S*0.74, S*0.65)], fill=W, width=sw)
    draw_icon('subtitles', _subs)

    # Audio / Volume
    def _volume(d, S):
        sw = stroke_w(S)
        d.polygon([(S*0.16, S*0.40), (S*0.34, S*0.40), (S*0.54, S*0.22), (S*0.54, S*0.78), (S*0.34, S*0.60), (S*0.16, S*0.60)], fill=W)
        d.arc([S*0.46, S*0.34, S*0.74, S*0.66], start=-50, end=50, fill=W, width=sw)
        d.arc([S*0.50, S*0.22, S*0.88, S*0.78], start=-55, end=55, fill=W, width=sw)
    draw_icon('volume', _volume)

    def _mute(d, S):
        sw = stroke_w(S)
        d.polygon([(S*0.14, S*0.40), (S*0.32, S*0.40), (S*0.52, S*0.22), (S*0.52, S*0.78), (S*0.32, S*0.60), (S*0.14, S*0.60)], fill=W)
        d.line([(S*0.62, S*0.36), (S*0.86, S*0.64)], fill=W, width=sw)
        d.line([(S*0.86, S*0.36), (S*0.62, S*0.64)], fill=W, width=sw)
    draw_icon('mute', _mute)

    # Settings (geometric terminal gear)
    def _settings(d, S):
        cx, cy = S/2, S/2
        r_out, r_in = S*0.34, S*0.16
        sw = stroke_w(S)
        for i in range(8):
            a = i * math.pi / 4
            x1, y1 = cx + math.cos(a) * (r_out - 4), cy + math.sin(a) * (r_out - 4)
            x2, y2 = cx + math.cos(a) * (r_out + 10), cy + math.sin(a) * (r_out + 10)
            d.line([(x1, y1), (x2, y2)], fill=W, width=sw + 4)
        d.ellipse([cx - r_out, cy - r_out, cx + r_out, cy + r_out], outline=W, width=sw + 2)
        d.ellipse([cx - r_in, cy - r_in, cx + r_in, cy + r_in], outline=W, width=sw)
    draw_icon('settings', _settings)

    # Info
    def _info(d, S):
        sw = stroke_w(S)
        d.rounded_rectangle([S*0.16, S*0.16, S*0.84, S*0.84], radius=6, outline=W, width=sw)
        d.rectangle([S*0.46, S*0.28, S*0.54, S*0.36], fill=W)
        d.rectangle([S*0.46, S*0.44, S*0.54, S*0.72], fill=W)
    draw_icon('info', _info)

    # Bookmarks
    def _bookmarks(d, S):
        sw = stroke_w(S)
        d.polygon([(S*0.28, S*0.18), (S*0.72, S*0.18), (S*0.72, S*0.82), (S*0.50, S*0.64), (S*0.28, S*0.82)], outline=W, width=sw)
    draw_icon('bookmarks', _bookmarks)

    # Power
    def _power(d, S):
        sw = stroke_w(S) + 2
        d.arc([S*0.20, S*0.24, S*0.80, S*0.84], start=-55, end=235, fill=W, width=sw)
        d.line([(S*0.50, S*0.16), (S*0.50, S*0.52)], fill=W, width=sw)
    draw_icon('power', _power)

    # Search
    def _search(d, S):
        sw = stroke_w(S) + 2
        d.ellipse([S*0.18, S*0.18, S*0.66, S*0.66], outline=W, width=sw)
        d.line([(S*0.60, S*0.60), (S*0.84, S*0.84)], fill=W, width=sw + 2)
    draw_icon('search', _search)

    # Repeat & Shuffle & Playlist
    def _repeat(d, S):
        sw = stroke_w(S)
        d.line([(S*0.22, S*0.34), (S*0.76, S*0.34)], fill=W, width=sw)
        d.line([(S*0.76, S*0.34), (S*0.76, S*0.52)], fill=W, width=sw)
        d.polygon([(S*0.66, S*0.22), (S*0.82, S*0.34), (S*0.66, S*0.46)], fill=W)
        d.line([(S*0.78, S*0.66), (S*0.24, S*0.66)], fill=W, width=sw)
        d.line([(S*0.24, S*0.66), (S*0.24, S*0.48)], fill=W, width=sw)
        d.polygon([(S*0.34, S*0.54), (S*0.18, S*0.66), (S*0.34, S*0.78)], fill=W)
    draw_icon('repeat', _repeat)

    def _shuffle(d, S):
        sw = stroke_w(S)
        d.line([(S*0.18, S*0.32), (S*0.42, S*0.32), (S*0.58, S*0.68), (S*0.80, S*0.68)], fill=W, width=sw)
        d.line([(S*0.18, S*0.68), (S*0.42, S*0.68), (S*0.58, S*0.32), (S*0.80, S*0.32)], fill=W, width=sw)
        d.polygon([(S*0.70, S*0.20), (S*0.86, S*0.32), (S*0.70, S*0.44)], fill=W)
        d.polygon([(S*0.70, S*0.56), (S*0.86, S*0.68), (S*0.70, S*0.80)], fill=W)
    draw_icon('shuffle', _shuffle)

    def _playlist(d, S):
        sw = stroke_w(S)
        for y in (0.30, 0.50, 0.70):
            d.line([(S*0.20, S*y), (S*0.80, S*y)], fill=W, width=sw)
    draw_icon('playlist', _playlist)

    # Category icons
    def _movies(d, S):
        sw = stroke_w(S)
        d.rounded_rectangle([S*0.16, S*0.22, S*0.84, S*0.78], radius=4, outline=W, width=sw)
        for x in (0.28, 0.72):
            d.line([(S*x, S*0.22), (S*x, S*0.78)], fill=W, width=sw)
        d.polygon([(S*0.42, S*0.38), (S*0.62, S*0.50), (S*0.42, S*0.62)], fill=W)
    draw_icon('movies', _movies)

    def _tv(d, S):
        sw = stroke_w(S)
        d.rounded_rectangle([S*0.14, S*0.24, S*0.86, S*0.74], radius=4, outline=W, width=sw)
        d.line([(S*0.34, S*0.84), (S*0.66, S*0.84)], fill=W, width=sw)
        d.line([(S*0.50, S*0.74), (S*0.50, S*0.84)], fill=W, width=sw)
    draw_icon('tv', _tv)

    def _music(d, S):
        sw = stroke_w(S)
        d.line([(S*0.38, S*0.70), (S*0.38, S*0.24), (S*0.74, S*0.18), (S*0.74, S*0.62)], fill=W, width=sw)
        d.ellipse([S*0.22, S*0.62, S*0.42, S*0.80], fill=W)
        d.ellipse([S*0.58, S*0.54, S*0.78, S*0.72], fill=W)
    draw_icon('music', _music)

    def _addons(d, S):
        sw = stroke_w(S)
        d.rounded_rectangle([S*0.18, S*0.18, S*0.46, S*0.46], radius=3, outline=W, width=sw)
        d.rounded_rectangle([S*0.54, S*0.18, S*0.82, S*0.46], radius=3, outline=W, width=sw)
        d.rounded_rectangle([S*0.18, S*0.54, S*0.46, S*0.82], radius=3, outline=W, width=sw)
        d.rounded_rectangle([S*0.54, S*0.54, S*0.82, S*0.82], radius=3, fill=W)
    draw_icon('addons', _addons)

    def _folder(d, S):
        sw = stroke_w(S)
        d.polygon([(S*0.14, S*0.24), (S*0.44, S*0.24), (S*0.52, S*0.34), (S*0.86, S*0.34), (S*0.86, S*0.78), (S*0.14, S*0.78)], outline=W, width=sw)
    draw_icon('folder', _folder)

    def _fav(d, S):
        sw = stroke_w(S)
        cx, cy = S/2, S/2
        pts = []
        for i in range(10):
            a = -math.pi/2 + i * math.pi / 5
            r = S*0.36 if i % 2 == 0 else S*0.16
            pts.append((cx + math.cos(a)*r, cy + math.sin(a)*r))
        d.polygon(pts, outline=W, width=sw)
    draw_icon('favourites', _fav)

    def _terminal(d, S):
        sw = stroke_w(S)
        d.rounded_rectangle([S*0.12, S*0.18, S*0.88, S*0.82], radius=4, outline=W, width=sw)
        d.line([(S*0.26, S*0.38), (S*0.42, S*0.50), (S*0.26, S*0.62)], fill=W, width=sw)
        d.line([(S*0.48, S*0.62), (S*0.72, S*0.62)], fill=W, width=sw)
    draw_icon('terminal', _terminal)

    def _pictures(d, S):
        sw = stroke_w(S)
        d.rounded_rectangle([S*0.14, S*0.22, S*0.86, S*0.78], radius=4, outline=W, width=sw)
        d.polygon([(S*0.20, S*0.74), (S*0.42, S*0.46), (S*0.58, S*0.62), (S*0.70, S*0.50), (S*0.82, S*0.74)], fill=WD)
        d.ellipse([S*0.62, S*0.30, S*0.74, S*0.42], fill=W)
    draw_icon('pictures', _pictures)

    def _watched(d, S):
        sw = stroke_w(S) + 2
        d.line([(S*0.22, S*0.52), (S*0.42, S*0.72), (S*0.78, S*0.30)], fill=W, width=sw)
    draw_icon('watched', _watched)

    def _unwatched(d, S):
        d.rectangle([S*0.34, S*0.34, S*0.66, S*0.66], fill=W)
    draw_icon('unwatched', _unwatched)

    def _noart(d, S):
        sw = stroke_w(S)
        d.rounded_rectangle([S*0.12, S*0.12, S*0.88, S*0.88], radius=4, outline=WD, width=sw)
        d.line([(S*0.28, S*0.38), (S*0.44, S*0.50), (S*0.28, S*0.62)], fill=W, width=sw)
        d.line([(S*0.50, S*0.62), (S*0.72, S*0.62)], fill=W, width=sw)
    draw_icon('default-art', _noart, size=128)


def build_addon_artwork():
    """Generate resources/icon.png (512x512) and resources/fanart.jpg (1920x1080)."""
    bold = os.path.join(FONTS, 'JetBrainsMono-Bold.ttf')
    reg = os.path.join(FONTS, 'JetBrainsMono-Regular.ttf')

    # --- icon.png (512x512) ---
    icon = Image.new('RGB', (512, 512), (3, 6, 4))
    d = ImageDraw.Draw(icon)
    # Subtle scanlines
    for y in range(0, 512, 6):
        d.line([(0, y), (512, y)], fill=(5, 16, 9), width=1)
    # Top neon gradient bar
    for x in range(512):
        t = x / 511.0
        g = int(255 * (1 - t) + 229 * t)
        b = int(102 * (1 - t) + 255 * t)
        d.line([(x, 0), (x, 7)], fill=(0, g, b))
    # Outer CRT frame
    d.rounded_rectangle([24, 28, 488, 488], radius=8, fill=(8, 17, 11), outline=(0, 255, 102), width=4)
    d.rounded_rectangle([38, 42, 474, 474], radius=4, outline=(30, 64, 43), width=2)
    # Header bar inside icon
    f_small = ImageFont.truetype(bold, 24)
    f_big = ImageFont.truetype(bold, 112)
    f_sub = ImageFont.truetype(bold, 30)
    f_tag = ImageFont.truetype(reg, 20)
    d.text((58, 60), 'ASCII://KODI', font=f_small, fill=(0, 255, 102))
    d.text((345, 60), '[v21]', font=f_small, fill=(0, 229, 255))
    d.line([(56, 102), (456, 102)], fill=(30, 64, 43), width=2)
    # Center AsciiFin glyph >_ ▶ ≡
    d.text((64, 172), '>_', font=f_big, fill=(0, 255, 102))
    d.polygon([(228, 188), (318, 240), (228, 292)], fill=(0, 229, 255))
    for i, y in enumerate((198, 236, 274)):
        d.rectangle([344, y, 444, y + 14], fill=(0, 255, 102))
    # Bottom label bar
    d.rounded_rectangle([58, 356, 454, 412], radius=4, fill=(0, 255, 102))
    d.text((88, 367), '▶ CRT CONSOLE', font=f_sub, fill=(3, 6, 4))
    d.text((102, 432), 'TERMINAL SKIN // P-HOEP', font=f_tag, fill=(110, 168, 130))
    icon.save(os.path.join(RESOURCES, 'icon.png'), 'PNG', optimize=True)

    # --- fanart.jpg (1920x1080) ---
    fan = Image.new('RGB', (1920, 1080), (3, 6, 4))
    d = ImageDraw.Draw(fan)
    # Subtle grid + scanlines
    for x in range(0, 1920, 80):
        d.line([(x, 0), (x, 1080)], fill=(7, 18, 11), width=1)
    for y in range(0, 1080, 80):
        d.line([(0, y), (1920, y)], fill=(7, 18, 11), width=1)
    for y in range(0, 1080, 4):
        d.line([(0, y), (1920, y)], fill=(5, 14, 8), width=1)
    # Top neon gradient bar
    for x in range(1920):
        t = x / 1919.0
        g = int(255 * (1 - t) + 229 * t)
        b = int(102 * (1 - t) + 255 * t)
        d.line([(x, 0), (x, 6)], fill=(0, g, b))
    # Header badge
    f_hdr = ImageFont.truetype(bold, 30)
    f_hero = ImageFont.truetype(bold, 88)
    f_sub2 = ImageFont.truetype(bold, 34)
    f_mono = ImageFont.truetype(reg, 26)
    d.rounded_rectangle([80, 64, 770, 128], radius=4, fill=(8, 17, 11), outline=(30, 64, 43), width=2)
    d.rectangle([80, 64, 88, 128], fill=(0, 255, 102))
    d.text((110, 78), 'ASCII://KODI', font=f_hdr, fill=(0, 255, 102))
    d.text((348, 78), '|', font=f_hdr, fill=(30, 64, 43))
    d.text((382, 78), '[ TERMINAL // CONSOLE ]', font=f_hdr, fill=(0, 229, 255))
    # Center showcase box
    d.rounded_rectangle([180, 280, 1740, 840], radius=6, fill=(8, 17, 11), outline=(0, 255, 102), width=3)
    d.text((240, 340), '> ASCIIFIN CONSOLE', font=f_hero, fill=(0, 255, 102))
    d.text((246, 460), 'CRT PHOSPHOR TERMINAL SKIN FOR KODI 21 OMEGA', font=f_sub2, fill=(0, 229, 255))
    d.line([(240, 535), (1680, 535)], fill=(30, 64, 43), width=2)
    d.text((246, 575), 'PALETTES  : [ CRT GREEN ]  [ MATRIX ]  [ AMBER ]  [ CYBER CYAN ]  [ MONO ]', font=f_mono, fill=(230, 247, 236))
    d.text((246, 630), 'TYPOGRAPHY: JETBRAINS MONO STATIC REGULAR / SEMIBOLD / BOLD', font=f_mono, fill=(110, 168, 130))
    d.text((246, 685), 'PROGRESS  : [██████████████████░░░░░░] 78%  •  10-FOOT D-PAD FOCUS', font=f_mono, fill=(255, 176, 0))
    d.rounded_rectangle([246, 750, 560, 804], radius=4, fill=(0, 255, 102))
    d.text((274, 761), '[ ▶ LAUNCH KODI ]', font=f_hdr, fill=(3, 6, 4))
    fan.save(os.path.join(RESOURCES, 'fanart.jpg'), 'JPEG', quality=92, optimize=True)


def main():
    ensure_dirs()
    build_fonts()
    build_core_textures()
    build_icons()
    build_addon_artwork()
    print('Generated skin.asciiconsole fonts, textures, icons, and artwork.')


if __name__ == '__main__':
    main()
