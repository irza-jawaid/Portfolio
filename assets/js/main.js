/* Small enhancements only. Every page works with JavaScript switched off. */
(function () {
  document.documentElement.classList.add('js');
  var btn = document.querySelector('.menu'), nav = document.getElementById('nav');
  if (btn && nav) {
    btn.hidden = false;
    btn.addEventListener('click', function () {
      var open = btn.getAttribute('aria-expanded') !== 'true';
      btn.setAttribute('aria-expanded', open);
      nav.classList.toggle('open', open);
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { btn.click(); btn.focus(); }
    });
  }

  var filters = document.querySelector('.filters');
  if (filters) {
    filters.hidden = false;
    filters.addEventListener('click', function (e) {
      var f = e.target.getAttribute('data-filter');
      if (!f) return;
      filters.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', b === e.target); });
      document.querySelectorAll('.card').forEach(function (c) { c.hidden = f !== 'all' && c.dataset.status !== f; });
    });
  }

  var toc = document.querySelector('.toc details');
  if (toc) {
    var small = window.matchMedia('(max-width: 960px)');
    var sync = function () { toc.open = !small.matches; };
    sync();
    small.addEventListener('change', sync);
    toc.addEventListener('click', function (e) { if (small.matches && e.target.tagName === 'A') toc.open = false; });

    var links = Array.prototype.slice.call(toc.querySelectorAll('a'));
    var mark = function () {
      var current = links[0];
      links.forEach(function (a) {
        var s = document.getElementById(a.hash.slice(1));
        if (s && s.getBoundingClientRect().top < 160) current = a;
      });
      links.forEach(function (a) { a.classList.toggle('active', a === current); });
    };
    window.addEventListener('scroll', mark, { passive: true });
    mark();
  }
})();
