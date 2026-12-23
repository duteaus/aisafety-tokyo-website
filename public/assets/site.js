{
  const toggle = document.querySelector('.menu-toggle');
  if (toggle) {
    toggle.addEventListener('click', () => {
      const open = document.body.classList.toggle('menu-open');
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
    document.querySelectorAll('.site-header nav a').forEach(a => a.addEventListener('click', () => {
      document.body.classList.remove('menu-open');
      toggle.setAttribute('aria-expanded', 'false');
    }));
  }

  // "Coming soon" page: show the name of the section that was clicked
  const soon = document.getElementById('soon-title');
  if (soon) {
    const names = {
      benkyokai: 'Monthly study group', pizza: 'AI Safety Meetups', technical: 'Technical AI safety',
      governance: 'AI governance', incubator: 'Incubator program', academic: 'Academic organizations',
      government: 'Governmental organizations', private: 'Private sector', conference: 'Conference', training: 'Training programs', 'past-conferences': 'Past conferences', 'conference-2027': '2027 Tokyo Conference'
    };
    const show = () => {
      const k = location.hash.slice(1);
      soon.textContent = names[k] || 'This page';
      document.title = (names[k] || 'Coming soon') + ' · AI Safety Tokyo';
      document.querySelectorAll('.site-header .on').forEach(e => e.classList.remove('on'));
      document.querySelectorAll('.site-header nav a').forEach(a => {
        if (a.getAttribute('href') !== 'soon.html#' + k) return;
        const nd = a.closest('.nd');
        (nd ? nd.querySelector('button') : a).classList.add('on');
      });
    };
    addEventListener('hashchange', show);
    show();
  }
}
