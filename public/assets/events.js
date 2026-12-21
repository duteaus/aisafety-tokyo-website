{
  // Drifting city lights behind the event intro (same idea as the original bokeh)
  const lights = document.querySelector('.lights');
  if (lights) {
    let seed = 44;
    const rnd = () => { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
    for (let i = 0; i < 85; i++) {
      const dot = document.createElement('i');
      const size = 3 + rnd() * 12;
      dot.style.cssText = `left:${rnd() * 100}%;top:${rnd() * 100}%;width:${size}px;height:${size}px;animation-delay:-${rnd() * 20}s;animation-duration:${12 + rnd() * 20}s`;
      lights.append(dot);
    }
    const pause = document.querySelector('.pause');
    if (pause) pause.addEventListener('click', () => {
      const paused = lights.classList.toggle('paused');
      pause.setAttribute('aria-label', paused ? 'Play background animation' : 'Pause background animation');
      pause.textContent = paused ? '▷' : 'Ⅱ';
    });
  }

  // Calendar: dates with an event link to that event on the page
  const dataEl = document.getElementById('cal-data');
  if (dataEl) {
    const events = JSON.parse(dataEl.textContent || '[]');
    const today = new Intl.DateTimeFormat('en-CA', { timeZone: 'Asia/Tokyo', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
    let [year, month] = today.split('-').map(Number); month -= 1;
    const label = document.getElementById('cal-month'), days = document.getElementById('cal-days'), note = document.getElementById('cal-note');
    const pad = n => String(n).padStart(2, '0');
    const render = () => {
      const first = new Date(Date.UTC(year, month, 1));
      label.textContent = new Intl.DateTimeFormat('en-GB', { month: 'long', year: 'numeric', timeZone: 'UTC' }).format(first);
      const offset = first.getUTCDay(), count = new Date(Date.UTC(year, month + 1, 0)).getUTCDate();
      days.replaceChildren();
      let found = 0;
      for (let w = 0; w < Math.ceil((offset + count) / 7); w++) {
        const tr = document.createElement('tr');
        for (let dow = 0; dow < 7; dow++) {
          const td = document.createElement('td'), n = w * 7 + dow - offset + 1;
          if (n > 0 && n <= count) {
            const key = `${year}-${pad(month + 1)}-${pad(n)}`;
            const hits = events.filter(e => e.date === key);
            const el = document.createElement(hits.length ? 'a' : 'span');
            el.textContent = n;
            if (key === today) { el.classList.add('today'); el.setAttribute('aria-current', 'date'); }
            if (hits.length) {
              found++;
              el.href = '#' + hits[0].id;
              el.title = hits.map(e => e.title).join('; ');
              el.setAttribute('aria-label', `${key}: ${el.title}`);
            }
            td.append(el);
          }
          tr.append(td);
        }
        days.append(tr);
      }
      if (!events.length) note.textContent = 'No meetups scheduled yet.';
      else note.textContent = found ? 'Click a highlighted date to see that session.' : 'No sessions this month — use the arrows to browse.';
    };
    document.querySelectorAll('.cal [data-m]').forEach(b => b.addEventListener('click', () => {
      month += Number(b.dataset.m);
      if (month < 0) { month = 11; year--; }
      if (month > 11) { month = 0; year++; }
      render();
    }));
    render();
  }
}
{
  // Year filter above the session list
  const bar = document.querySelector('.year-filter');
  if (bar) {
    const cards = [...document.querySelectorAll('.event-card')];
    const pick = (y) => {
      bar.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.year === y)));
      cards.forEach(c => { c.hidden = !(y === 'all' || c.dataset.year === y); });
      const none = document.querySelector('.no-events');
      if (none) none.hidden = cards.some(c => !c.hidden);
    };
    // click a year to show only that year; click it again to show every year
    bar.addEventListener('click', e => {
      const b = e.target.closest('button');
      if (b) pick(b.getAttribute('aria-pressed') === 'true' ? 'all' : b.dataset.year);
    });
    // a calendar date or in-text link to a hidden session shows "All" first
    addEventListener('hashchange', () => {
      const t = document.getElementById(location.hash.slice(1));
      if (t && t.hidden) { pick('all'); t.scrollIntoView(); }
    });
  }
}
