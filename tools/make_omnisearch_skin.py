"""Generate script.omnisearch/resources/skins/Default/1080i/omnisearch.xml.

Run: python3 tools/make_omnisearch_skin.py
"""

import os
from xml.sax.saxutils import escape as xml_escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
OUT_DIR = os.path.join(ROOT, 'script.omnisearch', 'resources', 'skins', 'Default', '1080i')
OUT_PATH = os.path.join(OUT_DIR, 'omnisearch.xml')

# OmniSearch dark-editorial palette (AARRGGBB)
BG = 'FF07090F'
BAR_BG = 'F00D1220'
CARD_BG = 'EE101524'
ROW_BG = 'FF161C2E'
ROW_FOCUS = 'FF222D48'
BTN_BG = 'FF182034'
BTN_FOCUS = 'FF38BDF8'
BTN_FOCUS_TXT = 'FF07090F'
HERMES_BG = 'FF241C3D'
HERMES_FOCUS = 'FFA78BFA'
BORDER = '22FFFFFF'
BORDER_STRONG = '44FFFFFF'
TEXT = 'FFF3F6FF'
DIM = 'FF9AA7C4'
MUTED = 'FF6C7896'
AMBER = 'FFF59E0B'
SKY = 'FF38BDF8'
EMERALD = 'FF10B981'
VIOLET = 'FFA78BFA'
DANGER = 'FFF87171'


def p(name):
    return 'Window.Property(os.%s)' % name


def info(name):
    return '$INFO[%s]' % p(name)


def eq(name, val):
    return 'String.IsEqual(%s,%s)' % (p(name), val)


def has(name):
    return '!String.IsEmpty(%s)' % p(name)


def empty(name):
    return 'String.IsEmpty(%s)' % p(name)


def rect(x, y, w, h):
    return '<left>%d</left><top>%d</top><width>%d</width><height>%d</height>' % (x, y, w, h)


def img(x, y, w, h, tex, color=None, border=None, aspect='stretch', visible=None, fallback=None):
    attrs = []
    if border:
        attrs.append('border="%d"' % border)
    if fallback:
        attrs.append('fallback="%s"' % fallback)
    attr_s = (' ' + ' '.join(attrs)) if attrs else ''
    parts = [
        '<control type="image">',
        rect(x, y, w, h),
        '<texture%s>%s</texture>' % (attr_s, tex),
        '<aspectratio>%s</aspectratio>' % aspect,
    ]
    if color:
        parts.append('<colordiffuse>%s</colordiffuse>' % color)
    if visible:
        parts.append('<visible>%s</visible>' % visible)
    parts.append('</control>')
    return ''.join(parts)


def lbl(x, y, w, h, text, font='font13', color=TEXT, align='left', aligny='center',
        wrap=False, scroll=False, visible=None):
    parts = [
        '<control type="label">',
        rect(x, y, w, h),
        '<font>%s</font>' % font,
        '<align>%s</align><aligny>%s</aligny>' % (align, aligny),
        '<textcolor>%s</textcolor><selectedcolor>%s</selectedcolor>' % (color, color),
        '<label>%s</label>' % xml_escape(text),
    ]
    if wrap:
        parts.append('<wrapmultiline>true</wrapmultiline>')
    if scroll:
        parts.append('<scroll>true</scroll>')
    if visible:
        parts.append('<visible>%s</visible>' % visible)
    parts.append('</control>')
    return ''.join(parts)


def textbox(x, y, w, h, text, font='font13', color=DIM, visible=None):
    parts = [
        '<control type="textbox">',
        rect(x, y, w, h),
        '<font>%s</font>' % font,
        '<textcolor>%s</textcolor>' % color,
        '<label>%s</label>' % xml_escape(text),
    ]
    if visible:
        parts.append('<visible>%s</visible>' % visible)
    parts.append('</control>')
    return ''.join(parts)


def btn(cid, x, y, w, h, label, font='font13', bg=BTN_BG, focus_bg=BTN_FOCUS,
        color=TEXT, focus_color=BTN_FOCUS_TXT, onleft=None, onright=None,
        onup=None, ondown=None, visible=None, align='center', pad=16):
    parts = [
        '<control type="button" id="%d">' % cid,
        rect(x, y, w, h),
        '<texturefocus border="16" colordiffuse="%s">round16.png</texturefocus>' % focus_bg,
        '<texturenofocus border="16" colordiffuse="%s">round16.png</texturenofocus>' % bg,
        '<textcolor>%s</textcolor>' % color,
        '<focusedcolor>%s</focusedcolor>' % focus_color,
        '<disabledcolor>%s</disabledcolor>' % MUTED,
        '<font>%s</font>' % font,
        '<align>%s</align><aligny>center</aligny>' % align,
        '<textoffsetx>%d</textoffsetx>' % pad,
        '<label>%s</label>' % xml_escape(label),
    ]
    for tag, nav in (('onleft', onleft), ('onright', onright), ('onup', onup), ('ondown', ondown)):
        if nav is None:
            continue
        if isinstance(nav, list):
            for cond, target in nav:
                if cond:
                    parts.append('<%s condition="%s">%s</%s>' % (tag, cond, target, tag))
                else:
                    parts.append('<%s>%s</%s>' % (tag, target, tag))
        else:
            parts.append('<%s>%s</%s>' % (tag, nav, tag))
    if visible:
        parts.append('<visible>%s</visible>' % visible)
    parts.append('</control>')
    return ''.join(parts)


def scrollbar(cid, x, y, w, h):
    return (
        '<control type="scrollbar" id="%d">'
        '%s'
        '<texturesliderbackground colordiffuse="18FFFFFF">white.png</texturesliderbackground>'
        '<texturesliderbar colordiffuse="55FFFFFF">white.png</texturesliderbar>'
        '<texturesliderbarfocus colordiffuse="%s">white.png</texturesliderbarfocus>'
        '<textureslidernib>-</textureslidernib>'
        '<textureslidernibfocus>-</textureslidernibfocus>'
        '<orientation>vertical</orientation>'
        '<showonepage>false</showonepage>'
        '</control>'
    ) % (cid, rect(x, y, w, h), SKY)


def build_topbar():
    nav_down = [
        (eq('view', 'browse'), '201'),
        (eq('view', 'detail'), '401'),
        (eq('view', 'hermes'), '501'),
    ]
    vis = '%s | %s | %s' % (eq('view', 'browse'), eq('view', 'detail'), eq('view', 'hermes'))
    controls = [
        img(0, 0, 1920, 94, 'white.png', color=BAR_BG),
        img(0, 93, 1920, 1, 'white.png', color=BORDER),
        img(44, 20, 54, 54, 'logo.png', aspect='keep'),
        lbl(110, 12, 320, 38, 'OmniSearch', font='font30_title', color=TEXT),
        lbl(110, 50, 690, 30, info('status_line'), font='font12', color=DIM),
        btn(101, 810, 20, 256, 54, info('btn_search'), font='font13', bg='FF1B2740',
            focus_bg=SKY, color=TEXT, focus_color=BTN_FOCUS_TXT,
            onleft=106, onright=102, ondown=nav_down, align='left', pad=16),
        btn(102, 1076, 20, 146, 54, 'Discover', font='font13', bg=BTN_BG,
            focus_bg=SKY, onleft=101, onright=103, ondown=nav_down, pad=10),
        btn(103, 1232, 20, 190, 54, info('btn_hermes'), font='font13', bg=HERMES_BG,
            focus_bg=HERMES_FOCUS, color=VIOLET, focus_color=BTN_FOCUS_TXT,
            onleft=102, onright=104, ondown=nav_down, pad=10),
        btn(104, 1432, 20, 172, 54, info('btn_saved'), font='font13', bg=BTN_BG,
            focus_bg=AMBER, onleft=103, onright=105, ondown=nav_down, pad=10),
        btn(105, 1614, 20, 150, 54, 'Settings', font='font13', bg=BTN_BG,
            focus_bg=SKY, onleft=104, onright=106, ondown=nav_down, pad=10),
        btn(106, 1774, 20, 102, 54, 'Exit', font='font13', bg='FF241720',
            focus_bg=DANGER, color='FFFCA5A5', focus_color=BTN_FOCUS_TXT,
            onleft=105, onright=101, ondown=nav_down, pad=10),
    ]
    return '<control type="group"><visible>%s</visible>\n%s\n</control>' % (vis, '\n'.join(controls))


def build_browse_view():
    toolbar = [
        btn(201, 44, 110, 148, 48, info('tab_all'), font='font12', bg=BTN_BG, focus_bg=SKY,
            onleft=208, onright=202, onup=101, ondown=300),
        btn(202, 202, 110, 214, 48, info('tab_abs'), font='font12', bg=BTN_BG, focus_bg=AMBER,
            color=AMBER, focus_color=BTN_FOCUS_TXT, onleft=201, onright=203, onup=101, ondown=300),
        btn(203, 426, 110, 214, 48, info('tab_movies'), font='font12', bg=BTN_BG, focus_bg=SKY,
            color=SKY, focus_color=BTN_FOCUS_TXT, onleft=202, onright=204, onup=101, ondown=300),
        btn(204, 650, 110, 178, 48, info('tab_music'), font='font12', bg=BTN_BG, focus_bg=EMERALD,
            color=EMERALD, focus_color=BTN_FOCUS_TXT, onleft=203, onright=205, onup=101, ondown=300),
        btn(205, 844, 110, 240, 48, info('btn_sort_vibe'), font='font12', bg=BTN_BG, focus_bg=SKY,
            onleft=204, onright=206, onup=102, ondown=300, pad=10),
        btn(206, 1094, 110, 232, 48, 'Prompts & Recent', font='font12', bg=BTN_BG, focus_bg=SKY,
            onleft=205, onright=207, onup=102, ondown=300, pad=10),
        btn(207, 1336, 110, 304, 48, info('btn_hermes_view'), font='font12', bg=HERMES_BG,
            focus_bg=HERMES_FOCUS, color=VIOLET, focus_color=BTN_FOCUS_TXT,
            onleft=206, onright=208, onup=103, ondown=310, pad=10),
        btn(208, 1650, 110, 226, 48, info('btn_shuffle_reset'), font='font12', bg=BTN_BG,
            focus_bg=SKY, onleft=207, onright=201, onup=104, ondown=310, pad=10),
    ]

    context_bar = [
        lbl(48, 166, 1380, 38, info('context_line'), font='font13', color=TEXT, scroll=True),
        lbl(1440, 166, 436, 38, info('timing_line'), font='font12', color=MUTED, align='right'),
    ]

    def row_layout(focused):
        bg_col = ROW_FOCUS if focused else ROW_BG
        border_el = img(0, 0, 1142, 104, 'outline16.png', color=SKY, border=16) if focused else ''
        return (
            img(0, 0, 1142, 104, 'round16.png', color=bg_col, border=16) +
            border_el +
            img(10, 14, 5, 76, 'white.png', color='$INFO[ListItem.Property(color)]') +
            img(24, 8, 68, 88, '$INFO[ListItem.Art(thumb)]', aspect='keep', fallback='cover_placeholder.png') +
            lbl(106, 10, 728, 32, '$INFO[ListItem.Label]', font='font25_title', color=TEXT, scroll=focused) +
            lbl(106, 44, 728, 26, '$INFO[ListItem.Label2]', font='font13', color=DIM) +
            lbl(106, 72, 728, 24, '$INFO[ListItem.Property(snippet)]', font='font12', color=MUTED) +
            img(846, 14, 184, 30, 'round12.png', color='$INFO[ListItem.Property(soft)]', border=12) +
            lbl(846, 14, 184, 30, '$INFO[ListItem.Property(badge)]', font='font12',
                color=TEXT, align='center') +
            img(1040, 14, 88, 30, 'round12.png', color='33FFFFFF', border=12,
                visible='!String.IsEmpty(ListItem.Property(match))') +
            lbl(1040, 14, 88, 30, '$INFO[ListItem.Property(match)]', font='font12',
                color=TEXT, align='center', visible='!String.IsEmpty(ListItem.Property(match))') +
            lbl(846, 56, 184, 28, '$INFO[ListItem.Property(meta_right)]', font='font12',
                color=MUTED, align='center') +
            lbl(1040, 56, 88, 28, '$INFO[ListItem.Property(saved_mark)]', font='font12',
                color=AMBER, align='center')
        )

    results_panel = [
        img(44, 212, 1180, 816, 'round24.png', color=CARD_BG, border=24),
        img(44, 212, 1180, 816, 'outline24.png', color=BORDER, border=24),
        lbl(84, 540, 1100, 120, info('browse_empty'), font='font25_title', color=DIM,
            align='center', wrap=True, visible=has('browse_empty')),
        (
            '<control type="list" id="300">'
            '%s'
            '<onup>201</onup><ondown>300</ondown><onleft>201</onleft><onright>310</onright>'
            '<pagecontrol>301</pagecontrol>'
            '<scrolltime>160</scrolltime>'
            '<itemlayout width="1142" height="112">%s</itemlayout>'
            '<focusedlayout width="1142" height="112">%s</focusedlayout>'
            '</control>'
        ) % (rect(56, 226, 1142, 790), row_layout(False), row_layout(True)),
        scrollbar(301, 1206, 228, 8, 784),
    ]

    inspector = [
        img(1244, 212, 632, 816, 'round24.png', color=CARD_BG, border=24),
        img(1244, 212, 632, 816, 'outline24.png', color=BORDER, border=24),
        lbl(1272, 540, 576, 100, 'Select an item on the left to preview details and actions.',
            font='font13', color=MUTED, align='center', wrap=True, visible=empty('insp_title')),
        '<control type="group"><visible>%s</visible>' % has('insp_title'),
        img(1268, 236, 186, 260, info('insp_cover'), aspect='keep', fallback='cover_placeholder.png'),
        lbl(1472, 238, 380, 28, info('insp_badge'), font='font12', color=SKY),
        lbl(1472, 268, 380, 86, info('insp_title'), font='font25_title', color=TEXT, wrap=True),
        lbl(1472, 358, 380, 56, info('insp_sub'), font='font13', color=DIM, wrap=True),
        lbl(1472, 418, 380, 78, info('insp_meta'), font='font12', color=MUTED, wrap=True),
        textbox(1268, 512, 584, 146, info('insp_desc'), font='font13', color=DIM),
        btn(310, 1268, 672, 584, 50, 'Open Full Details', font='font13', bg='FF1B2B44',
            focus_bg=SKY, onleft=300, onright=300, onup=207, ondown=311),
        btn(311, 1268, 732, 584, 50, 'More Like This (All Libraries)', font='font13', bg=BTN_BG,
            focus_bg=SKY, onleft=300, onright=300, onup=310, ondown=312),
        btn(312, 1268, 792, 584, 50, 'Ask Hermes (This Item)', font='font13', bg=HERMES_BG,
            focus_bg=HERMES_FOCUS, color=VIOLET, focus_color=BTN_FOCUS_TXT,
            onleft=300, onright=300, onup=311, ondown=313),
        btn(313, 1268, 852, 584, 50, info('insp_save_btn'), font='font13', bg=BTN_BG,
            focus_bg=AMBER, onleft=300, onright=300, onup=312, ondown=314),
        btn(314, 1268, 912, 584, 50, info('insp_play_btn'), font='font13', bg='FF122C24',
            focus_bg=EMERALD, color=EMERALD, focus_color=BTN_FOCUS_TXT,
            onleft=300, onright=300, onup=313, ondown=310, visible=has('insp_play_btn')),
        lbl(1268, 976, 584, 34, 'Select: Details · Right: Actions · Back: Home',
            font='font12', color=MUTED, align='center'),
        '</control>',
    ]

    footer = [
        lbl(48, 1036, 1824, 32, info('footer_hint'), font='font12', color=MUTED, align='center'),
    ]

    return (
        '<control type="group"><visible>%s</visible>\n'
        '<animation type="Visible"><effect type="fade" start="0" end="100" time="180"/></animation>\n'
        '%s\n</control>'
    ) % (eq('view', 'browse'), '\n'.join(toolbar + context_bar + results_panel + inspector + footer))


def build_detail_view():
    def rel_card(focused):
        bg_col = ROW_FOCUS if focused else ROW_BG
        border_el = img(0, 0, 282, 342, 'outline16.png', color=SKY, border=16) if focused else ''
        return (
            img(0, 0, 282, 342, 'round16.png', color=bg_col, border=16) +
            border_el +
            img(14, 14, 254, 214, '$INFO[ListItem.Art(thumb)]', aspect='keep', fallback='cover_placeholder.png') +
            img(14, 236, 150, 26, 'round12.png', color='$INFO[ListItem.Property(soft)]', border=12) +
            lbl(14, 236, 150, 26, '$INFO[ListItem.Property(badge)]', font='font12',
                color=TEXT, align='center') +
            lbl(170, 236, 98, 26, '$INFO[ListItem.Property(match)]', font='font12',
                color=TEXT, align='right') +
            lbl(14, 268, 254, 34, '$INFO[ListItem.Label]', font='font14', color=TEXT, scroll=focused) +
            lbl(14, 304, 254, 26, '$INFO[ListItem.Label2]', font='font12', color=DIM)
        )

    controls = [
        img(44, 112, 1832, 470, 'round24.png', color=CARD_BG, border=24),
        img(44, 112, 1832, 470, 'outline24.png', color=BORDER, border=24),
        img(72, 138, 276, 418, info('det_cover'), aspect='keep', fallback='cover_placeholder.png'),
        lbl(376, 136, 1460, 32, info('det_badge'), font='font13', color=SKY),
        lbl(376, 170, 1460, 56, info('det_title'), font='font36_title', color=TEXT, scroll=True),
        lbl(376, 228, 1460, 36, info('det_sub'), font='font20_title', color=DIM, scroll=True),
        lbl(376, 268, 1460, 30, info('det_meta'), font='font13', color=MUTED, scroll=True),
        btn(401, 376, 310, 316, 52, 'Ask Hermes for Recs', font='font13', bg=HERMES_BG,
            focus_bg=HERMES_FOCUS, color=VIOLET, focus_color=BTN_FOCUS_TXT,
            onleft=405, onright=402, onup=101, ondown=410, pad=10),
        btn(402, 702, 310, 310, 52, 'More Like This (All)', font='font13', bg=BTN_BG,
            focus_bg=SKY, onleft=401, onright=403, onup=102, ondown=410, pad=10),
        btn(403, 1022, 310, 234, 52, info('det_save_btn'), font='font13', bg=BTN_BG,
            focus_bg=AMBER, onleft=402, onright=404, onup=104, ondown=410, pad=10),
        btn(404, 1266, 310, 350, 52, info('det_play_btn'), font='font13', bg='FF122C24',
            focus_bg=EMERALD, color=EMERALD, focus_color=BTN_FOCUS_TXT,
            onleft=403, onright=405, onup=105, ondown=410, pad=10),
        btn(405, 1626, 310, 150, 52, 'Back', font='font13', bg=BTN_BG,
            focus_bg=SKY, onleft=404, onright=401, onup=106, ondown=410, pad=10),
        textbox(376, 380, 1460, 182, info('det_desc'), font='font13', color=TEXT),

        img(44, 600, 1832, 434, 'round24.png', color=CARD_BG, border=24),
        img(44, 600, 1832, 434, 'outline24.png', color=BORDER, border=24),
        lbl(68, 616, 1100, 36, 'Related Across Your Libraries', font='font25_title', color=TEXT),
        lbl(1180, 618, 672, 32, info('det_rel_status'), font='font12', color=MUTED, align='right'),
        (
            '<control type="list" id="410">'
            '%s'
            '<orientation>horizontal</orientation>'
            '<onup>401</onup><ondown>410</ondown><onleft>410</onleft><onright>410</onright>'
            '<scrolltime>160</scrolltime>'
            '<itemlayout width="296" height="346">%s</itemlayout>'
            '<focusedlayout width="296" height="346">%s</focusedlayout>'
            '</control>'
        ) % (rect(68, 666, 1784, 350), rel_card(False), rel_card(True)),
        lbl(48, 1040, 1824, 30, 'Select a related item to inspect it · Press Back to return to results',
            font='font12', color=MUTED, align='center'),
    ]
    return (
        '<control type="group"><visible>%s</visible>\n'
        '<animation type="Visible"><effect type="fade" start="0" end="100" time="180"/></animation>\n'
        '%s\n</control>'
    ) % (eq('view', 'detail'), '\n'.join(controls))


def build_hermes_view():
    nav_down = [
        (eq('hermes_tab', 'recs'), '510'),
        (eq('hermes_tab', 'downloads'), '530'),
    ]
    toolbar = [
        btn(501, 44, 110, 240, 48, info('htab_recs'), font='font12', bg=HERMES_BG, focus_bg=HERMES_FOCUS,
            color=VIOLET, focus_color=BTN_FOCUS_TXT, onleft=507, onright=502, onup=103, ondown=nav_down, pad=8),
        btn(502, 294, 110, 240, 48, info('htab_dl'), font='font12', bg=BTN_BG, focus_bg=EMERALD,
            color=EMERALD, focus_color=BTN_FOCUS_TXT, onleft=501, onright=503, onup=103, ondown=nav_down, pad=8),
        btn(503, 544, 110, 260, 48, 'Ask Follow-up', font='font12', bg=HERMES_BG,
            focus_bg=HERMES_FOCUS, color=TEXT, focus_color=BTN_FOCUS_TXT,
            onleft=502, onright=504, onup=103, ondown=nav_down, pad=8),
        btn(504, 814, 110, 270, 48, 'New Recs Scope...', font='font12', bg=BTN_BG, focus_bg=SKY,
            onleft=503, onright=505, onup=103, ondown=nav_down, pad=8),
        btn(505, 1094, 110, 270, 48, 'Manual Download...', font='font12', bg='FF122C24',
            focus_bg=EMERALD, color=EMERALD, focus_color=BTN_FOCUS_TXT,
            onleft=504, onright=506, onup=104, ondown=nav_down, pad=8),
        btn(506, 1374, 110, 246, 48, info('hbtn_clear_refresh'), font='font12', bg=BTN_BG, focus_bg=SKY,
            onleft=505, onright=507, onup=105, ondown=nav_down, pad=8),
        btn(507, 1630, 110, 246, 48, 'Back to Browse', font='font12', bg=BTN_BG, focus_bg=SKY,
            onleft=506, onright=501, onup=106, ondown=nav_down, pad=8),
    ]

    scope_bar = [
        lbl(48, 168, 1640, 40, info('hermes_scope'), font='font13', color=VIOLET, scroll=True),
        btn(508, 1704, 168, 172, 40, 'Cancel', font='font12', bg='FF351924',
            focus_bg=DANGER, color='FFFCA5A5', focus_color=BTN_FOCUS_TXT,
            onleft=507, onright=501, onup=507, ondown=nav_down, visible=eq('hermes_busy', '1')),
    ]

    # --- Sub-view A: Recommendations ---
    def rec_row(focused):
        bg_col = ROW_FOCUS if focused else ROW_BG
        border_el = img(0, 0, 1142, 134, 'outline16.png', color=VIOLET, border=16) if focused else ''
        return (
            img(0, 0, 1142, 134, 'round16.png', color=bg_col, border=16) +
            border_el +
            img(10, 14, 5, 106, 'white.png', color='$INFO[ListItem.Property(color)]') +
            img(26, 14, 138, 28, 'round12.png', color='$INFO[ListItem.Property(soft)]', border=12) +
            lbl(26, 14, 138, 28, '$INFO[ListItem.Property(badge)]', font='font12',
                color=TEXT, align='center') +
            lbl(178, 14, 650, 28, '$INFO[ListItem.Label2]', font='font12', color=DIM) +
            img(846, 14, 280, 32, 'round12.png', color='$INFO[ListItem.Property(dl_bg)]', border=12) +
            lbl(846, 14, 280, 32, '$INFO[ListItem.Property(dl_badge)]', font='font12',
                color=TEXT, align='center') +
            lbl(26, 48, 1096, 34, '$INFO[ListItem.Label]', font='font25_title', color=TEXT, scroll=focused) +
            lbl(26, 84, 1096, 42, '$INFO[ListItem.Property(reason)]', font='font12', color=DIM, wrap=True)
        )

    recs_group = [
        '<control type="group"><visible>%s</visible>' % eq('hermes_tab', 'recs'),
        img(44, 218, 1832, 74, 'round16.png', color=CARD_BG, border=16),
        img(44, 218, 1832, 74, 'outline16.png', color=BORDER, border=16),
        img(56, 232, 5, 46, 'white.png', color=VIOLET),
        lbl(74, 224, 1784, 32, info('hermes_intro'), font='font13', color=TEXT, scroll=True),
        lbl(74, 256, 1784, 28, info('hermes_check'), font='font12', color=EMERALD, scroll=True),

        img(44, 304, 1180, 724, 'round24.png', color=CARD_BG, border=24),
        img(44, 304, 1180, 724, 'outline24.png', color=BORDER, border=24),
        lbl(84, 580, 1100, 140, info('hermes_empty'), font='font20_title', color=DIM,
            align='center', wrap=True, visible=has('hermes_empty')),
        (
            '<control type="list" id="510">'
            '%s'
            '<onup>501</onup><ondown>510</ondown><onleft>501</onleft><onright>520</onright>'
            '<pagecontrol>511</pagecontrol>'
            '<scrolltime>160</scrolltime>'
            '<itemlayout width="1142" height="142">%s</itemlayout>'
            '<focusedlayout width="1142" height="142">%s</focusedlayout>'
            '</control>'
        ) % (rect(56, 316, 1142, 700), rec_row(False), rec_row(True)),
        scrollbar(511, 1206, 320, 8, 692),

        img(1244, 304, 632, 724, 'round24.png', color=CARD_BG, border=24),
        img(1244, 304, 632, 724, 'outline24.png', color=BORDER, border=24),
        lbl(1270, 326, 580, 28, info('hrec_badge'), font='font12', color=VIOLET),
        lbl(1270, 356, 580, 72, info('hrec_title'), font='font25_title', color=TEXT, wrap=True),
        lbl(1270, 430, 580, 30, info('hrec_meta'), font='font13', color=DIM, scroll=True),
        textbox(1270, 468, 580, 224, info('hrec_reason'), font='font13', color=TEXT),
        btn(520, 1268, 708, 584, 50, info('hrec_dl_btn'), font='font13', bg='FF122C24',
            focus_bg=EMERALD, color=EMERALD, focus_color=BTN_FOCUS_TXT,
            onleft=510, onright=510, onup=503, ondown=521),
        btn(521, 1268, 768, 584, 50, 'Search in OmniSearch', font='font13', bg=BTN_BG,
            focus_bg=SKY, onleft=510, onright=510, onup=520, ondown=522),
        btn(522, 1268, 828, 584, 50, 'Ask Follow-up About This', font='font13', bg=HERMES_BG,
            focus_bg=HERMES_FOCUS, color=VIOLET, focus_color=BTN_FOCUS_TXT,
            onleft=510, onright=510, onup=521, ondown=523),
        btn(523, 1268, 888, 584, 50, '+ Cross-Media Picks', font='font13', bg=BTN_BG,
            focus_bg=HERMES_FOCUS, onleft=510, onright=510, onup=522, ondown=524),
        btn(524, 1268, 948, 584, 50, 'View Full Hermes Response', font='font13', bg=BTN_BG,
            focus_bg=SKY, onleft=510, onright=510, onup=523, ondown=520),
        '</control>',
    ]

    # --- Sub-view B: Downloads ---
    def dl_row(focused):
        bg_col = ROW_FOCUS if focused else ROW_BG
        border_el = img(0, 0, 1142, 116, 'outline16.png', color=EMERALD, border=16) if focused else ''
        return (
            img(0, 0, 1142, 116, 'round16.png', color=bg_col, border=16) +
            border_el +
            img(10, 14, 5, 88, 'white.png', color='$INFO[ListItem.Property(color)]') +
            img(26, 12, 138, 28, 'round12.png', color='$INFO[ListItem.Property(soft)]', border=12) +
            lbl(26, 12, 138, 28, '$INFO[ListItem.Property(badge)]', font='font12',
                color=TEXT, align='center') +
            img(176, 12, 230, 28, 'round12.png', color='$INFO[ListItem.Property(status_bg)]', border=12) +
            lbl(176, 12, 230, 28, '$INFO[ListItem.Property(status_label)]', font='font12',
                color=TEXT, align='center') +
            lbl(920, 12, 204, 28, '$INFO[ListItem.Property(age)]', font='font12', color=MUTED, align='right') +
            lbl(26, 46, 1096, 34, '$INFO[ListItem.Label]', font='font25_title', color=TEXT, scroll=focused) +
            lbl(26, 82, 1096, 26, '$INFO[ListItem.Label2]', font='font12', color=DIM)
        )

    downloads_group = [
        '<control type="group"><visible>%s</visible>' % eq('hermes_tab', 'downloads'),
        img(44, 222, 1180, 806, 'round24.png', color=CARD_BG, border=24),
        img(44, 222, 1180, 806, 'outline24.png', color=BORDER, border=24),
        lbl(84, 540, 1100, 140, info('hdl_empty'), font='font20_title', color=DIM,
            align='center', wrap=True, visible=has('hdl_empty')),
        (
            '<control type="list" id="530">'
            '%s'
            '<onup>502</onup><ondown>530</ondown><onleft>502</onleft><onright>540</onright>'
            '<pagecontrol>531</pagecontrol>'
            '<scrolltime>160</scrolltime>'
            '<itemlayout width="1142" height="124">%s</itemlayout>'
            '<focusedlayout width="1142" height="124">%s</focusedlayout>'
            '</control>'
        ) % (rect(56, 234, 1142, 782), dl_row(False), dl_row(True)),
        scrollbar(531, 1206, 238, 8, 774),

        img(1244, 222, 632, 806, 'round24.png', color=CARD_BG, border=24),
        img(1244, 222, 632, 806, 'outline24.png', color=BORDER, border=24),
        lbl(1270, 244, 580, 28, info('hdl_badge'), font='font12', color=EMERALD),
        lbl(1270, 274, 580, 70, info('hdl_title'), font='font25_title', color=TEXT, wrap=True),
        lbl(1270, 346, 580, 30, info('hdl_meta'), font='font13', color=DIM, scroll=True),
        textbox(1270, 384, 580, 308, info('hdl_log'), font='font12', color=TEXT),
        btn(540, 1268, 708, 584, 50, 'Refresh Downloads', font='font13', bg=BTN_BG,
            focus_bg=SKY, onleft=530, onright=530, onup=502, ondown=541),
        btn(541, 1268, 768, 584, 50, info('hdl_action_btn'), font='font13', bg='FF351924',
            focus_bg=DANGER, color='FFFCA5A5', focus_color=BTN_FOCUS_TXT,
            onleft=530, onright=530, onup=540, ondown=542, visible=has('hdl_action_btn')),
        btn(542, 1268, 828, 584, 50, 'View Full Hermes Log', font='font13', bg=BTN_BG,
            focus_bg=SKY, onleft=530, onright=530, onup=541, ondown=543),
        btn(543, 1268, 888, 584, 50, 'Dismiss Job', font='font13', bg=BTN_BG,
            focus_bg=AMBER, onleft=530, onright=530, onup=542, ondown=544),
        btn(544, 1268, 948, 584, 50, 'Clear All Finished', font='font13', bg=BTN_BG,
            focus_bg=DANGER, onleft=530, onright=530, onup=543, ondown=540),
        '</control>',
    ]

    footer = [
        lbl(48, 1038, 1824, 30,
            'Runs inside Hermes in the background — safe to leave or close OmniSearch · Select any recommendation to download',
            font='font12', color=MUTED, align='center'),
    ]

    return (
        '<control type="group"><visible>%s</visible>\n'
        '<animation type="Visible"><effect type="fade" start="0" end="100" time="180"/></animation>\n'
        '%s\n</control>'
    ) % (eq('view', 'hermes'), '\n'.join(toolbar + scope_bar + recs_group + downloads_group + footer))


def build_setup_view():
    controls = [
        img(310, 178, 1300, 724, 'shadow.png', color='AA000000', border=48),
        img(360, 220, 1200, 620, 'round24.png', color=CARD_BG, border=24),
        img(360, 220, 1200, 620, 'outline24.png', color=BORDER_STRONG, border=24),
        img(430, 286, 112, 112, 'logo.png', aspect='keep'),
        lbl(570, 284, 920, 56, 'OmniSearch', font='font45_title', color=TEXT),
        lbl(570, 344, 920, 38, 'Unified Semantic Media Hub & Hermes AI', font='font20_title', color=DIM),
        lbl(430, 424, 1060, 48, info('setup_title'), font='font30_title', color=SKY),
        textbox(430, 476, 1060, 212, info('setup_body'), font='font13', color=TEXT),
        btn(601, 430, 704, 340, 64, 'Open Settings', font='font20_title', bg='FF1B2B44',
            focus_bg=SKY, onleft=603, onright=602),
        btn(602, 796, 704, 340, 64, 'Retry Connection', font='font20_title', bg=HERMES_BG,
            focus_bg=HERMES_FOCUS, color=VIOLET, focus_color=BTN_FOCUS_TXT, onleft=601, onright=603),
        btn(603, 1162, 704, 240, 64, 'Close', font='font20_title', bg=BTN_BG,
            focus_bg=DANGER, onleft=602, onright=601),
    ]
    return (
        '<control type="group"><visible>%s</visible>\n'
        '<animation type="Visible"><effect type="fade" start="0" end="100" time="220"/></animation>\n'
        '%s\n</control>'
    ) % (eq('view', 'setup'), '\n'.join(controls))


def build_xml():
    ambient = [
        img(-20, -20, 1960, 1120, 'white.png', color=BG),
        img(-260, -320, 1180, 1180, 'glow.png', color='24F59E0B'),
        img(1060, -280, 1220, 1220, 'glow.png', color='2238BDF8'),
        img(840, 360, 1160, 1160, 'glow.png', color='1E10B981'),
        img(-120, 420, 1080, 1080, 'glow.png', color='1CA78BFA'),
    ]
    return '\n'.join([
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<!-- Generated by tools/make_omnisearch_skin.py; edit it there. -->',
        '<window>',
        '  <defaultcontrol always="true">101</defaultcontrol>',
        '  <coordinates><left>0</left><top>0</top></coordinates>',
        '  <animation effect="fade" start="0" end="100" time="220">WindowOpen</animation>',
        '  <animation effect="fade" start="100" end="0" time="160">WindowClose</animation>',
        '  <controls>',
        '\n'.join(ambient),
        build_topbar(),
        build_browse_view(),
        build_detail_view(),
        build_hermes_view(),
        build_setup_view(),
        '  </controls>',
        '</window>',
        '',
    ])


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    xml = build_xml()
    with open(OUT_PATH, 'w', encoding='utf-8') as f:
        f.write(xml)
    print('Wrote %s (%d bytes)' % (OUT_PATH, len(xml)))


if __name__ == '__main__':
    main()
