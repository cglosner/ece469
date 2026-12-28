// Theme toggle: remembers the viewer's choice, falls back to the OS setting.
(function () {
  var KEY = 'ece469-theme';
  var root = document.documentElement;
  try {
    var saved = localStorage.getItem(KEY);
    if (saved) root.setAttribute('data-theme', saved);
  } catch (e) { /* private mode / blocked storage: fall back to OS preference */ }

  function current() {
    return root.getAttribute('data-theme') ||
      (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
  }
  document.addEventListener('click', function (ev) {
    var btn = ev.target.closest('#theme-toggle');
    if (!btn) return;
    var next = current() === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem(KEY, next); } catch (e) {}
  });

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
