#!/usr/bin/env python3
"""Rebuild the Screenshots section of pages/projects/larry-seyer-video-effects.html
from tools/vfx-gallery/manifest.json (images live in images/projects/larry-seyer-video-effects-shots/).

Only the text between '<!-- Screenshots Section -->' and '<!-- Tutorials Section -->' is replaced.
Run from the repo root:  python3 tools/vfx-gallery/build_gallery.py [--check]
"""
import html, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PAGE = os.path.join(ROOT, 'pages/projects/larry-seyer-video-effects.html')
MANIFEST = os.path.join(ROOT, 'tools/vfx-gallery/manifest.json')
IMG_DIR = os.path.join(ROOT, 'images/projects/larry-seyer-video-effects-shots')
IMG_URL = '../../images/projects/larry-seyer-video-effects-shots/'
START, END = '<!-- Screenshots Section -->', '<!-- Tutorials Section -->'

HERO_ORDER_EXPECTED = ['Multicam Switcher', 'Color Grade', 'Isolate Color', 'Shape Wipe', 'Title & Subtitle', 'Callout']
GROUP_ORDER_EXPECTED = ['Transform', 'Color', 'Look', 'Transition', 'Title', 'Tutorial', 'Compose', 'Time']
BANNED = re.compile(r'\botto\b|reaper|cockos|ableton|logic pro|pro tools|premiere|final cut|davinci|adobe', re.I)


def esc(s):
    """HTML-escape text and use &rsquo; for apostrophes (site style)."""
    return html.escape(s, quote=True).replace('&#x27;', '&rsquo;').replace("'", '&rsquo;')


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


CSS = """
      /* Video Effects screenshot gallery. Grid, caption and heading styles follow the Larry Seyer Drums page gallery. */
      .vfx-gallery h3 { margin-top: var(--space-lg, 2.5rem); }
      .vfx-gallery h3:first-of-type { margin-top: 0; }
      .vfx-gallery h3[id] { scroll-margin-top: 5rem; }
      .shot-gallery__intro { color: var(--color-text-secondary); margin: .3rem 0 1rem; }
      .vfx-jump { display: flex; flex-wrap: wrap; gap: .5rem; margin: 1.4rem 0 var(--space-md, 2rem); padding: 0; list-style: none; }
      .vfx-jump a { display: inline-block; font-family: var(--font-mono); font-size: .62rem; letter-spacing: .16em; text-transform: uppercase; color: var(--color-text-secondary); border: 1px solid var(--color-border); border-radius: var(--radius); padding: .42rem .7rem; transition: color var(--transition), border-color var(--transition); }
      .vfx-jump a:hover, .vfx-jump a:focus-visible { color: var(--color-accent); border-color: var(--color-accent); }
      .shot-grid { display: grid; gap: 1.2rem; align-items: start; grid-template-columns: repeat(auto-fill, minmax(min(100%, 300px), 1fr)); }
      .vfx-hero-grid { grid-template-columns: repeat(auto-fill, minmax(min(100%, 320px), 1fr)); gap: 1.4rem; }
      .shot { margin: 0; }
      .shot__link { display: block; width: 100%; margin: 0; padding: 0; border: 0; background: none; cursor: zoom-in; font: inherit; color: inherit; text-align: left; }
      .shot__img { display: block; width: 100%; height: auto; border: 1px solid var(--color-border); border-radius: var(--radius); background: #0d0f12; transition: border-color var(--transition); }
      .vfx-hero-grid .shot__img { border-top: 3px solid var(--color-accent); }
      .shot__link:hover .shot__img, .shot__link:focus-visible .shot__img { border-color: var(--color-accent); }
      .shot figcaption { font-family: var(--font-mono); font-size: 0.62rem; letter-spacing: 0.16em; text-transform: uppercase; color: var(--color-text-secondary); margin-top: 0.6rem; line-height: 1.5; }

      /* Lightbox (moved to the end of body by the script below) */
      .vfx-lb { position: fixed; inset: 0; z-index: 2000; display: flex; align-items: center; justify-content: center; background: rgba(8, 9, 11, .94); padding: 3.2rem 4rem; }
      .vfx-lb[hidden] { display: none; }
      .vfx-lb__figure { margin: 0; max-width: 100%; max-height: 100%; display: flex; flex-direction: column; align-items: center; gap: .8rem; }
      .vfx-lb__img { display: block; max-width: 100%; max-height: calc(100vh - 11rem); max-height: calc(100dvh - 11rem); width: auto; height: auto; border: 1px solid var(--color-border-lit, #4a5058); border-radius: var(--radius); background: #0d0f12; }
      .vfx-lb__caption { font-family: var(--font-mono); font-size: .7rem; letter-spacing: .12em; text-transform: uppercase; color: var(--color-text); text-align: center; line-height: 1.5; max-width: 60rem; }
      .vfx-lb__count { font-family: var(--font-mono); font-size: .62rem; letter-spacing: .2em; color: var(--color-text-secondary); }
      .vfx-lb__btn { position: absolute; display: flex; align-items: center; justify-content: center; width: 2.8rem; height: 2.8rem; padding: 0; font: inherit; font-size: 1.5rem; line-height: 1; color: var(--color-text); background: var(--color-surface, #1a1d22); border: 1px solid var(--color-border-lit, #4a5058); border-radius: var(--radius); cursor: pointer; transition: color var(--transition), border-color var(--transition); }
      .vfx-lb__btn:hover, .vfx-lb__btn:focus-visible { color: var(--color-accent); border-color: var(--color-accent); }
      .vfx-lb__close { top: .8rem; right: .8rem; }
      .vfx-lb__prev { left: .8rem; top: 50%; transform: translateY(-50%); }
      .vfx-lb__next { right: .8rem; top: 50%; transform: translateY(-50%); }
      html.vfx-lb-open { overflow: hidden; }
      @media (max-width: 640px) {
        .vfx-lb { padding: 3.4rem .6rem 4.6rem; }
        .vfx-lb__prev, .vfx-lb__next { top: auto; bottom: .8rem; transform: none; }
        .vfx-lb__prev { left: calc(50% - 3.4rem); }
        .vfx-lb__next { right: calc(50% - 3.4rem); }
        .vfx-lb__img { max-height: calc(100vh - 14rem); max-height: calc(100dvh - 14rem); }
      }
"""

JS = """
      (function () {
        var root = document.getElementById('screenshots');
        if (!root) return;
        var lb = document.getElementById('vfx-lb');
        document.body.appendChild(lb);
        var img = lb.querySelector('.vfx-lb__img'), cap = lb.querySelector('.vfx-lb__caption'), cnt = lb.querySelector('.vfx-lb__count');
        var closeBtn = lb.querySelector('.vfx-lb__close'), prevBtn = lb.querySelector('.vfx-lb__prev'), nextBtn = lb.querySelector('.vfx-lb__next');
        var sets = {};
        Array.prototype.forEach.call(root.querySelectorAll('.shot__link'), function (b) {
          var s = b.getAttribute('data-set');
          (sets[s] = sets[s] || []).push(b);
          b.addEventListener('click', function () { open(s, sets[s].indexOf(b)); });
        });
        var cur = null, idx = 0, opener = null, hidden = [];

        function show(i) {
          var list = sets[cur];
          idx = (i + list.length) % list.length;
          var b = list[idx], t = b.querySelector('img');
          img.width = t.getAttribute('width'); img.height = t.getAttribute('height');
          img.src = b.getAttribute('data-full'); img.alt = t.alt;
          cap.textContent = b.getAttribute('data-caption');
          cnt.textContent = (idx + 1) + ' / ' + list.length;
          [idx + 1, idx - 1].forEach(function (n) { (new Image()).src = list[(n + list.length) % list.length].getAttribute('data-full'); });
        }
        function open(s, i) {
          opener = document.activeElement; cur = s;
          Array.prototype.forEach.call(document.body.children, function (el) {
            if (el !== lb && el.tagName !== 'SCRIPT' && !el.inert) { el.inert = true; hidden.push(el); }
          });
          show(i);
          lb.hidden = false;
          document.documentElement.classList.add('vfx-lb-open');
          closeBtn.focus();
        }
        function close() {
          lb.hidden = true;
          document.documentElement.classList.remove('vfx-lb-open');
          hidden.forEach(function (el) { el.inert = false; }); hidden = [];
          img.removeAttribute('src');
          if (opener && document.contains(opener)) opener.focus();
        }
        closeBtn.addEventListener('click', close);
        prevBtn.addEventListener('click', function () { show(idx - 1); });
        nextBtn.addEventListener('click', function () { show(idx + 1); });
        lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
        document.addEventListener('keydown', function (e) {
          if (lb.hidden) return;
          if (e.key === 'Escape') { e.preventDefault(); close(); }
          else if (e.key === 'ArrowLeft') { e.preventDefault(); show(idx - 1); }
          else if (e.key === 'ArrowRight') { e.preventDefault(); show(idx + 1); }
          else if (e.key === 'Tab') {
            var f = [closeBtn, prevBtn, nextBtn], i = f.indexOf(document.activeElement);
            e.preventDefault();
            f[(i + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus();
          }
        });
        var x0 = null;
        lb.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
        lb.addEventListener('touchend', function (e) {
          if (x0 === null) return;
          var dx = e.changedTouches[0].clientX - x0; x0 = null;
          if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1));
        });
      })();
"""


def figure(im, set_name):
    full = IMG_URL + im['file']
    return (
        '            <figure class="shot">\n'
        f'              <button type="button" class="shot__link" data-set="{set_name}" data-full="{full}" data-caption="{esc(im["caption"])}" aria-haspopup="dialog">'
        f'<img class="shot__img" loading="lazy" decoding="async" width="{im["width"]}" height="{im["height"]}" src="{full}" alt="{esc(im["alt"])}"></button>\n'
        f'              <figcaption>{esc(im["caption"])}</figcaption>\n'
        '            </figure>\n'
    )


def build():
    m = json.load(open(MANIFEST, encoding='utf-8'))
    imgs = m['images']
    by_file = {i['file']: i for i in imgs}
    groups = m['groups']
    assert [g['name'] for g in groups] == GROUP_ORDER_EXPECTED, 'group order changed'
    assert [by_file[h]['effect'] for h in m['heroes']] == HERO_ORDER_EXPECTED, 'hero order changed'
    for i in imgs:
        assert os.path.exists(os.path.join(IMG_DIR, i['file'])), 'missing ' + i['file']
        for k in ('caption', 'alt', 'effect'):
            assert not BANNED.search(i[k]), 'banned term in ' + i['file'] + ' ' + k
    for g in groups:
        assert not BANNED.search(g['intro'] + g['name']), 'banned term in group ' + g['name']
        assert sum(1 for i in imgs if i['group'] == g['name']) == g['count']
    assert len(imgs) == 60

    out = [START + '\n']
    out.append('    <section class="section" id="screenshots">\n      <div class="container vfx-gallery">\n')
    out.append('        <style>' + CSS + '        </style>\n')
    out.append('        <h2>Screenshots</h2>\n')
    out.append('        <p class="mb-md">Every image is a real capture of the control panel and the video window, made with generic demo footage. Click any image to see it full size, then use the left and right arrow keys to move through them.</p>\n')
    out.append('        <ul class="vfx-jump" aria-label="Jump to an effect group">\n')
    out.append('          <li><a href="#vfx-featured">Featured</a></li>\n')
    for g in groups:
        out.append(f'          <li><a href="#vfx-{slug(g["name"])}">{esc(g["name"])}</a></li>\n')
    out.append('        </ul>\n')
    out.append('        <h3 id="vfx-featured">Featured</h3>\n        <div class="shot-grid vfx-hero-grid">\n')
    for h in m['heroes']:
        out.append(figure(by_file[h], 'featured'))
    out.append('        </div>\n')
    for g in groups:
        out.append(f'        <h3 id="vfx-{slug(g["name"])}">{esc(g["name"])}</h3>\n')
        out.append(f'        <p class="shot-gallery__intro">{esc(g["intro"])}</p>\n        <div class="shot-grid">\n')
        for i in imgs:
            if i['group'] == g['name']:
                out.append(figure(i, 'gallery'))
        out.append('        </div>\n')
    out.append('        <div class="vfx-lb" id="vfx-lb" role="dialog" aria-modal="true" aria-label="Screenshot viewer" hidden>\n')
    out.append('          <button type="button" class="vfx-lb__btn vfx-lb__close" aria-label="Close">&times;</button>\n')
    out.append('          <button type="button" class="vfx-lb__btn vfx-lb__prev" aria-label="Previous image">&lsaquo;</button>\n')
    out.append('          <figure class="vfx-lb__figure">\n            <img class="vfx-lb__img" alt="">\n')
    out.append('            <figcaption class="vfx-lb__caption" aria-live="polite"></figcaption>\n            <span class="vfx-lb__count"></span>\n          </figure>\n')
    out.append('          <button type="button" class="vfx-lb__btn vfx-lb__next" aria-label="Next image">&rsaquo;</button>\n        </div>\n')
    out.append('        <script>' + JS + '        </script>\n')
    out.append('      </div>\n    </section>\n\n    ' + END)
    return ''.join(out)


def main():
    page = open(PAGE, encoding='utf-8').read()
    a = page.index('    ' + START)
    b = page.index(END, a) + len(END)
    new = page[:a] + '    ' + build() + page[b:]
    if '--check' in sys.argv:
        print('up to date' if new == page else 'page differs from generator output')
        sys.exit(0 if new == page else 1)
    open(PAGE, 'w', encoding='utf-8').write(new)
    print('wrote', PAGE)


if __name__ == '__main__':
    main()
