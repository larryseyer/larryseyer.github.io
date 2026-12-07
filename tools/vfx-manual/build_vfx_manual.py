#!/usr/bin/env python3
"""Build the Larry Seyer Video Effects online manual (pack 1.1.8) from Markdown.

    python3 tools/vfx-manual/build_vfx_manual.py            # write the pages
    python3 tools/vfx-manual/build_vfx_manual.py --check    # build in memory, run every check, write nothing
    python3 tools/vfx-manual/build_vfx_manual.py --strict   # write, but exit 1 on any warning

Source: tools/vfx-manual/content/ (21 chapter files, images.md, images/multicam-window-line-up.jpg).
Output: pages/projects/larry-seyer-video-effects-manual/ (pages, search-index.json, manual.css,
manual.js, vfx-manual.js, images/) and the manual's entries in sitemap.xml.

The Markdown converter, page shell, sidebar and search index come from tools/manual/build_manual.py
(the Drums manual), so both manuals share one look. The text is converted as written; only HTML
conventions are applied (&rsquo; apostrophes, figures with width/height, lazy images).
The 60 gallery images are not copied: pages point at /images/projects/larry-seyer-video-effects-shots/.
Nothing is ever pushed by this script.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import struct
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'manual'))
import build_manual as bm  # noqa: E402  (the Drums manual builder: converter and page shell)

SRC = os.path.join(HERE, 'content')
OUT = os.path.join(REPO, 'pages', 'projects', 'larry-seyer-video-effects-manual')
SHOTS_DIR = os.path.join(REPO, 'images', 'projects', 'larry-seyer-video-effects-shots')
SHOTS_URL = '../../../images/projects/larry-seyer-video-effects-shots/'
GALLERY_MANIFEST = os.path.join(REPO, 'tools', 'vfx-gallery', 'manifest.json')
SITEMAP = os.path.join(REPO, 'sitemap.xml')
BASE_URL = bm.SITE + '/pages/projects/larry-seyer-video-effects-manual'
PRODUCT_PAGE = '../larry-seyer-video-effects.html'
OG_IMAGE = bm.SITE + '/images/projects/larry-seyer-video-effects-title.webp'
SITEMAP_LASTMOD = '2026-12-06'
EXPECTED_CHAPTERS = 20

# Names that are not the pack's own. REAPER, ReaPack and ReaImGui are expected on the VFX pages.
# These are reported (never changed) so the owner can see them.
FLAG_NAMES = ['Apple', 'macOS', 'Windows', 'Linux', 'iPhone', 'iPad', 'YouTube', 'GitHub', 'Lua', 'MIT License',
              'VHS', 'Cinemascope', 'Final Cut', 'Premiere', 'DaVinci', 'Adobe', 'Ableton', 'Cockos', 'Google',
              'OpenAI', 'ChatGPT', 'Claude', 'Anthropic', 'Instagram', 'TikTok', 'Facebook']
OTTO = re.compile(r'\botto\b', re.I)
LOCAL_IMAGES = {'multicam-window-line-up.jpg'}


def esc(s: str) -> str:
    """HTML-escape text; apostrophes become &rsquo; (site style)."""
    return html.escape(html.unescape(s), quote=True).replace('&#x27;', '&rsquo;').replace("'", '&rsquo;')


# ---------- source ----------

def read_source(warnings: list):
    index, chapters = None, []
    for name in sorted(os.listdir(SRC)):
        m = re.match(r'^(\d+)-(.+)\.md$', name)
        if not m:
            continue
        raw = open(os.path.join(SRC, name), encoding='utf-8-sig').read().replace('\r\n', '\n')
        meta, body = bm.parse_front_matter(raw)
        _, body = bm.extract_leading_h1(body)
        title, desc = meta.get('title', '').strip(), meta.get('description', '').strip()
        if not title or not desc:
            warnings.append('%s: front matter needs title and description' % name)
        if meta.get('slug') != (name[:-3] if int(m.group(1)) else 'index'):
            warnings.append('%s: front matter slug %r does not match the file name' % (name, meta.get('slug')))
        num, slug = int(m.group(1)), m.group(2)
        if num == 0:
            index = bm.Chapter(0, 'index', name, os.path.join(SRC, name), title, desc, False, body, 'index.html')
        else:
            chapters.append(bm.Chapter(num, slug, name, os.path.join(SRC, name), title, desc, False, body, slug + '.html'))
    chapters.sort(key=lambda c: c.number)
    if not index:
        raise SystemExit('00-index.md is missing')
    if [c.number for c in chapters] != list(range(1, EXPECTED_CHAPTERS + 1)):
        warnings.append('expected chapters 1 to %d, found %s' % (EXPECTED_CHAPTERS, [c.number for c in chapters]))
    return index, chapters


IMG_PAIR = re.compile(r'^!\[([^\]]*)\]\((images/[^)\s]+)\)\n\*(.+)\*[ \t]*$', re.M)
CONTENTS_ITEM = re.compile(r'^(\d+)\.\s+\*\*\[(.+?)\]\((.+?)\)\*\*[ \t]*$')


def prepare_markdown(ch, warnings: list):
    """Turn each image line plus its italic caption line into a titled image, and
    lift the index's Contents list out so it can be drawn as the numbered TOC."""
    body = bm.strip_comments(ch.body_md).strip('\n')
    uses = [(m.group(2).split('/', 1)[1], m.group(1), m.group(3)) for m in IMG_PAIR.finditer(body)]
    n_img = len(re.findall(r'^!\[', body, re.M))
    if n_img != len(uses):
        warnings.append('%s: %d image line(s) have no caption line under them' % (ch.filename, n_img - len(uses)))
    body = IMG_PAIR.sub(lambda m: '![%s](%s "%s")' % (m.group(1), m.group(2), m.group(3).replace('"', "'")), body)
    items = []
    if ch.number == 0:
        lines = body.split('\n')
        start = next((i for i, l in enumerate(lines) if CONTENTS_ITEM.match(l)), None)
        if start is None:
            warnings.append('index: no numbered Contents list found')
        else:
            i = start
            while i < len(lines):
                m = CONTENTS_ITEM.match(lines[i])
                if not m:
                    break
                desc = lines[i + 1].strip() if i + 1 < len(lines) else ''
                items.append((int(m.group(1)), m.group(2), m.group(3), desc))
                i += 2
            lines[start:i] = ['{{contents-list}}']
            body = '\n'.join(lines)
    return body, uses, items


# ---------- images ----------

def jpeg_size(path):
    with open(path, 'rb') as f:
        data = f.read()
    i = 2
    while i < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack('>HH', data[i + 5:i + 9])
            return w, h
        i += 2 + struct.unpack('>H', data[i + 2:i + 4])[0]
    raise ValueError('no size in ' + path)


def load_dims(warnings: list) -> dict:
    dims = {}
    for im in json.load(open(GALLERY_MANIFEST, encoding='utf-8'))['images']:
        dims[im['file']] = (im['width'], im['height'])
    for name in LOCAL_IMAGES:
        p = os.path.join(SRC, 'images', name)
        if os.path.exists(p):
            dims[name] = jpeg_size(p)
        else:
            warnings.append('missing local image ' + name)
    return dims


FIG = re.compile(r'<p>(<figure><img src="images/([^"]+)" alt="([^"]*)" title="[^"]*"><figcaption>(.*?)</figcaption></figure>)</p>', re.S)


def finish_figures(html_text: str, dims: dict, warnings: list, src_name: str) -> str:
    def repl(m):
        fname, alt, cap = m.group(2), m.group(3), m.group(4)
        if fname not in dims:
            warnings.append('%s: no size known for image %s' % (src_name, fname))
            return m.group(0)
        if fname in LOCAL_IMAGES:
            url = 'images/' + fname
        else:
            url = SHOTS_URL + fname
            if not os.path.exists(os.path.join(SHOTS_DIR, fname)):
                warnings.append('%s: gallery image missing: %s' % (src_name, fname))
        w, h = dims[fname]
        return ('<figure><button type="button" class="vfx-zoom" aria-haspopup="dialog" data-full="%s">'
                '<img src="%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"></button>'
                '<figcaption>%s</figcaption></figure>' % (url, url, esc(alt), w, h, cap))
    return FIG.sub(repl, html_text)


# ---------- page pieces ----------

def page_head(title: str, description: str, canonical: str, is_index: bool) -> str:
    desc = re.sub(r'<[^>]+>', '', bm.typographic_title(description or title))
    full = bm.typographic_title(title)
    shown = full + (' - Larry Seyer' if 'Larry Seyer Video Effects' in html.unescape(full) else ' - Larry Seyer Video Effects')
    shown_plain = re.sub(r'<[^>]+>', '', shown)
    d = html.escape(html.unescape(desc), quote=True).replace('&#x27;', '&rsquo;')
    return f'''<!DOCTYPE html>
<html lang="en">
<!--
  GENERATED FILE. Do not edit by hand.
  Regenerate with: python3 tools/vfx-manual/build_vfx_manual.py
  Source Markdown lives in tools/vfx-manual/content/.
-->
<head>
  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-TS207FNV53"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-TS207FNV53');
  </script>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{d}">
  <meta property="og:title" content="{html.escape(shown_plain, quote=True)}">
  <meta property="og:description" content="{d}">
  <meta property="og:image" content="{OG_IMAGE}">
  <meta property="og:image:alt" content="Larry Seyer Video Effects title card">
  <meta property="og:url" content="{canonical}">
  <meta property="og:type" content="website">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:image" content="{OG_IMAGE}">
  <meta name="twitter:image:alt" content="Larry Seyer Video Effects title card">
  <title>{shown}</title>
  <link rel="canonical" href="{canonical}">
  <link rel="stylesheet" href="../../../css/style.css">
  <link rel="stylesheet" href="manual.css">
  <link rel="icon" type="image/x-icon" href="../../../favicon.ico">
  <link rel="apple-touch-icon" href="../../../apple-touch-icon.png">
</head>
'''


LIGHTBOX = '''    <div class="vfx-lb" id="vfx-lb" role="dialog" aria-modal="true" aria-label="Image viewer" hidden>
      <button type="button" class="vfx-lb__btn vfx-lb__close" aria-label="Close">&times;</button>
      <button type="button" class="vfx-lb__btn vfx-lb__prev" aria-label="Previous image">&lsaquo;</button>
      <figure class="vfx-lb__figure">
        <img class="vfx-lb__img" alt="">
        <figcaption class="vfx-lb__caption" aria-live="polite"></figcaption>
        <span class="vfx-lb__count"></span>
      </figure>
      <button type="button" class="vfx-lb__btn vfx-lb__next" aria-label="Next image">&rsaquo;</button>
    </div>
'''


def pager(chapters: list, cur) -> str:
    def link(ch, rel, label):
        return ('<a rel="%s" href="%s"><span class="manual-pager-dir">%s</span><span>%02d %s</span></a>'
                % (rel, ch.url, label, ch.number, bm.typographic_title(ch.title)))
    if cur.number == 0:
        return '<nav class="manual-pager" aria-label="Chapter">' + link(chapters[0], 'next', 'Next') + '</nav>'
    i = [c.number for c in chapters].index(cur.number)
    prev = link(chapters[i - 1], 'prev', 'Previous') if i > 0 else '<span class="manual-pager-gap"></span>'
    nxt = link(chapters[i + 1], 'next', 'Next') if i + 1 < len(chapters) else '<span class="manual-pager-gap"></span>'
    mid = ('<a class="manual-pager-index" href="index.html"><span class="manual-pager-dir">Index</span>'
           '<span>Contents</span></a>')
    return '<nav class="manual-pager manual-pager--three" aria-label="Chapter">' + prev + mid + nxt + '</nav>'


def contents_list(items, chapters, warnings) -> str:
    by_num = {c.number: c for c in chapters}
    out = []
    for num, title, href, desc in items:
        ch = by_num.get(num)
        if not ch or href != ch.filename:
            warnings.append('index Contents item %d does not match the chapter file %s' % (num, href))
            continue
        if title != ch.title:
            warnings.append('index Contents title for %d differs from the chapter title' % num)
        out.append('<li><a href="%s"><span class="manual-toc-num">%02d</span>%s</a><p>%s</p></li>'
                   % (ch.url, num, bm.typography_keep_entities(title), bm.typography_keep_entities(desc)))
    if [i[0] for i in items] != [c.number for c in chapters]:
        warnings.append('index Contents list does not list every chapter in order')
    return '<ol class="manual-index-list">\n' + '\n'.join(out) + '\n</ol>'


def index_article(index, chapters, body_html) -> str:
    return ('<p class="manual-back"><a href="%s">&larr; Back to Larry Seyer Video Effects</a></p>\n'
            '<p class="kicker">Larry Seyer Video Effects</p>\n<h1>%s</h1>\n'
            '<div class="manual-content">\n%s\n</div>\n%s\n'
            % (PRODUCT_PAGE, bm.typographic_title(index.title), body_html, pager(chapters, index)))


def chapter_article(ch, chapters) -> str:
    return ('<p class="manual-back"><a href="index.html">&larr; All chapters</a> &middot; '
            '<a href="%s">Larry Seyer Video Effects</a></p>\n'
            '<p class="kicker">Chapter %02d &middot; Larry Seyer Video Effects</p>\n<h1>%s</h1>\n'
            '<div class="manual-content">\n%s\n</div>\n%s\n'
            % (PRODUCT_PAGE, ch.number, bm.typographic_title(ch.title), ch.converted.html, pager(chapters, ch)))


def wrap_page(head, sidebar, article) -> str:
    page = bm.wrap_page(head, sidebar, article)
    page = page.replace('    </article>\n', '    </article>\n' + LIGHTBOX, 1)
    return page.replace('  <script src="manual.js"></script>\n',
                        '  <script src="manual.js"></script>\n  <script src="vfx-manual.js"></script>\n', 1)


# ---------- checks ----------

def check_links(pages: dict, warnings: list):
    ids = {name: set(re.findall(r'\sid="([^"]+)"', h)) for name, h in pages.items()}
    for name, h in pages.items():
        for href in re.findall(r'<a [^>]*?href="([^"]+)"', h):
            if href.startswith(('http', 'mailto:', '/', '../', '#')) and not href.startswith('#'):
                continue
            target, _, frag = href.partition('#')
            target = target or name
            if target not in pages:
                warnings.append('%s: link to a page that does not exist: %s' % (name, href))
            elif frag and frag not in ids[target]:
                warnings.append('%s: link to a missing anchor: %s' % (name, href))
            if not target.endswith('.html'):
                warnings.append('%s: non-html internal link: %s' % (name, href))
        for frag in re.findall(r'<a [^>]*?href="#([^"]+)"', h):
            if frag not in ids[name]:
                warnings.append('%s: link to a missing anchor on the same page: #%s' % (name, frag))


def check_images_md(all_uses: list, warnings: list, notes: list):
    """Every image use must appear in images.md for its chapter with the same alt text.
    A chapter may word a caption for its own context; the chapter text wins and the difference is noted."""
    rows = {}
    for line in open(os.path.join(SRC, 'images.md'), encoding='utf-8'):
        cells = [c.strip() for c in line.strip().strip('|').split(' | ')]
        if len(cells) == 4 and cells[0].endswith('.md') and cells[0][0].isdigit():
            rows.setdefault((cells[0], cells[1]), []).append((cells[2], cells[3]))
    uses = {}
    for chapter, fname, cap, alt in all_uses:
        uses.setdefault((chapter, fname), []).append((cap, alt))
    for key in sorted(set(rows) | set(uses)):
        mine, theirs = uses.get(key, []), rows.get(key, [])
        if len(mine) != len(theirs):
            warnings.append('images.md lists %d use(s) of %s in %s; the chapter has %d' % (len(theirs), key[1], key[0], len(mine)))
            continue
        for (cap, alt), (tcap, talt) in zip(sorted(mine), sorted(theirs)):
            if alt != talt:
                warnings.append('alt text differs from images.md: %s in %s' % (key[1], key[0]))
            if cap != tcap:
                notes.append('caption differs from images.md (chapter text used): %s in %s' % (key[1], key[0]))


def check_text(pages: dict, warnings: list, notes: list):
    found = {}
    for name, h in pages.items():
        body = re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->', '', h, flags=re.S)
        a, b = body.find('<article'), body.find('</article>')
        body = body[a:b] if a != -1 and b != -1 else body  # the manual text only, not the site header and footer
        text = html.unescape(re.sub(r'<[^>]+>', ' ', body))
        if OTTO.search(text):
            warnings.append('%s: contains the word OTTO' % name)
        outside_code = re.sub(r'<(pre|code)\b.*?</\1>', '', body, flags=re.S)
        for seg in re.findall(r'>([^<]+)<', outside_code):
            if "'" in seg and '&' not in seg.replace("'", ''):
                pass
            if "'" in seg:
                warnings.append('%s: straight apostrophe in text: %s' % (name, seg.strip()[:60]))
                break
        if re.search(r'[$€£]\s*\d', text):
            warnings.append('%s: price-like text' % name)
        for n in FLAG_NAMES:
            if re.search(r'(?<![A-Za-z])' + re.escape(n) + r'(?![A-Za-z])', text):
                found.setdefault(n, set()).add(name)
    for n, where in sorted(found.items()):
        notes.append('third-party name "%s" appears in %d page(s): %s' % (n, len(where), ', '.join(sorted(where))[:120]))


# ---------- sitemap ----------

def update_sitemap(index, chapters, check_only: bool, warnings: list):
    xml = open(SITEMAP, encoding='utf-8').read()
    base = BASE_URL + '/'
    entries = [(base + 'index.html', '0.7')] + [(base + c.url, '0.6') for c in chapters]
    block = ''.join('  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <priority>%s</priority>\n  </url>\n'
                    % (loc, SITEMAP_LASTMOD, pr) for loc, pr in entries)
    pat = re.compile(r'(?:  <url>\n    <loc>' + re.escape(base) + r'[^<]*</loc>\n.*?  </url>\n)+', re.S)
    if pat.search(xml):
        new = pat.sub(lambda m: block, xml, count=1)
    else:
        anchor = '    <loc>https://larryseyer.com/pages/projects/larry-seyer-video-effects.html</loc>'
        i = xml.index(anchor)
        j = xml.index('  </url>\n', i) + len('  </url>\n')
        new = xml[:j] + block + xml[j:]
    if new != xml and not check_only:
        open(SITEMAP, 'w', encoding='utf-8').write(new)
    return new != xml


# ---------- assets ----------

def write_assets(check_only: bool):
    if check_only:
        return
    os.makedirs(os.path.join(OUT, 'images'), exist_ok=True)
    shutil.copy2(os.path.join(bm.HERE, 'manual.js'), os.path.join(OUT, 'manual.js'))
    css = open(os.path.join(bm.HERE, 'manual.css'), encoding='utf-8').read()
    extra = open(os.path.join(HERE, 'vfx-manual.css'), encoding='utf-8').read()
    open(os.path.join(OUT, 'manual.css'), 'w', encoding='utf-8').write(
        css.rstrip('\n') + '\n\n/* ---- Video Effects manual additions (tools/vfx-manual/vfx-manual.css) ---- */\n' + extra)
    shutil.copy2(os.path.join(HERE, 'vfx-manual.js'), os.path.join(OUT, 'vfx-manual.js'))
    for name in LOCAL_IMAGES:
        shutil.copy2(os.path.join(SRC, 'images', name), os.path.join(OUT, 'images', name))


def main() -> int:
    ap = argparse.ArgumentParser(description='Build the Larry Seyer Video Effects manual.')
    ap.add_argument('--check', action='store_true', help='build in memory and run all checks; write nothing')
    ap.add_argument('--strict', action='store_true', help='exit 1 on any warning')
    args = ap.parse_args()
    warnings, notes = [], []

    index, chapters = read_source(warnings)
    dims = load_dims(warnings)
    mapping = bm.slugs_map(index, chapters)
    all_uses, contents = [], []
    for ch in [index] + chapters:
        body, uses, items = prepare_markdown(ch, warnings)
        all_uses += [(ch.filename, f, c, a) for f, a, c in uses]  # images.md column order: chapter, file, caption, alt
        if ch.number == 0:
            contents = items
        ch.converted = bm.convert_markdown(body, mapping, ch.filename)
        warnings.extend(ch.converted.warnings)
        ch.converted.html = finish_figures(ch.converted.html, dims, warnings, ch.filename)
        if ch.number == 0:
            ch.converted.html = ch.converted.html.replace('<p>{{contents-list}}</p>', contents_list(contents, chapters, warnings))
        ch.summary = ch.summary  # description is already stored as the summary
    check_images_md(all_uses, warnings, notes)

    pages = {}
    for ch in [index] + chapters:
        sidebar = bm.sidebar_html(index, chapters, ch, show_sections=True)
        article = index_article(index, chapters, ch.converted.html) if ch.number == 0 else chapter_article(ch, chapters)
        head = page_head(ch.title, ch.summary, BASE_URL + '/' + ch.url, ch.number == 0)
        pages[ch.url] = wrap_page(head, sidebar, article)
    check_links(pages, warnings)
    check_text(pages, warnings, notes)
    search = bm.build_search_index(index, chapters)

    if not args.check:
        os.makedirs(OUT, exist_ok=True)
        for name, h in pages.items():
            open(os.path.join(OUT, name), 'w', encoding='utf-8').write(h)
        with open(os.path.join(OUT, 'search-index.json'), 'w', encoding='utf-8') as f:
            json.dump(search, f, indent=2, ensure_ascii=False)
            f.write('\n')
    write_assets(args.check)
    sm_changed = update_sitemap(index, chapters, args.check, warnings)

    for w in warnings:
        print('WARNING: ' + w, file=sys.stderr)
    for n in notes:
        print('NOTE: ' + n, file=sys.stderr)
    print('%s: %d pages (index + %d chapters), %d figures, %d warnings, sitemap %s'
          % ('check' if args.check else 'built', len(pages), len(chapters), len(all_uses), len(warnings),
             'would change' if (sm_changed and args.check) else ('updated' if sm_changed else 'unchanged')), file=sys.stderr)
    return 1 if (warnings and args.strict) else 0


if __name__ == '__main__':
    sys.exit(main())
