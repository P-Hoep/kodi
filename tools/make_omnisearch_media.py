"""Generate OmniSearch Kodi window textures, icon.png, and fanart.jpg using Pillow.

Run: python3 tools/make_omnisearch_media.py
"""

import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
ADDON = os.path.join(ROOT, 'script.omnisearch')
MEDIA = os.path.join(ADDON, 'resources', 'skins', 'Default', 'media')

FONT_PATHS = [
    '/Applications/Kodi.app/Contents/Resources/Kodi/media/Fonts/arial.ttf',
    '/usr/share/kodi/media/Fonts/arial.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
]

BG = (7, 9, 15)
CARD = (18, 23, 37)
AMBER = (245, 158, 11)
SKY = (56, 189, 248)
EMERALD = (16, 185, 129)
VIOLET = (167, 139, 250)
TEXT = (243, 246, 255)
MUTED = (154, 167, 196)
SS = 4


def load_font(size):
    for p in FONT_PATHS:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def rounded_rect(w, h, r, outline=False, width=2):
    big = Image.new('L', (w * SS, h * SS), 0)
    d = ImageDraw.Draw(big)
    if outline:
        d.rounded_rectangle((0, 0, w * SS - 1, h * SS - 1), r * SS, fill=255)
        inset = width * SS
        d.rounded_rectangle(
            (inset, inset, w * SS - 1 - inset, h * SS - 1 - inset),
            max(0, r - width) * SS,
            fill=0,
        )
    else:
        d.rounded_rectangle((0, 0, w * SS - 1, h * SS - 1), r * SS, fill=255)
    img = Image.new('RGBA', (w, h), (255, 255, 255, 0))
    img.putalpha(big.resize((w, h), Image.LANCZOS))
    return img


def radial_glow(size):
    alpha = Image.new('L', (size, size), 0)
    d = ImageDraw.Draw(alpha)
    steps = 64
    for i in range(steps):
        t = i / float(steps)
        rad = size / 2.0 * (1.0 - t)
        a = int(255 * (t ** 1.8))
        d.ellipse(
            (size / 2.0 - rad, size / 2.0 - rad, size / 2.0 + rad, size / 2.0 + rad),
            fill=a,
        )
    img = Image.new('RGBA', (size, size), (255, 255, 255, 0))
    img.putalpha(alpha.filter(ImageFilter.GaussianBlur(size / 18.0)))
    return img


def drop_shadow(w, h, r, blur, pad):
    alpha = Image.new('L', (w + 2 * pad, h + 2 * pad), 0)
    ImageDraw.Draw(alpha).rounded_rectangle((pad, pad, pad + w, pad + h), r, fill=160)
    img = Image.new('RGBA', alpha.size, (0, 0, 0, 0))
    img.putalpha(alpha.filter(ImageFilter.GaussianBlur(blur)))
    return img


def draw_orbital_mark(size):
    """Draw the OmniSearch tri-color orbital brand emblem (amber -> sky -> emerald)."""
    s = size * SS
    mask = Image.new('L', (s, s), 0)
    d = ImageDraw.Draw(mask)
    cx, cy = s / 2.0, s / 2.0

    # Outer circle
    r_outer = s * 0.34
    w_outer = max(4, int(s * 0.068))
    d.ellipse((cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer), outline=255, width=w_outer)

    # Center dot
    r_dot = s * 0.105
    d.ellipse((cx - r_dot, cy - r_dot, cx + r_dot, cy + r_dot), fill=255)

    # Tilted orbital ellipse
    orbit = Image.new('L', (s, s), 0)
    od = ImageDraw.Draw(orbit)
    rx, ry = s * 0.44, s * 0.17
    w_orb = max(3, int(s * 0.05))
    od.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=220, width=w_orb)
    orbit = orbit.rotate(28, resample=Image.BICUBIC, center=(cx, cy))

    combined = Image.new('L', (s, s), 0)
    combined.paste(mask, (0, 0))
    combined = Image.composite(
        Image.new('L', (s, s), 255),
        combined,
        orbit,
    )
    # Use max alpha between circle+dot and tilted orbit
    m_px = mask.load()
    o_px = orbit.load()
    c_px = combined.load()
    for y in range(s):
        for x in range(s):
            c_px[x, y] = max(m_px[x, y], o_px[x, y])

    # Create tri-color diagonal gradient
    grad = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    g_px = grad.load()
    for y in range(s):
        for x in range(s):
            a = c_px[x, y]
            if a == 0:
                continue
            t = (x + y) / (2.0 * s)
            if t < 0.5:
                u = t * 2.0
                r = int(AMBER[0] * (1 - u) + SKY[0] * u)
                g = int(AMBER[1] * (1 - u) + SKY[1] * u)
                b = int(AMBER[2] * (1 - u) + SKY[2] * u)
            else:
                u = (t - 0.5) * 2.0
                r = int(SKY[0] * (1 - u) + EMERALD[0] * u)
                g = int(SKY[1] * (1 - u) + EMERALD[1] * u)
                b = int(SKY[2] * (1 - u) + EMERALD[2] * u)
            g_px[x, y] = (r, g, b, a)

    return grad.resize((size, size), Image.LANCZOS)


def make_placeholder():
    w, h = 240, 320
    img = Image.new('RGBA', (w, h), CARD + (255,))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((4, 4, w - 5, h - 5), 14, outline=(255, 255, 255, 24), width=2)
    mark = draw_orbital_mark(96)
    mark_faded = mark.copy()
    a = mark_faded.split()[3].point(lambda v: int(v * 0.45))
    mark_faded.putalpha(a)
    img.alpha_composite(mark_faded, ((w - 96) // 2, (h - 96) // 2))
    return img


def paste_orb(canvas, color, cx, cy, diameter, strength):
    g = radial_glow(diameter)
    tint = Image.new('RGBA', (diameter, diameter), color + (255,))
    a = g.split()[3].point(lambda v: int(v * strength))
    tint.putalpha(a)
    canvas.alpha_composite(tint, (int(cx - diameter / 2), int(cy - diameter / 2)))


def make_icon():
    size = 512
    img = Image.new('RGBA', (size, size), BG + (255,))
    paste_orb(img, AMBER, 120, 120, 380, 0.25)
    paste_orb(img, SKY, 390, 160, 360, 0.24)
    paste_orb(img, EMERALD, 340, 400, 360, 0.22)
    paste_orb(img, VIOLET, 160, 390, 320, 0.18)

    d = ImageDraw.Draw(img)
    d.rounded_rectangle((28, 28, size - 29, size - 29), 84, fill=(15, 19, 31, 210), outline=(255, 255, 255, 36), width=3)

    mark = draw_orbital_mark(250)
    img.alpha_composite(mark, ((size - 250) // 2, 76))

    f_title = load_font(54)
    label = 'OmniSearch'
    bbox = d.textbbox((0, 0), label, font=f_title)
    tw = bbox[2] - bbox[0]
    d.text(((size - tw) // 2, 356), label, fill=TEXT, font=f_title, stroke_width=1, stroke_fill=TEXT)

    f_sub = load_font(22)
    sub = 'SEMANTIC HUB · HERMES AI'
    sb = d.textbbox((0, 0), sub, font=f_sub)
    sw = sb[2] - sb[0]
    d.text(((size - sw) // 2, 424), sub, fill=MUTED, font=f_sub)
    return img


def make_fanart():
    w, h = 1920, 1080
    img = Image.new('RGBA', (w, h), BG + (255,))
    paste_orb(img, AMBER, 340, 260, 920, 0.24)
    paste_orb(img, SKY, 1540, 300, 980, 0.24)
    paste_orb(img, EMERALD, 1240, 880, 920, 0.20)
    paste_orb(img, VIOLET, 520, 860, 840, 0.18)

    d = ImageDraw.Draw(img)
    # Subtle editorial grid lines
    for x in range(120, w, 240):
        d.line((x, 0, x, h), fill=(255, 255, 255, 8), width=1)
    for y in range(120, h, 240):
        d.line((0, y, w, y), fill=(255, 255, 255, 8), width=1)

    mark = draw_orbital_mark(340)
    img.alpha_composite(mark, (190, 370))

    f_title = load_font(120)
    d.text((590, 385), 'OmniSearch', fill=TEXT, font=f_title, stroke_width=2, stroke_fill=TEXT)

    f_sub = load_font(40)
    d.text((596, 540), 'Unified Semantic Search & Hermes AI Media Hub', fill=MUTED, font=f_sub)

    pills = [
        ('Audiobookshelf', AMBER),
        ('Jellyfin', SKY),
        ('Navidrome', EMERALD),
        ('Hermes AI', VIOLET),
    ]
    f_pill = load_font(28)
    px = 596
    py = 626
    for text, col in pills:
        bb = d.textbbox((0, 0), text, font=f_pill)
        pw = (bb[2] - bb[0]) + 56
        ph = 54
        d.rounded_rectangle((px, py, px + pw, py + ph), 27, fill=col + (38,), outline=col + (160,), width=2)
        d.text((px + 28, py + 11), text, fill=col + (255,), font=f_pill)
        px += pw + 20

    return img.convert('RGB')


def main():
    os.makedirs(MEDIA, exist_ok=True)
    Image.new('RGBA', (8, 8), (255, 255, 255, 255)).save(os.path.join(MEDIA, 'white.png'))
    radial_glow(512).save(os.path.join(MEDIA, 'glow.png'))
    drop_shadow(240, 240, 24, 28, 48).save(os.path.join(MEDIA, 'shadow.png'))
    rounded_rect(64, 64, 12).save(os.path.join(MEDIA, 'round12.png'))
    rounded_rect(64, 64, 16).save(os.path.join(MEDIA, 'round16.png'))
    rounded_rect(96, 96, 24).save(os.path.join(MEDIA, 'round24.png'))
    rounded_rect(64, 64, 16, outline=True, width=2).save(os.path.join(MEDIA, 'outline16.png'))
    rounded_rect(96, 96, 24, outline=True, width=2).save(os.path.join(MEDIA, 'outline24.png'))
    rounded_rect(96, 96, 24, outline=True, width=4).save(os.path.join(MEDIA, 'outline24_thick.png'))
    draw_orbital_mark(128).save(os.path.join(MEDIA, 'logo.png'))
    make_placeholder().save(os.path.join(MEDIA, 'cover_placeholder.png'))

    make_icon().save(os.path.join(ADDON, 'icon.png'))
    make_fanart().save(os.path.join(ADDON, 'fanart.jpg'), quality=92)
    print('Generated OmniSearch media in %s' % MEDIA)


if __name__ == '__main__':
    main()
