/* Click-to-enlarge for the figures in the Video Effects manual. Source file: copied by build_vfx_manual.py. */
(function () {
  'use strict';
  var lb = document.getElementById('vfx-lb');
  var shots = Array.prototype.slice.call(document.querySelectorAll('.manual-content .vfx-zoom'));
  if (!lb || !shots.length) return;
  document.body.appendChild(lb);
  var img = lb.querySelector('.vfx-lb__img'), cap = lb.querySelector('.vfx-lb__caption'), cnt = lb.querySelector('.vfx-lb__count');
  var closeBtn = lb.querySelector('.vfx-lb__close'), prevBtn = lb.querySelector('.vfx-lb__prev'), nextBtn = lb.querySelector('.vfx-lb__next');
  var idx = 0, opener = null, inerted = [];

  function show(i) {
    idx = (i + shots.length) % shots.length;
    var b = shots[idx], t = b.querySelector('img');
    img.width = t.getAttribute('width'); img.height = t.getAttribute('height');
    img.src = b.getAttribute('data-full'); img.alt = t.alt;
    var fc = b.parentNode.querySelector('figcaption');
    cap.textContent = fc ? fc.textContent : '';
    cnt.textContent = (idx + 1) + ' / ' + shots.length;
    cnt.hidden = shots.length < 2;
    prevBtn.hidden = nextBtn.hidden = shots.length < 2;
  }
  function open(i) {
    opener = document.activeElement;
    Array.prototype.forEach.call(document.body.children, function (el) {
      if (el !== lb && el.tagName !== 'SCRIPT' && !el.inert) { el.inert = true; inerted.push(el); }
    });
    show(i);
    lb.hidden = false;
    document.documentElement.classList.add('vfx-lb-open');
    closeBtn.focus();
  }
  function close() {
    lb.hidden = true;
    document.documentElement.classList.remove('vfx-lb-open');
    inerted.forEach(function (el) { el.inert = false; }); inerted = [];
    img.removeAttribute('src');
    if (opener && document.contains(opener)) opener.focus();
  }
  shots.forEach(function (b, i) { b.addEventListener('click', function () { open(i); }); });
  closeBtn.addEventListener('click', close);
  prevBtn.addEventListener('click', function () { show(idx - 1); });
  nextBtn.addEventListener('click', function () { show(idx + 1); });
  lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
  document.addEventListener('keydown', function (e) {
    if (lb.hidden) return;
    if (e.key === 'Escape') { e.preventDefault(); close(); }
    else if (e.key === 'ArrowLeft' && shots.length > 1) { e.preventDefault(); show(idx - 1); }
    else if (e.key === 'ArrowRight' && shots.length > 1) { e.preventDefault(); show(idx + 1); }
    else if (e.key === 'Tab') {
      var f = [closeBtn].concat(shots.length > 1 ? [prevBtn, nextBtn] : []), i = f.indexOf(document.activeElement);
      e.preventDefault();
      f[(i + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus();
    }
  });
  var x0 = null;
  lb.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', function (e) {
    if (x0 === null || shots.length < 2) return;
    var dx = e.changedTouches[0].clientX - x0; x0 = null;
    if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1));
  });
})();
