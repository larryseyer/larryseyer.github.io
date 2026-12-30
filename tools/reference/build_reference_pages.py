#!/usr/bin/env python3
"""Generate the Larry Seyer Drums Keyboard Shortcuts and MIDI reference pages.

    python3 tools/reference/build_reference_pages.py            # write both pages
    python3 tools/reference/build_reference_pages.py --check    # report only
    python3 tools/reference/build_reference_pages.py --ref <git ref of the app>

The pages are built from the committed code of the app repo (read-only: only
`git archive` and `git rev-parse` are run against it, and a QuickPick or other
uncommitted work in its working tree is never read). The default ref is HEAD.

  * Key bindings and the GM, EX and E-Kit note maps are read by compiling two
    tiny C++ programs (dump_keys.cpp, dump_note_maps.cpp) against the app's own
    headers, so the pages are what the app's own code does.
  * Channels, defaults and CC numbers are read from the app's headers.
  * Words live in key_descriptions.json and midi_reference.json. The build fails
    on an action or CC that has no wording, on wording for something the app no
    longer has, on a claim whose source line has changed, on a banned word, on a
    price, and on a straight apostrophe.
"""
import argparse
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
PROJ = os.path.join(REPO, 'pages', 'projects')
TEMPLATE = os.path.join(PROJ, 'larry-seyer-drums-updates.html')
OSC_JSON = os.path.join(REPO, 'tools', 'osc', 'osc_descriptions.json')
DEFAULT_APP = os.environ.get('LSD_APP_REPO', '/Users/larryseyer/AudioDevelopment/LarrySeyerDrums')
CXX = os.environ.get('CXX', '/usr/bin/clang++' if os.path.exists('/usr/bin/clang++') else 'c++')
BASE = 'https://larryseyer.com/pages/projects/'
IMG = 'https://larryseyer.com/images/projects/larry-seyer-drums-logo-black-1200.png?v=20261109'
PRICE = re.compile(r'[$\u20ac\u00a3]\s*\d')
ARCHIVE_PATHS = ['src/seyer-core/include', 'src/seyer-plugin/keys', 'src/seyer-plugin/PluginProcessor.cpp']

KEYS_FILE = 'larry-seyer-drums-keyboard-shortcuts.html'
MIDI_FILE = 'larry-seyer-drums-midi.html'

CATEGORY_ORDER = ['Transport', 'Edit', 'Song', 'Player', 'Mixer', 'Pattern Editor', 'MIDI', 'App', 'Presets']
CATEGORY_TITLE = {'Pattern Editor': 'Block Editor'}
CONTEXT_TEXT = {'global': 'Anywhere', 'song': 'Song view', 'pattern': 'Block editor open'}


# ---------------------------------------------------------------- helpers
def h16(s):
    return hashlib.sha256(s.lower().encode()).hexdigest()[:16]


def banned_terms(text, hashes):
    w = re.findall(r'[a-z0-9]+', text.lower())
    grams = set(w) | {a + ' ' + b for a, b in zip(w, w[1:])}
    return sorted(g for g in grams if h16(g) in hashes)


def esc(s):
    """HTML-escape, typographic apostrophes and dashes, `code` spans."""
    s = html.escape(s, quote=False)
    s = s.replace("'", '&rsquo;').replace(' -- ', ' &mdash; ')
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    return s


def typographic(markup):
    """Straight apostrophes in text (not in tags) become &rsquo;."""
    return ''.join(p if p.startswith('<') else p.replace("'", '&rsquo;') for p in re.split(r'(<[^>]+>)', markup))


def table(headers, rows, cls='ref-table'):
    h = ''.join('<th scope="col">%s</th>' % x for x in headers)
    body = '\n'.join('            <tr>%s</tr>' % ''.join(c if c.startswith('<td') else '<td>%s</td>' % c for c in r)
                     for r in rows)
    return ('        <div class="ref-table-wrap"><table class="%s">\n          <thead><tr>%s</tr></thead>\n'
            '          <tbody>\n%s\n          </tbody>\n        </table></div>\n' % (cls, h, body))


def ranges(nums):
    nums = sorted(nums)
    out, i = [], 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        out.append(str(nums[i]) if i == j else '%d to %d' % (nums[i], nums[j]))
        i = j + 1
    return ', '.join(out)


NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']


def pitch(n):
    """Pitch name with middle C = C4 = note 60."""
    return '%s%d' % (NOTE_NAMES[n % 12], n // 12 - 1)


# ---------------------------------------------------------------- app source
class AppSource:
    def __init__(self, repo, ref):
        self.repo = repo
        git = ['git', '-C', repo, '--no-optional-locks']
        self.sha = subprocess.check_output(git + ['rev-parse', '--verify', ref + '^{commit}'], text=True).strip()
        self.date = subprocess.check_output(git + ['show', '-s', '--format=%cs', self.sha], text=True).strip()
        self.tmp = tempfile.mkdtemp(prefix='lsd-ref-')
        tar = subprocess.Popen(git + ['archive', self.sha] + ARCHIVE_PATHS, stdout=subprocess.PIPE)
        subprocess.check_call(['tar', '-x', '-C', self.tmp], stdin=tar.stdout)
        if tar.wait() != 0:
            raise SystemExit('git archive failed')

    def path(self, rel):
        return os.path.join(self.tmp, rel)

    def read(self, rel):
        with open(self.path(rel), encoding='utf-8', errors='replace') as f:
            return f.read()

    def run_dumper(self, cpp, includes):
        exe = os.path.join(self.tmp, os.path.splitext(os.path.basename(cpp))[0])
        cmd = [CXX, '-std=c++20', '-O0'] + ['-I' + self.path(i) for i in includes] + [os.path.join(HERE, cpp), '-o', exe]
        subprocess.check_call(cmd)
        return json.loads(subprocess.check_output([exe], text=True))

    def close(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


def num(text, name, kind=r'\d+'):
    m = re.search(r'\b%s\b\s*(?:=|\{)\s*(%s)' % (re.escape(name), kind), text)
    if not m:
        raise SystemExit('PROBLEM: could not read %s from the app source' % name)
    return m.group(1)


def read_facts(app):
    f = {}
    cc = app.read('src/seyer-core/include/seyer/midi/MidiCCMap.h')
    consts, ns = {}, ''
    for line in cc.splitlines():
        if re.match(r'\s*namespace global\b', line):
            ns = 'global::'
        elif re.match(r'\s*\}\s*//\s*namespace global', line):
            ns = ''
        m = re.match(r'\s*constexpr uint8_t (\w+)\s*=\s*(\d+);', line)
        if m:
            consts[ns + m.group(1)] = int(m.group(2))
    f['cc'] = consts
    ss = app.read('src/seyer-core/include/seyer/state/SystemSettings.h')
    f['control_channel'] = int(num(ss, 'kDefaultMidiControlChannel'))
    f['pc_channel'] = int(num(ss, 'kDefaultProgramChangeChannel'))
    f['qp_channel'] = int(num(ss, 'kDefaultQuickPickChannel'))
    m = re.search(r'playerMidiChannels\s*\{\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\s*\}', ss)
    f['player_channels'] = [int(x) for x in m.groups()]
    f['accept_pc'] = num(ss, 'acceptProgramChanges', 'true|false') == 'true'
    f['ignore_pc_playing'] = num(ss, 'ignoreProgramChangesWhilePlaying', 'true|false') == 'true'
    f['record_count_in'] = int(num(ss, 'recordCountInBars'))
    f['record_from'] = int(num(ss, 'recordFromChannel'))
    f['record_quantized'] = num(ss, 'recordPlayQuantized', 'true|false') == 'true'
    f['bank_mode_default'] = re.search(r'bankSelectMode\s*=\s*BankSelectMode::(\w+)', ss).group(1)
    m = re.search(r'enum class BankSelectMode\s*\{\s*(\w+)\s*=\s*0,\s*(\w+)\s*=\s*1', ss)
    f['bank_mode_first'], f['bank_mode_second'] = m.groups()
    f['input_layout_default'] = re.search(r'midiInputLayout\s*=\s*InputLayout::(\w+)', ss).group(1)
    qc = app.read('src/seyer-core/include/seyer/quickpick/QuickPickCatalog.h')
    f['qp_slots'] = int(num(qc, 'kSlots'))
    f['qp_beat_note'] = int(num(qc, 'kBeatNote'))
    f['qp_preset_note'] = int(num(qc, 'kPresetNote'))
    f['qp_fill_note'] = int(num(qc, 'kFillNote'))
    f['qp_sidestick_note'] = int(num(qc, 'kSideStickNote'))
    f['qp_bank'] = int(num(app.read('src/seyer-core/include/seyer/quickpick/QuickPickPairs.h'), 'kQuickPickBank'))
    f['bank_count'] = int(num(app.read('src/seyer-core/include/seyer/midi/MidiBank.h'), 'kMidiBankCount'))
    te = app.read('src/seyer-core/include/seyer/midi/TriggerCcEdge.h')
    f['press_at'] = int(num(te, 'kPressAt'))
    f['release_below'] = int(num(te, 'kReleaseBelow'))
    f['quiet_gap_ms'] = int(round(float(num(te, 'kQuietGapSeconds', r'[\d.]+')) * 1000))
    ce = app.read('src/seyer-core/include/seyer/sync/MidiClockOutEdge.h')
    f['ticks_per_sixteenth'] = int(num(ce, 'kTicksPerSixteenth'))
    f['spp_max'] = int(num(ce, 'kSppMaxSixteenths'))
    mf = app.read('src/seyer-core/include/seyer/midi/MixerFaderCcMap.h')
    body = mf[mf.index('static constexpr bool isReserved'):mf.index('static constexpr bool isAssignable')]
    f['reserved_cc'] = sorted(set(re.findall(r'case (global::\w+):', body)))
    return f


# ---------------------------------------------------------------- key chords
MOD_SYMBOL = [('ctrl', '\u2303', 'Control'), ('option', '\u2325', 'Option'), ('shift', '\u21e7', 'Shift'),
              ('command', '\u2318', 'Command')]
KEY_NAMES = {
    'spacebar': ('Space', 'Space'), 'cursor up': ('\u2191', 'Up Arrow'), 'cursor down': ('\u2193', 'Down Arrow'),
    'cursor left': ('\u2190', 'Left Arrow'), 'cursor right': ('\u2192', 'Right Arrow'),
    'backspace': ('\u232b', 'Delete'), 'tab': ('\u21e5', 'Tab'), 'return': ('\u21a9', 'Return'),
    'home': ('Home', 'Home'), 'end': ('End', 'End'), 'insert': ('Ins', 'Insert'),
    'page up': ('Pg Up', 'Page Up'), 'page down': ('Pg Dn', 'Page Down'),
}
PUNCT = {',': 'Comma', '.': 'Period', '/': 'Slash', '-': 'Minus', '=': 'Equals', '+': 'Plus',
         '[': 'Left Bracket', ']': 'Right Bracket', '`': 'Backtick', '?': 'Question Mark'}


def chord(text):
    parts = text.split(' + ')
    key = parts[-1]
    mods = {'ctrl' if m == 'control' else m for m in parts[:-1]}
    unknown = mods - {m for m, _, _ in MOD_SYMBOL}
    if unknown:
        raise SystemExit('PROBLEM: unknown modifier %s in chord %r' % (sorted(unknown), text))
    sym = ''.join(s for m, s, _ in MOD_SYMBOL if m in mods)
    words = [w for m, _, w in MOD_SYMBOL if m in mods]
    if key in KEY_NAMES:
        ks, kw = KEY_NAMES[key]
    elif key.startswith('numpad '):
        ks, kw = 'Num ' + key[7:], 'Number pad ' + key[7:]
    elif key in PUNCT:
        ks, kw = key, PUNCT[key]
    elif re.fullmatch(r'F\d+', key) or re.fullmatch(r'[A-Z0-9]', key):
        ks, kw = key, key
    else:
        raise SystemExit('PROBLEM: unknown key %r in chord %r' % (key, text))
    plain = ' + '.join(words + [kw])
    return '<kbd class="kb" title="%s" aria-label="%s">%s%s</kbd>' % (plain, plain, sym, esc(ks)), plain


# ---------------------------------------------------------------- page chrome
def page(slug_file, title, desc, og_desc, comment, heading, intro_html, body_html, toc, extra_css=''):
    t = open(TEMPLATE, encoding='utf-8').read()
    header = t[t.index('<body>') + len('<body>'):t.index('<main>')]
    footer = t[t.index('</main>') + len('</main>'):]
    url = BASE + slug_file
    intro_html, body_html = typographic(intro_html), typographic(body_html)
    toc_html = '\n'.join('          <li><a href="#%s">%s</a></li>' % (i, esc(n)) for i, n in toc)
    return '''<!DOCTYPE html>
<html lang="en">
<!--
  GENERATED FILE. Do not edit by hand.
%s
  Regenerate both reference pages with:
       python3 tools/reference/build_reference_pages.py
  Wording lives in tools/reference/key_descriptions.json and tools/reference/midi_reference.json.
-->
<head>
  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-TS207FNV53"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
    gtag('config', 'G-TS207FNV53');
  </script>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="%s">
  <meta property="og:title" content="%s - Larry Seyer">
  <meta property="og:description" content="%s">
  <meta property="og:image" content="%s">
  <meta property="og:image:alt" content="Larry Seyer Drums logo">
  <meta property="og:url" content="%s">
  <meta property="og:type" content="website">
  <meta name="twitter:card" content="summary">
  <meta name="twitter:image" content="%s">
  <meta name="twitter:image:alt" content="Larry Seyer Drums logo">
  <title>%s - Larry Seyer</title>
  <link rel="canonical" href="%s">
  <link rel="stylesheet" href="../../css/style.css">
  <link rel="icon" type="image/x-icon" href="../../favicon.ico">
  <link rel="apple-touch-icon" href="../../images/projects/larry-seyer-drums-touch-icon.png?v=20261109">
  <style>
    .ref-table-wrap { overflow-x: auto; margin: 1rem 0 2rem; -webkit-overflow-scrolling: touch; }
    .ref-table { width: 100%%; border-collapse: collapse; font-size: .92rem; }
    .ref-table th, .ref-table td { text-align: left; vertical-align: top; padding: .45rem .6rem; border-bottom: 1px solid rgba(128,128,128,.3); }
    .ref-table th { white-space: nowrap; }
    .ref-table td:first-child code { white-space: nowrap; }
    .ref-toc { columns: 2 220px; margin: 1rem 0 2rem; }
    .ref-section-note { color: var(--color-text-secondary); }
    .kb { font-family: var(--font-body); font-weight: 500; font-size: .95em; white-space: nowrap; padding: .08rem .38rem; border: 1px solid var(--color-border-lit); border-radius: 4px; background: var(--color-surface-2); display: inline-block; margin: .1rem .25rem .1rem 0; }
    .keys-matrix td:nth-child(2), .keys-matrix th:nth-child(2) { min-width: 15rem; }
    .keys-matrix td:nth-child(3), .keys-matrix th:nth-child(3) { min-width: 7rem; }
    .keys-matrix td:nth-child(n+4), .keys-matrix th:nth-child(n+4) { min-width: 8.5rem; }
    .keys-matrix td:first-child, .keys-matrix th:first-child { position: sticky; left: 0; z-index: 1; background: var(--color-bg); min-width: 11rem; box-shadow: 1px 0 0 var(--color-border); }
    .ref-na { color: var(--color-text-secondary); }
    @media (max-width: 640px) { .keys-matrix td:first-child, .keys-matrix th:first-child { min-width: 8.5rem; } .keys-matrix td:nth-child(2), .keys-matrix th:nth-child(2) { min-width: 11rem; } .ref-table { font-size: .85rem; } }
%s
  </style>
</head>
<body>%s<main>
    <section class="section" id="reference">
      <div class="container">
        <h1>%s</h1>
%s

        <h2 id="contents">Contents</h2>
        <ul class="ref-toc">
%s
        </ul>

%s
      </div>
    </section>
  </main>%s''' % (comment, desc, title, og_desc, IMG, url, IMG, title, url, extra_css, header, heading,
                  intro_html, toc_html, body_html, footer)


# ---------------------------------------------------------------- keys page
def build_keys(app, keys, problems):
    desc = json.load(open(os.path.join(HERE, 'key_descriptions.json'), encoding='utf-8'))
    schemes = [s['name'] for s in keys['schemes']]
    scheme_title = {n: ('Larry Seyer Drums' if n == schemes[0] else n) for n in schemes}
    ids = [a['id'] for a in keys['actions']]
    for i in ids:
        if i not in desc:
            problems.append('NO KEY DESCRIPTION for %s' % i)
    for i in desc:
        if i not in ids:
            problems.append('STALE KEY DESCRIPTION for %s (the app no longer has it)' % i)
    if len(schemes) != 7:
        problems.append('EXPECTED 7 schemes (Larry Seyer Drums + DAW 1-6), found %d' % len(schemes))
    stats = {'actions': len(ids), 'with_key': 0, 'per_scheme_chords': {}, 'per_scheme_actions': {}, 'fixed': len(keys['fixed'])}
    for s in schemes:
        stats['per_scheme_chords'][s] = sum(len(a['keys'][s]) for a in keys['actions'])
        stats['per_scheme_actions'][s] = sum(1 for a in keys['actions'] if a['keys'][s])
    stats['with_key'] = sum(1 for a in keys['actions'] if any(a['keys'][s] for s in schemes))
    unbound = [a['id'] for a in keys['actions'] if not any(a['keys'][s] for s in schemes)]
    stats['unbound'] = unbound

    cats = []
    for c in CATEGORY_ORDER:
        rows = [a for a in keys['actions'] if a['category'] == c]
        if rows:
            cats.append((c, rows))
    for a in keys['actions']:
        if a['category'] not in CATEGORY_ORDER:
            problems.append('NEW CATEGORY %r (add it to CATEGORY_ORDER)' % a['category'])
    fixed_after = {}
    for g in keys['fixed']:
        fixed_after.setdefault(g['after'], []).append(g)

    def cell(a, s):
        chords = a['keys'][s]
        if not chords:
            return '<span class="ref-na">&mdash;</span>'
        return ' '.join(chord(c)[0] for c in chords)

    sec = []
    toc = [('reading', 'How to read this page'), ('platforms', 'Mac, iPad and iPhone'),
           ('rebinding', 'Changing a key'), ('schemes', 'The seven schemes')]
    body = []
    body.append('''        <h2 id="reading">How to read this page</h2>
        <ul class="features">
          <li><strong>Seven schemes</strong>Larry Seyer Drums ships with its own key scheme and six alternates named DAW 1 to DAW 6, each laid out like a different workflow. Pick one in the Keyboard Shortcuts window (press <kbd class="kb">K</kbd>). Every row below shows the key for each scheme side by side.</li>
          <li><strong>Modifier symbols</strong><kbd class="kb">&#8963;</kbd> Control, <kbd class="kb">&#8997;</kbd> Option, <kbd class="kb">&#8679;</kbd> Shift, <kbd class="kb">&#8984;</kbd> Command. Hover over or tap a key for its name in words. More than one key on a row means either one works.</li>
          <li><strong>Where a key works</strong>&ldquo;Anywhere&rdquo; keys work on every screen. &ldquo;Song view&rdquo; keys work while the block editor is closed. &ldquo;Block editor open&rdquo; keys work only while the block editor is open. The same key can do one thing in each, such as <kbd class="kb">Z</kbd> for zoom.</li>
          <li><strong>Names</strong>Action names are the ones shown in the Keyboard Shortcuts window. A few of them still say &ldquo;Pattern Editor&rdquo; for what the rest of this site calls the block editor.</li>
          <li><strong>Version 1.0</strong>These are the keys for Drums mode, which is what Version 1.0 plays.</li>
        </ul>
''')
    body.append('''        <h2 id="platforms">Mac, iPad and iPhone</h2>
        <ul class="features">
          <li><strong>The same keys on all three</strong>The Mac, the iPad and the iPhone read the same catalog of shortcuts with the same modifier keys, so every key on this page is the same on all three. <kbd class="kb">&#8984;</kbd> is the Command key on a Mac keyboard and on a keyboard attached to an iPad or iPhone. <kbd class="kb">&#8963;</kbd> is the separate Control key; it is not a stand-in for Command.</li>
          <li><strong>iPad and iPhone need a keyboard</strong>On an iPhone or iPad the shortcuts work with a USB or wireless keyboard. Menu rows show their key only while a keyboard is connected. Held keys, such as Solo In Front, work too.</li>
          <li><strong>Number row</strong>Chords that use Shift with a number key are matched through the US number row. On a keyboard laid out differently they may not fire.</li>
          <li><strong>Function keys</strong>F-key chords (F2, F3, F5, F6, F9, F10, F12) need a keyboard that sends function keys. Many iPad and iPhone keyboards have no function row. The number pad keys likewise need a keyboard with a number pad.</li>
          <li><strong>In a plug-in</strong>In a host, the plug-in window needs keyboard focus before keys reach it. In a host on an iPhone or iPad the plug-in window is QuickPick and the host normally keeps the keyboard, so use shortcuts in the full app.</li>
        </ul>
''')
    body.append('''        <h2 id="rebinding">Changing a key</h2>
        <ul class="features">
          <li><strong>Every shortcut can be rebound</strong>Open the Keyboard Shortcuts window with <kbd class="kb">K</kbd> or from the three-dot menu, choose an action, and press the key you want. Your own keys override the scheme, and a key you choose for one action is taken away from any other action that could be active at the same time.</li>
          <li><strong>Search, reset, import, export</strong>The window is searchable. You can reset a key or a whole scheme, and import or export a shortcut set.</li>
          <li><strong>Unbound actions</strong>An action can be left with no key at all.%s</li>
        </ul>
''' % (' Select Blank Span at Cursor ships with no key in any scheme.' if 'song.select_blank_span' in unbound else ''))
    srows = []
    for s, sc in zip(schemes, keys['schemes']):
        srows.append([esc(scheme_title[s] + (' (default)' if s == schemes[0] else '')), esc(sc['line']),
                      str(stats['per_scheme_actions'][s]), str(stats['per_scheme_chords'][s])])
    body.append('        <h2 id="schemes">The seven schemes</h2>\n        <p class="ref-section-note">%d actions in all. A scheme can give an action more than one key, so keys outnumber actions. The count of keys leaves out the %d mouse and trackpad gestures, which are the same in every scheme.</p>\n%s'
                % (stats['actions'], stats['fixed'], table(
                    ['Scheme', 'The idea', 'Actions with a key', 'Keys'], srows)))
    for c, rows in cats:
        cid = 'keys-' + re.sub(r'[^a-z]+', '-', CATEGORY_TITLE.get(c, c).lower()).strip('-')
        toc.append((cid, CATEGORY_TITLE.get(c, c)))
        trs = []
        for a in rows:
            trs.append([esc(a['name']), esc(desc.get(a['id'], '')), esc(CONTEXT_TEXT[a['context']])]
                       + [cell(a, s) for s in schemes])
            for g in fixed_after.get(a['id'], []):
                trs.append([esc(g['name']), esc('Fixed gesture, the same in every scheme and not rebindable.'), esc('Block editor open' if g['id'].startswith('pattern.') else 'During QuickPick MIDI Learn' if g['id'].startswith('app.quick_pick_learn') else 'Anywhere'),
                            '<td colspan="7">%s</td>' % esc(g['text'])])
        # Fixed gestures anchored to an action that sits in another category are kept with that action.
        body.append('        <h2 id="%s">%s</h2>\n%s' % (cid, esc(CATEGORY_TITLE.get(c, c)), table(
            ['Action', 'What it does', 'Works in'] + [esc(scheme_title[s]) for s in schemes], trs, 'ref-table keys-matrix')))
    for g in keys['fixed']:
        if g['after'] not in ids:
            problems.append('FIXED GESTURE %s anchors to a missing action %s' % (g['id'], g['after']))
    intro = ('        <p class="mb-md">Every keyboard shortcut in Larry Seyer Drums, in all seven key schemes: the Larry Seyer Drums scheme the app opens on and DAW 1 to DAW 6. '
             'It lists %d actions with their keys, %s. Every shortcut can be rebound. <a href="larry-seyer-drums.html">Back to Larry Seyer Drums</a>, '
             'or see the <a href="larry-seyer-drums-midi.html">MIDI reference</a> and the <a href="larry-seyer-drums-osc.html">OSC reference</a>.</p>'
             % (stats['with_key'], 'and the %d mouse and trackpad gestures that go with them' % stats['fixed']))
    comment = ('  This page is generated from the key catalog in the Larry Seyer Drums app source\n'
               '  (src/seyer-plugin/keys/KeyBindingCatalog.h at app commit %s, %s).' % (app.sha[:12], app.date))
    html_ = page(KEYS_FILE, 'Larry Seyer Drums Keyboard Shortcuts Reference',
                 'Every keyboard shortcut in Larry Seyer Drums, The Drum DAW by Larry Seyer, in all seven key schemes, with what each does.',
                 'Every Larry Seyer Drums keyboard shortcut in every scheme, with a short description of each.',
                 comment, 'Larry Seyer Drums Keyboard Shortcuts Reference', intro, '\n'.join(body), toc)
    return html_, stats


# ---------------------------------------------------------------- MIDI page
def build_midi(app, facts, maps, problems):
    data = json.load(open(os.path.join(HERE, 'midi_reference.json'), encoding='utf-8'))
    gm_names = {int(k): v for k, v in data['gm_names'].items()}
    cc = facts['cc']
    ex_rows = {r['note']: r for r in maps['ex_rows']}
    live = {k: {e['note']: e for e in v} for k, v in maps['live'].items()}
    ex_to_gm = maps['ex_to_gm']
    ppc = app.read('src/seyer-plugin/PluginProcessor.cpp')

    # Claims that the page makes about the code must still be in the code.
    for chk in data['source_checks']:
        text = app.read(chk['file']) if chk['file'] != 'src/seyer-plugin/PluginProcessor.cpp' else ppc
        if not re.search(chk['re'], text):
            problems.append('SOURCE CHECK FAILED: %s (looked for /%s/ in %s)' % (chk['what'], chk['re'], chk['file']))

    # Every CC constant needs wording or an explicit reason it is withheld.
    documented = {c['const'] for c in data['ccs']}
    for name in sorted(cc):
        if name not in documented and name not in data['withheld']:
            problems.append('NEW CC CONSTANT %s has no wording and is not in "withheld"' % name)
    for name in sorted(documented | set(data['withheld'])):
        if name not in cc:
            problems.append('STALE CC ENTRY %s (the app no longer defines it)' % name)
    for name in facts['reserved_cc']:
        if name not in cc:
            problems.append('RESERVED CC %s is not defined' % name)

    def dest(layout, n):
        """What note n does in this input layout: ('hit', exnote, drums?), ('ks', idx) or None."""
        e = live[layout].get(n)
        if not e or e['kind'] == 'drop':
            return None
        if e['kind'] == 'keyswitch':
            return ('ks', e['hat_key_switch'])
        row = ex_rows.get(e['ex'])
        if row is None:          # a note the layout passes on that no EX sound answers to
            return None
        return ('hit', e['ex'], bool(row['drums']), e)

    def sound(d):
        if d is None:
            return '<span class="ref-na">Ignored</span>'
        if d[0] == 'ks':
            return 'Hi-hat key switch, position %d' % (d[1] + 1)
        r = ex_rows[d[1]]
        if not r['drums']:
            return '<span class="ref-na">Belongs to a mode outside Version 1.0</span>'
        return esc(r['label']).replace('\u2014', '&mdash;')

    def sound_plain(d):
        if d is None:
            return 'ignored'
        if d[0] == 'ks':
            return 'ks%d' % d[1]
        return 'ex%d' % d[1]

    cch, pch, qch = facts['control_channel'], facts['pc_channel'], facts['qp_channel']
    pl = facts['player_channels']
    press, rel, gap = facts['press_at'], facts['release_below'], facts['quiet_gap_ms']
    qb, qp, qs = facts['qp_beat_note'], facts['qp_preset_note'], facts['qp_slots']
    bank = facts['qp_bank']
    blk0 = cc['global::BLOCK_TRIGGER_BASE']
    blkN = cc['global::BLOCK_TRIGGER_COUNT']
    tps = facts['ticks_per_sixteenth']
    reserved_text = ranges(sorted({cc[n] for n in facts['reserved_cc']} | set(range(blk0, blk0 + blkN))))
    if facts['bank_mode_default'] != facts['bank_mode_first']:
        problems.append('BANK SELECT default changed to %s; the wording assumes the Looper format' % facts['bank_mode_default'])
    if facts['bank_mode_second'] != 'Standard':
        problems.append('BANK SELECT formats changed (%s); the wording assumes Looper and Standard' % facts['bank_mode_second'])
    if facts['input_layout_default'] != 'GeneralMidi':
        problems.append('INPUT LAYOUT default changed to %s; the wording assumes GM' % facts['input_layout_default'])
    if facts['bank_count'] != 127 or bank != facts['bank_count'] - 1:
        problems.append('QuickPick bank is no longer the last bank')

    toc = [('basics', 'Basics'), ('channels', 'Channels'), ('notes', 'Notes: GM, EX and E-Kit'),
           ('quickpick-notes', 'QuickPick notes'), ('cc', 'Control changes (CCs)'),
           ('program-change', 'Program Change and Bank Select'), ('learn', 'MIDI Learn for mixer faders'),
           ('clock', 'MIDI Clock and Song Position'), ('midi-out', 'MIDI out'), ('export', 'MIDI file export')]
    B = []
    B.append('''        <h2 id="basics">Basics</h2>
        <ul class="features">
          <li><strong>Standard MIDI</strong>Larry Seyer Drums speaks standard MIDI 1.0: channels 1 to 16, 7-bit control changes, 24 clocks per quarter note. Note names on this page use middle C = C4 = note 60.</li>
          <li><strong>Where MIDI comes from</strong>Standalone on a Mac, iPad or iPhone it listens to the MIDI inputs you choose in App Settings, and it also publishes two virtual ports of its own, <code>Larry Seyer Drums IN</code> (send to it) and <code>Larry Seyer Drums OUT</code> (listen to it). As a plug-in, the host routes MIDI in and out, and a plug-in publishes no ports.</li>
          <li><strong>No feedback loops</strong>A note Larry Seyer Drums has just sent is recognized if it arrives back on an input, and dropped, so a patchbay, host or hardware loop cannot run away. The app also keeps its own virtual output out of its list of inputs.</li>
          <li><strong>Version 1.0</strong>Version 1.0 plays Drums mode, so this page documents Drums. Notes and controls that belong to other player modes are left out or marked.</li>
        </ul>
''')
    # ---- channels
    plist = ', '.join('Player %d on channel %d' % (i + 1, c) for i, c in enumerate(pl))
    ch_rows = [
        ['Player channels', '%s (by default)' % esc(plist), '1 to 16 each',
         esc("Each player listens on its own channel and sends on it. Notes and controls on a player's channel reach that player; two players on one channel both hear it. Set in App Settings, MIDI Output, Player Channels.")],
        ['Control channel', str(cch), '1 to 16',
         esc("The global CCs arrive here: tempo, swing, master velocity, Lift, Fill, Crash After Fill, and any mixer fader you have learned. It is no player's channel and notes on it never play a drum.")],
        ['Program Change channel', '%d%s' % (pch, esc(' (by default)')), '1 to 16, or Omni',
         esc('Program Change, Bank Select and the block-jump CCs are read here. Omni accepts them on any channel. Notes on this channel never play a drum (unless it is Omni).')],
        ['QuickPick channel', '%d (by default)' % qch, '1 to 16, or Off',
         esc("QuickPick's note triggers are read here only. Notes on this channel never play a drum. Off turns QuickPick note control off.")],
        ['Record From', 'All channels' if facts['record_from'] == 0 else str(facts['record_from']), 'All, or 1 to 16',
         esc('The channel a recorded take listens to. While a take records a channel, its notes play the armed block through that block\'s sound.')],
    ]
    B.append('        <h2 id="channels">Channels</h2>\n        <p class="ref-section-note">These are the defaults; all of them are settings, and they are machine settings that a song, a recall or a Program Change never changes, so a live rig keeps its routing.</p>\n'
             + table(['Channel', 'Default', 'Range', 'What it carries'], ch_rows))
    # ---- notes
    N = []
    N.append('''        <h2 id="notes">Notes: GM, EX and E-Kit</h2>
        <p>The drum notes that arrive on a player's channel are read in one of three <strong>MIDI Input Layouts</strong>, chosen in App Settings. The default is General MIDI. Every layout ends up at the same place: an EX drum note, which is Larry Seyer Drums' own note map. Velocity 0 is a note off and never plays. A note-off never stops a drum that did not start from its note-on.</p>
        <ul class="features">
          <li><strong>General MIDI (GM)</strong>The standard drum map, for keyboards, pads and DAW tracks that send GM drums.</li>
          <li><strong>EX</strong>Larry Seyer Drums' own map, with a separate note for each articulation. Choose it when the notes come from a Larry Seyer Drums file or from a controller set up for EX.</li>
          <li><strong>E-Kit</strong>For electronic kits. It is read like GM, with the differences listed below, and it adds rim notes for the toms.</li>
        </ul>
''')
    # GM table
    gm_rows = []
    for n in sorted(gm_names):
        d = dest('gm', n)
        extra = ''
        if d and d[0] == 'hit' and d[2] and d[3]['velocity_modsim']:
            extra = esc('Velocity also steers the strike position.')
        elif d and d[0] == 'hit' and d[2] and d[3]['modsim'] == 112:
            extra = esc('Plays as a rim click.')
        gm_rows.append([str(n), pitch(n), esc(gm_names[n]), sound(d), extra])
    gm_hits = [n for n in range(128) if dest('gm', n) and dest('gm', n)[0] == 'hit' and dest('gm', n)[2]]
    passthru = [n for n in gm_hits if n not in gm_names and dest('gm', n)[1] == n]
    dropped_gm = [n for n in range(128) if dest('gm', n) is None]
    other_gm = [n for n in range(128) if dest('gm', n) and dest('gm', n)[0] == 'hit' and not dest('gm', n)[2]]
    below = [n for n in dropped_gm if n < 27]
    N.append('        <h3 id="notes-gm">General MIDI layout</h3>\n')
    other_pass = [n for n in other_gm if n not in gm_names]
    N.append('        <p class="ref-section-note">GM notes %s are read as listed. Notes %s are passed straight through as the EX note with the same number. Notes %s pass through to EX notes that belong to other player modes, which are not part of Version 1.0. Notes %s are ignored.</p>\n'
             % (esc(ranges([n for n in gm_names])), esc(ranges(passthru)), esc(ranges(other_pass)), esc(ranges(dropped_gm))))
    N.append(table(['Note', 'Pitch', 'GM name', 'Plays (EX sound)', 'Remark'], gm_rows))
    # EX table
    ex_pairs = []
    for n in sorted(ex_rows):
        r = ex_rows[n]
        if not r['drums']:
            continue
        g = ex_to_gm[n]
        gtxt = ('%d, %s' % (g, esc(gm_names.get(g, 'GM note'))) if g else '<span class="ref-na">None</span>')
        ex_pairs.append([str(n), pitch(n), esc(r['label']).replace('\u2014', '&mdash;'), gtxt])
    other_ex = sorted(n for n, r in ex_rows.items() if not r['drums'])
    N.append('        <h3 id="notes-ex">EX layout</h3>\n        <p class="ref-section-note">In the EX layout every note plays the EX sound with its own number. The last column is the GM note a MIDI file export writes for it when you choose GM (see MIDI file export). Notes %s belong to other player modes, are not part of Version 1.0 and are left out.</p>\n'
             % esc(ranges(other_ex)))
    N.append(table(['Note', 'Pitch', 'EX sound', 'Written as GM on export'], ex_pairs))
    # key switches
    ksr = []
    ks_notes = sorted({n for lay in ('ex', 'ekit', 'gm') for n in range(128)
                       if dest(lay, n) and dest(lay, n)[0] == 'ks'})
    for n in ks_notes:
        d = {lay: dest(lay, n) for lay in ('gm', 'ex', 'ekit')}
        idx = next(v[1] for v in d.values() if v and v[0] == 'ks')
        ksr.append([str(n), pitch(n), 'Position %d' % (idx + 1)]
                   + ['Key switch' if d[l] and d[l][0] == 'ks' else '<span class="ref-na">%s</span>' % ('Plays a drum' if d[l] else 'Ignored')
                      for l in ('ex', 'ekit', 'gm')])
    N.append('        <h3 id="notes-ks">Hi-hat key switches</h3>\n        <p class="ref-section-note">A key switch sounds nothing itself. It sets the hi-hat position for the next hi-hat that player plays, and only on the players set to that channel. The GM layout has no key switches.</p>\n')
    N.append(table(['Note', 'Pitch', 'Sets', 'EX layout', 'E-Kit layout', 'GM layout'], ksr))
    # E-Kit differences
    ek_rows = []
    same = 0
    for n in range(128):
        de, dg = dest('ekit', n), dest('gm', n)
        if de is None and dg is None:
            continue
        if de and dg and sound_plain(de) == sound_plain(dg):
            same += 1
            continue
        if de and de[0] == 'ks':
            continue
        ek_rows.append([str(n), pitch(n), sound(de), sound(dg)])
    N.append('        <h3 id="notes-ekit">E-Kit layout</h3>\n        <p class="ref-section-note">E-Kit reads every note as GM does, apart from the notes below. %d notes read exactly as they do in the GM layout. The hi-hat key switches in the table above also apply.</p>\n' % same)
    N.append(table(['Note', 'Pitch', 'E-Kit plays', 'GM layout plays'], ek_rows))
    B.append('\n'.join(N))
    # ---- QuickPick notes
    B.append('''        <h2 id="quickpick-notes">QuickPick notes</h2>
        <p>On the QuickPick channel (channel %d by default), a note-on can pick a QuickPick beat or a player preset, press Fill, or switch between Snare and Side Stick at any time. These notes never reach the drum engine.</p>
%s''' % (qch, table(['Notes', 'Pitches', 'What they do'], [
        ['%d to %d' % (qb, qb + qs - 1), '%s to %s' % (pitch(qb), pitch(qb + qs - 1)), 'Choose QuickPick beat 1 to %d.' % qs],
        ['%d to %d' % (qp, qp + qs - 1), '%s to %s' % (pitch(qp), pitch(qp + qs - 1)), 'Choose player preset 1 to %d.' % qs],
        ['%d' % facts['qp_fill_note'], pitch(facts['qp_fill_note']), 'Press QuickPick&rsquo;s Fill: a fill now on every player that plays the beat, never a drum solo.'],
        ['%d' % facts['qp_sidestick_note'], pitch(facts['qp_sidestick_note']), 'Switch QuickPick between Snare and Side Stick, as its Snare / Side Stick button does.']])))
    # ---- CCs
    def cc_rows(table_name):
        rows = []
        for c in data['ccs']:
            if c['table'] != table_name:
                continue
            rows.append(['<code>%d</code>' % cc[c['const']], esc(c['name']), esc(c['values'].replace('-', '\u2013')), esc(c['text'])])
        return rows
    for c in data['ccs']:
        if c['table'] not in ('player', 'control', 'program'):
            problems.append('unknown CC table %s' % c['table'])
    prow = cc_rows('player')
    blk = ['<code>%d</code> to <code>%d</code>' % (blk0, blk0 + blkN - 1), 'Block jump', 'press',
           esc('Jumps the whole song to block 1 to %d. The jump is queued to the end of the block that is playing, or happens at once from a stop. Read on the Program Change channel or on any player\'s channel, and only in the Looper Bank Select format (below). A press that arrives on any other channel is ignored.' % blkN)]
    cc_html = []
    cc_html.append('''        <h2 id="cc">Control changes (CCs)</h2>
        <p>CC numbers mean different things on different channels, so the same number appears in more than one table. For example CC %d is a player's MIDI out switch on a player's channel and the tempo on the control channel.</p>
        <h3 id="cc-player">On a player's own channel</h3>
        <p class="ref-section-note">These act on that player alone (every player set to that channel).</p>
%s
        <h3 id="cc-control">On the control channel (channel %d by default)</h3>
        <p class="ref-section-note">These act on the whole app. Any mixer fader you have learned arrives here too.</p>
%s
        <h3 id="cc-program">On the Program Change channel (channel %d by default)</h3>
%s
        <h3 id="cc-trigger">Trigger CCs: Fill, Lift and block jumps</h3>
        <p>These act on a <strong>press</strong>, once per physical press: a value of %d or more after a value below %d on that channel, or the same value again after a %d ms quiet gap from a source that has never sent below %d. A footswitch that sends 127 then 0, or that resends 127 while held, acts once.</p>
''' % (cc['MIDI_OUT_ENABLE'], table(['CC', 'Name', 'Values', 'What it does'], prow), cch,
       table(['CC', 'Name', 'Values', 'What it does'], cc_rows('control')), pch,
       table(['CC', 'Name', 'Values', 'What it does'], cc_rows('program') + [blk]), press, rel, gap, press))
    B.append(''.join(cc_html))
    B.append('''        <p class="ref-section-note">CC numbers not listed above do nothing to the drums, though you can learn them to a mixer fader. The numbers the mixer's MIDI Learn refuses, because the control channel already uses them, are %s.</p>
''' % esc(reserved_text))
    # ---- program change
    B.append('''        <h2 id="program-change">Program Change and Bank Select</h2>
        <ul class="features">
          <li><strong>Which channel</strong>Program Change and Bank Select are read on the Program Change channel (channel %d by default, or Omni for any channel). A Program Change on any other channel is ignored.</li>
          <li><strong>What it does</strong>A Program Change recalls the song in that slot, 0 to 99, in the current bank. The song is loaded in the background and applied at the next bar line (the default recall mode).</li>
          <li><strong>Bank Select</strong>Send Bank Select before the Program Change to name a bank (0 to %d). A Bank Select is used by the next Program Change and then forgotten. A bank number out of range is ignored rather than clamped, so the app stays where it is.</li>
          <li><strong>Without a Bank Select</strong>A Program Change with no Bank Select uses the <em>MIDI bank</em>: the bank of the last song you loaded yourself, or the last Bank Select. Opening a QuickPick preset with Full App does not move the MIDI bank.</li>
          <li><strong>Bank Select format</strong>Two formats, set in App Settings. <strong>Looper</strong> (the default) matches looper pedals: CC 0 carries the bank number, or CC 0 = 127 with the bank in CC 32, or CC 32 alone. <strong>Standard</strong> reads the MIDI standard's 14-bit bank: CC 0 as the high 7 bits and CC 32 as the low 7 bits. Block-jump CCs %d to %d work only in the Looper format, because the MIDI standard keeps CC %d for RPN.</li>
          <li><strong>QuickPick presets</strong>Bank Select %d is QuickPick&rsquo;s own bank. Send it before a Program Change to call up a QuickPick preset; the program number is (beat &minus; 1) &times; %d + (sound &minus; 1), counting beat and sound from 1.</li>
          <li><strong>Settings</strong>Accepting Program Changes is on by default. &ldquo;Ignore Program Changes while playing&rdquo; is %s by default, which drops every Program Change (and the OSC song-change addresses) while the transport plays, so a stray message cannot swap the song mid-set. The recall mode defaults to the next bar line.</li>
          <li><strong>What the app shows</strong>App Settings shows the last Program Change the app heard, with its channel, program and bank, and whether it was used.</li>
        </ul>
''' % (pch, facts['bank_count'] - 1, blk0, blk0 + blkN - 1, blk0, bank, qs,
       'on' if facts['ignore_pc_playing'] else 'off'))
    # ---- learn
    B.append('''        <h2 id="learn">MIDI Learn for mixer faders</h2>
        <ul class="features">
          <li><strong>What can be learned</strong>Every fader in the mixer can be given a CC: each instrument strip, each effect return, each player's bus, the master fader and the master trim knob. Strips can also be learned in groups, such as all toms.</li>
          <li><strong>How</strong>Use the mixer's MIDI Learn to choose a fader, then move a control on your controller. The fader follows that CC from then on. A fader has at most one CC, and several faders may share one.</li>
          <li><strong>Which channel</strong>Learned faders listen on the control channel (channel %d by default).</li>
          <li><strong>Numbers Learn refuses</strong>The control channel already uses %s, so Learn will not assign them. Every other number is free.</li>
          <li><strong>Player faders</strong>You do not need Learn for a player's own fader: CC %d on a player's channel moves it.</li>
          <li><strong>QuickPick</strong>QuickPick has its own MIDI Learn mode for its buttons (press <kbd class="kb">&#8984;</kbd><kbd class="kb">&#8679;</kbd><kbd class="kb">M</kbd> in Song view). Delete clears the selected button's control and Esc ends Learn.</li>
        </ul>
''' % (cch, esc(reserved_text), cc['VOLUME']))
    # ---- clock
    B.append('''        <h2 id="clock">MIDI Clock and Song Position</h2>
        <h3 id="clock-in">MIDI Clock In</h3>
        <ul class="features">
          <li><strong>Choosing it</strong>Choose MIDI Clock In as the sync source (the Clock Source choice). Transport messages are acted on only in this mode.</li>
          <li><strong>Tempo</strong>The tempo follows the incoming clock, 24 clocks per quarter note.</li>
          <li><strong>Start, Continue, Stop</strong>Start starts the song from a stop. Continue resumes from the current position. Stop stops.</li>
          <li><strong>Song Position Pointer</strong>Song Position Pointer moves the playhead to the master's position. It counts sixteenth notes, so four SPP counts are one quarter note. A master that counts bars past the end of the song wraps around into the song's length, keeping the position inside the bar.</li>
        </ul>
        <h3 id="clock-out">MIDI Clock Out</h3>
        <ul class="features">
          <li><strong>Choosing it</strong>Choose MIDI Clock Out as the sync source and Larry Seyer Drums drives the clock, so a drum machine, sequencer or looper downstream can follow it.</li>
          <li><strong>Ticks</strong>24 clocks per quarter note while the song plays.</li>
          <li><strong>Start or Continue</strong>Playing from the top of the song sends Start. Playing from anywhere else sends Song Position Pointer first, naming the sixteenth note the follower should join on (%d clocks each, up to %d sixteenths), and then Continue, so a follower does not jump back to its own top. Stopping sends Stop.</li>
          <li><strong>Out trim</strong>A sync offset in milliseconds delays or advances the clock, so the other device can be lined up by ear. Playing sounds at once; only the clock byte timing moves.</li>
        </ul>
''' % (tps, facts['spp_max']))
    # ---- MIDI out
    B.append('''        <h2 id="midi-out">MIDI out</h2>
        <ul class="features">
          <li><strong>What is sent</strong>Larry Seyer Drums can send its players' notes to another instrument or app. Each player sends on its own channel, using the EX note numbers in the table above, and the player's MIDI out switch (CC %d on its channel) turns it on or off. MIDI Clock Out sends clock, Start, Continue, Stop and Song Position Pointer as above.</li>
          <li><strong>Note lengths</strong>Every note-on gets exactly one note-off, a sixteenth note later at the current tempo. A key struck again while it is still held first ends the held note, and two strikes of one drum less than 10 ms apart count as one note.</li>
          <li><strong>Where it goes</strong>Standalone on a Mac, iPad or iPhone, the output goes to the MIDI output you choose in the app's audio and MIDI settings, and to the <code>Larry Seyer Drums OUT</code> virtual port. In a host, the host routes it.</li>
        </ul>
''' % cc['MIDI_OUT_ENABLE'])
    # ---- export
    B.append('''        <h2 id="export">MIDI file export</h2>
        <ul class="features">
          <li><strong>What it writes</strong>Export Song MIDI writes the song as a Format 1 Standard MIDI File: one track for each player, named Player 1 and so on, on that player's channel, with the song's tempo and meter.</li>
          <li><strong>EX or GM</strong>Choose how notes are written. <strong>EX</strong> writes Larry Seyer Drums' own note numbers, so the notes come back as the same drums when read in the EX layout. <strong>GM</strong> is a translation: each EX sound becomes the closest General MIDI drum note (the last column of the EX table above). Several EX sounds can share one GM note, so a GM file cannot return every articulation, and some toms land on the closest GM tom.</li>
        </ul>
''')
    intro = ('        <p class="mb-md">The complete MIDI implementation of Larry Seyer Drums, The Drum DAW: channels, the control channel, Program Change and Bank Select, '
             'QuickPick notes, the GM, EX and E-Kit note maps, every control change, mixer MIDI Learn, MIDI Clock and Song Position Pointer, MIDI out and MIDI file export. '
             '<a href="larry-seyer-drums.html">Back to Larry Seyer Drums</a>, or see the <a href="larry-seyer-drums-keyboard-shortcuts.html">keyboard shortcuts reference</a> and the <a href="larry-seyer-drums-osc.html">OSC reference</a>.</p>')
    comment = ('  This page is generated from the MIDI code of the Larry Seyer Drums app source at app commit %s (%s):\n'
               '  midi/MidiCCMap.h, state/SystemSettings.h, record/LiveNote.h, library/GmToEx.h, library/ExToGm.h,\n'
               '  library/EXMIDIRowMap.h, quickpick/QuickPickCatalog.h, quickpick/QuickPickPairs.h and PluginProcessor.cpp.'
               % (app.sha[:12], app.date))
    html_ = page(MIDI_FILE, 'Larry Seyer Drums MIDI Reference',
                 'The complete MIDI implementation of Larry Seyer Drums, The Drum DAW by Larry Seyer: channels, note maps, control changes, Program Change, MIDI Learn, MIDI Clock and export.',
                 'Every MIDI channel, note, control change and message Larry Seyer Drums understands, with a short description of each.',
                 comment, 'Larry Seyer Drums MIDI Reference', intro, '\n'.join(B), toc)
    stats = {
        'gm_listed': len(gm_names), 'gm_sounding_notes': len(gm_hits), 'gm_passthrough': ranges(passthru),
        'gm_other_mode': other_gm, 'gm_ignored': ranges(dropped_gm),
        'ex_rows_drums': len(ex_pairs), 'ex_other_mode': other_ex, 'ex_key_switches': ks_notes,
        'ekit_differences': len(ek_rows), 'ekit_same_as_gm': same,
        'ekit_sounding_notes': sum(1 for n in range(128) if dest('ekit', n) and dest('ekit', n)[0] == 'hit' and dest('ekit', n)[2]),
        'ccs_player': len([c for c in data['ccs'] if c['table'] == 'player']),
        'ccs_control': len([c for c in data['ccs'] if c['table'] == 'control']),
        'ccs_program': len([c for c in data['ccs'] if c['table'] == 'program']) + 1,
        'ccs_withheld': sorted(data['withheld']),
    }
    return html_, stats


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--app', default=DEFAULT_APP, help='path of the app git repo (read-only)')
    ap.add_argument('--ref', default='HEAD', help='git ref of the app to read (default HEAD)')
    ap.add_argument('--check', action='store_true', help='report only; do not write the pages')
    a = ap.parse_args()
    problems = []
    app = AppSource(os.path.expanduser(a.app), a.ref)
    try:
        keys = app.run_dumper('dump_keys.cpp', ['src/seyer-plugin/keys'])
        maps = app.run_dumper('dump_note_maps.cpp', ['src/seyer-core/include'])
        facts = read_facts(app)
        keys_html, kstats = build_keys(app, keys, problems)
        midi_html, mstats = build_midi(app, facts, maps, problems)
    finally:
        app.close()
    # The OSC page's banned list also hashes the Apple device names; these two pages are asked to
    # say iPad and iPhone (the keyboards they cover), so those two are allowed and nothing else.
    hashes = set(json.load(open(OSC_JSON, encoding='utf-8')).get('banned_hashes', [])) - {h16('ipad'), h16('iphone')}
    for name, full in ((KEYS_FILE, keys_html), (MIDI_FILE, midi_html)):
        visible = re.sub(r'<[^>]+>', ' ', full[full.index('<body>'):])
        bad = banned_terms(visible, hashes)
        if bad:
            problems.append('BANNED WORD %s in %s' % (bad, name))
        if PRICE.search(visible):
            problems.append('PRICE in %s' % name)
        if "'" in re.sub(r'<[^>]+>', '', full[full.index('<main>'):full.index('</main>')]):
            problems.append('STRAIGHT APOSTROPHE in %s' % name)
        if re.search(r'\botto\b', full, re.I):
            problems.append('OTTO in %s' % name)
    for p in problems:
        print(p, file=sys.stderr)
    print('app commit %s (%s)' % (app.sha, app.date), file=sys.stderr)
    print(json.dumps({'keys': kstats, 'midi': mstats}, indent=1, default=str), file=sys.stderr)
    print('%d problems' % len(problems), file=sys.stderr)
    if problems:
        sys.exit(1)
    if not a.check:
        for name, full in ((KEYS_FILE, keys_html), (MIDI_FILE, midi_html)):
            with open(os.path.join(PROJ, name), 'w', encoding='utf-8') as f:
                f.write(full)
            print('wrote pages/projects/%s' % name, file=sys.stderr)


if __name__ == '__main__':
    main()
