"""Automated validation suite for skin.asciiconsole (AsciiFin Console).

Run: python3 -m unittest tests/test_asciiconsole.py
"""

import os
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), '..'))
SKIN = os.path.join(ROOT, 'skin.asciiconsole')
XML_DIR = os.path.join(SKIN, 'xml')
MEDIA_DIR = os.path.join(SKIN, 'media')
FONTS_DIR = os.path.join(SKIN, 'fonts')
COLORS_DIR = os.path.join(SKIN, 'colors')

REQUIRED_WINDOWS = [
    'Home.xml',
    'Startup.xml',
    'MyVideoNav.xml',
    'MyMusicNav.xml',
    'MyPrograms.xml',
    'MyPics.xml',
    'AddonBrowser.xml',
    'MyFavourites.xml',
    'MyPlaylist.xml',
    'FileManager.xml',
    'VideoFullScreen.xml',
    'VideoOSD.xml',
    'DialogSeekBar.xml',
    'MusicVisualisation.xml',
    'MusicOSD.xml',
    'VideoOSDBookmarks.xml',
    'DialogSubtitles.xml',
    'DialogVideoInfo.xml',
    'DialogMusicInfo.xml',
    'DialogAddonInfo.xml',
    'DialogContextMenu.xml',
    'DialogSelect.xml',
    'DialogButtonMenu.xml',
    'DialogKeyboard.xml',
    'DialogNumeric.xml',
    'DialogConfirm.xml',
    'DialogExtendedProgressBar.xml',
    'DialogNotification.xml',
    'DialogBusy.xml',
    'DialogSlider.xml',
    'DialogVolumeBar.xml',
    'DialogSettings.xml',
    'DialogAddonSettings.xml',
    'Settings.xml',
    'SettingsCategory.xml',
    'SettingsSystemInfo.xml',
    'SkinSettings.xml',
    'LoginScreen.xml',
    'Pointer.xml',
]

HEX_COLOR_RE = re.compile(r'^[0-9A-Fa-f]{8}$')
VAR_RE = re.compile(r'\$VAR\[([^\],]+)')


class AsciiConsoleSkinTest(unittest.TestCase):
    def test_addon_xml_and_assets(self):
        addon_path = os.path.join(SKIN, 'addon.xml')
        self.assertTrue(os.path.isfile(addon_path))
        root = ET.parse(addon_path).getroot()
        self.assertEqual(root.attrib.get('id'), 'skin.asciiconsole')
        gui_req = [
            imp.attrib.get('version')
            for imp in root.findall('./requires/import')
            if imp.attrib.get('addon') == 'xbmc.gui'
        ]
        self.assertEqual(gui_req, ['5.17.0'])
        for asset in root.findall('.//assets/*'):
            if asset.text and asset.text.strip():
                self.assertTrue(
                    os.path.isfile(os.path.join(SKIN, asset.text.strip())),
                    f'Missing asset: {asset.text.strip()}',
                )

    def test_color_palettes_consistent(self):
        palettes = {}
        for fn in sorted(os.listdir(COLORS_DIR)):
            if not fn.endswith('.xml'):
                continue
            root = ET.parse(os.path.join(COLORS_DIR, fn)).getroot()
            names = {}
            for c in root.findall('color'):
                name = c.attrib['name']
                val = (c.text or '').strip()
                self.assertRegex(val, HEX_COLOR_RE, f'{fn}: bad hex color {name}={val}')
                names[name] = val
            palettes[fn] = set(names.keys())
        self.assertIn('defaults.xml', palettes)
        base = palettes['defaults.xml']
        for fn, names in palettes.items():
            self.assertEqual(names, base, f'Color key mismatch in {fn}: diff={names ^ base}')

    def test_fonts_exist(self):
        root = ET.parse(os.path.join(XML_DIR, 'Font.xml')).getroot()
        fonts = root.findall('.//font')
        self.assertGreater(len(fonts), 10)
        for font in fonts:
            fname = font.findtext('filename')
            self.assertTrue(fname, 'Font missing <filename>')
            self.assertTrue(
                os.path.isfile(os.path.join(FONTS_DIR, fname)),
                f'Missing font file: {fname}',
            )

    def test_required_windows_present(self):
        existing = set(os.listdir(XML_DIR))
        missing = [w for w in REQUIRED_WINDOWS if w not in existing]
        self.assertEqual(missing, [], f'Missing required window XMLs: {missing}')

    def test_all_xmls_parse_and_references_valid(self):
        # Gather valid symbols
        colors = {
            c.attrib['name']
            for c in ET.parse(os.path.join(COLORS_DIR, 'defaults.xml')).getroot().findall('color')
        }
        fonts = {
            f.findtext('name')
            for f in ET.parse(os.path.join(XML_DIR, 'Font.xml')).getroot().findall('.//font')
        }
        includes = set()
        variables = set()
        for inc_fn in ('Includes.xml', 'Views.xml', 'Defaults.xml', 'Variables.xml'):
            p = os.path.join(XML_DIR, inc_fn)
            if os.path.isfile(p):
                r = ET.parse(p).getroot()
                for el in r.findall('include'):
                    if 'name' in el.attrib:
                        includes.add(el.attrib['name'])
                for el in r.findall('variable'):
                    if 'name' in el.attrib:
                        variables.add(el.attrib['name'])

        color_tags = {
            'textcolor', 'focusedcolor', 'selectedcolor', 'disabledcolor',
            'shadowcolor', 'invalidcolor', 'backgroundcolor',
        }
        texture_tags = {
            'texture', 'texturefocus', 'texturenofocus', 'alttexturefocus', 'alttexturenofocus',
            'bordertexture', 'texturebg', 'midtexture', 'lefttexture', 'righttexture',
            'overlaytexture', 'texturesliderbackground', 'texturesliderbar',
            'texturesliderbarfocus', 'texturesliderbardisabled', 'textureslidernib',
            'textureslidernibfocus', 'textureslidernibdisabled',
            'textureradioonfocus', 'textureradioonnofocus', 'textureradioofffocus',
            'textureradiooffnofocus', 'textureradioondisabled', 'textureradiooffdisabled',
            'textureup', 'texturedown', 'textureupfocus', 'texturedownfocus',
            'textureupdisabled', 'texturedowndisabled', 'texturecolormask',
            'texturecolordisabledmask',
        }

        errors = []
        for fn in sorted(os.listdir(XML_DIR)):
            if not fn.endswith('.xml'):
                continue
            path = os.path.join(XML_DIR, fn)
            try:
                tree = ET.parse(path)
                root = tree.getroot()
            except ET.ParseError as exc:
                errors.append(f'{fn}: XML parse error: {exc}')
                continue

            for el in root.iter():
                tag = el.tag
                txt = (el.text or '').strip()

                # Check fonts
                if tag == 'font' and fn != 'Font.xml' and txt and not txt.startswith('$'):
                    if txt not in fonts:
                        errors.append(f'{fn}: unknown font "{txt}"')

                # Check colors
                if tag in color_tags and txt and not txt.startswith('$') and not HEX_COLOR_RE.match(txt):
                    if txt not in colors:
                        errors.append(f'{fn}: unknown color "{txt}" in <{tag}>')

                cd = el.attrib.get('colordiffuse', '').strip()
                if cd and not cd.startswith('$') and not HEX_COLOR_RE.match(cd) and cd not in colors:
                    errors.append(f'{fn}: unknown colordiffuse "{cd}"')

                # Check includes
                if tag == 'include' and 'name' not in el.attrib and 'file' not in el.attrib:
                    ref = el.attrib.get('content') or txt
                    if ref and ref not in includes:
                        errors.append(f'{fn}: unknown include "{ref}"')

                # Check variables
                for blob in [txt] + list(el.attrib.values()):
                    for m in VAR_RE.findall(blob):
                        if m not in variables:
                            errors.append(f'{fn}: unknown $VAR[{m}]')

                # Check static textures
                if tag in texture_tags and txt:
                    if not any(tok in txt for tok in ('$', 'Default', 'special://', 'http')):
                        if not os.path.isfile(os.path.join(MEDIA_DIR, txt)):
                            errors.append(f'{fn}: missing texture "{txt}"')

        self.assertEqual(errors, [], 'Skin validation errors:\n' + '\n'.join(errors[:40]))

    def test_all_skin_localize_strings_defined(self):
        po_path = os.path.join(SKIN, 'language', 'resource.language.en_gb', 'strings.po')
        self.assertTrue(os.path.isfile(po_path))
        with open(po_path, encoding='utf-8') as f:
            defined = set(re.findall(r'msgctxt "#(\d+)"', f.read()))
        missing = []
        for fn in sorted(os.listdir(XML_DIR)):
            if not fn.endswith('.xml'):
                continue
            with open(os.path.join(XML_DIR, fn), encoding='utf-8') as f:
                txt = f.read()
            for code in re.findall(r'\$LOCALIZE\[(31\d{3})\]', txt):
                if code not in defined:
                    missing.append(f'{fn}: $LOCALIZE[{code}]')
        self.assertEqual(missing, [], f'Undefined skin strings: {missing}')

    def test_no_sidebar_self_hiding_visible_trap(self):
        traps = []
        for fn in sorted(os.listdir(XML_DIR)):
            if not fn.endswith('.xml'):
                continue
            root = ET.parse(os.path.join(XML_DIR, fn)).getroot()
            for el in root.iter('control'):
                if el.attrib.get('type') != 'group':
                    continue
                direct_vis = [
                    (v.text or '').strip()
                    for v in el.findall('visible')
                ]
                if not any('ControlGroup(9000).HasFocus()' in v for v in direct_vis):
                    continue
                has_9000 = any(
                    c.attrib.get('id') == '9000'
                    for c in el.iter('control')
                )
                if has_9000:
                    traps.append(f'{fn}: outer <group> hides focusable control 9000 with ControlGroup(9000).HasFocus()')
        self.assertEqual(traps, [], 'Sidebar focus-trap regressions:\n' + '\n'.join(traps))

    def test_no_unguarded_focusedlayout_in_multicontrol_windows(self):
        # Single-container windows where the container always owns window focus
        single_container_whitelist = {
            ('Settings.xml', '9000'),
            ('DialogButtonMenu.xml', '9000'),
        }
        unguarded = []
        for fn in sorted(os.listdir(XML_DIR)):
            if not fn.endswith('.xml'):
                continue
            root = ET.parse(os.path.join(XML_DIR, fn)).getroot()
            for ctrl in root.iter('control'):
                ctype = ctrl.attrib.get('type', '')
                if ctype not in ('list', 'panel', 'fixedlist', 'wraplist'):
                    continue
                cid = ctrl.attrib.get('id', '')
                if (fn, cid) in single_container_whitelist:
                    continue
                fl = ctrl.find('focusedlayout')
                if fl is None:
                    continue
                # Includes AsciiPosterCardFocus / AsciiWideCardFocus handle HasFocus internally
                inc_names = {
                    inc.attrib.get('content', '') or (inc.text or '').strip()
                    for inc in fl.iter('include')
                }
                if inc_names & {'AsciiPosterCardFocus', 'AsciiWideCardFocus'}:
                    continue
                has_focus_guard = any(
                    'HasFocus' in (v.text or '')
                    for v in fl.iter('visible')
                )
                if not has_focus_guard:
                    unguarded.append(f'{fn}: {ctype} id="{cid}" focusedlayout lacks HasFocus visibility guard')
        self.assertEqual(unguarded, [], 'Double-focus regressions:\n' + '\n'.join(unguarded))

    def test_no_container_nested_inside_grouplist(self):
        nested = []
        for fn in sorted(os.listdir(XML_DIR)):
            if not fn.endswith('.xml'):
                continue
            root = ET.parse(os.path.join(XML_DIR, fn)).getroot()
            for gl in root.iter('control'):
                if gl.attrib.get('type') != 'grouplist':
                    continue
                gl_id = gl.attrib.get('id', '')
                for child in gl.iter('control'):
                    if child is gl:
                        continue
                    if child.attrib.get('type') in ('list', 'panel', 'fixedlist', 'wraplist'):
                        nested.append(
                            f'{fn}: {child.attrib.get("type")} id="{child.attrib.get("id", "")}" '
                            f'nested inside grouplist id="{gl_id}"'
                        )
        self.assertEqual(nested, [], 'Nested container inside grouplist regressions:\n' + '\n'.join(nested))


if __name__ == '__main__':
    unittest.main()
