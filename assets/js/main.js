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
  var toggle = document.getElementById('theme-toggle');
  function syncTheme() {
    toggle.setAttribute("aria-pressed", current() === "dark");
  }
  syncTheme();
  window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", syncTheme);
  document.addEventListener('click', function (ev) {
    var btn = ev.target.closest('#theme-toggle');
    if (!btn) return;
    var next = current() === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    syncTheme();
    try { localStorage.setItem(KEY, next); } catch (e) {}
  });

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();

// Keep the syllabus index usable without JS by leaving it expanded by default.
(function () {
  const button = document.querySelector('.jump-label');
  if (!button) return;
  const compact = window.matchMedia('(max-width: 960px)');
  function layout() {
    button.disabled = !compact.matches;
    button.setAttribute('aria-expanded', !compact.matches);
  }
  layout();
  compact.addEventListener('change', layout);
  button.addEventListener('click', () => {
    button.setAttribute('aria-expanded', button.getAttribute('aria-expanded') !== 'true');
  });

  const links = Array.from(document.querySelectorAll('.jump a'));
  const sections = links.map(link => document.querySelector(link.hash));
  const nav = document.querySelector('.nav');
  let current;
  function highlight() {
    const offset = nav.offsetHeight + 32;
    let index = 0;
    sections.forEach((section, i) => {
      if (section.getBoundingClientRect().top <= offset) index = i;
    });
    if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 1) {
      index = links.length - 1;
    }
    if (current === links[index]) return;
    if (current) current.removeAttribute('aria-current');
    current = links[index];
    current.setAttribute('aria-current', 'location');
  }
  highlight();
  window.addEventListener('scroll', highlight, { passive: true });
  window.addEventListener('resize', highlight);
  document.querySelector('.jump').addEventListener('click', event => {
    if (compact.matches && event.target.closest('a')) layout();
  });
})();

// The mobile schedule stacks cells, so empty columns need no visual placeholder.
document.querySelectorAll('.schedule section + section td').forEach(cell => {
  if (cell.textContent.trim() === '—') cell.classList.add('placeholder');
});
