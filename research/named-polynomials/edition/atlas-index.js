(() => {
  const search = document.querySelector('#search');
  const topic = document.querySelector('#topic');
  const outcome = document.querySelector('#outcome');
  const irr = document.querySelector('#irr');
  const gal = document.querySelector('#gal');
  const review = document.querySelector('#review');
  const fields = {q:search,topic,outcome,irr,gal,review};
  const entries = Array.from(document.querySelectorAll('article.entry'));
  const count = document.querySelector('#count');
  const empty = document.querySelector('#empty');
  const fold = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/[’'–—-]/g,' ');
  const words = entries.map(entry => fold(entry.dataset.search));
  const filterToggle=document.querySelector('#show-filters');
  filterToggle.addEventListener('click',() => {
    const open=filterToggle.getAttribute('aria-expanded')!=='true';
    filterToggle.setAttribute('aria-expanded',String(open));
    document.querySelector('.tools').classList.toggle('filters-open',open);
  });
  function syncURL() {
    const url = new URL(location.href);
    for (const [key, field] of Object.entries(fields)) {
      if (field.value) url.searchParams.set(key, field.value);
      else url.searchParams.delete(key);
    }
    // Some local-file viewers disallow replaceState. Filtering still works there.
    try { history.replaceState(null, '', url); } catch {}
  }
  function readURL() {
    const params = new URLSearchParams(location.search);
    for (const [key, field] of Object.entries(fields)) {
      const value = params.get(key) || '';
      field.value = field.tagName === 'SELECT' &&
        !Array.from(field.options).some(option => option.value === value) ? '' : value;
    }
    if ([topic,outcome,irr,gal,review].some(field => field.value)) {
      filterToggle.setAttribute('aria-expanded', 'true');
      document.querySelector('.tools').classList.add('filters-open');
    }
  }
  function filter(updateURL = true) {
    const terms = fold(search.value).trim().split(/\s+/).filter(Boolean);
    let visible = 0;
    entries.forEach((entry, index) => {
      const show = terms.every(term => words[index].includes(term)) &&
        (!topic.value || topic.value === entry.dataset.topic) &&
        (!irr.value || irr.value === entry.dataset.ir) &&
        (!outcome.value || outcome.value === entry.dataset.outcome) &&
        (!gal.value || gal.value === entry.dataset.gal) &&
        (!review.value || review.value === entry.dataset.review);
      entry.hidden = !show;
      if (show) visible++;
    });
    count.textContent = visible === entries.length ? entries.length + ' entries' : visible + ' of ' + entries.length + ' entries';
    empty.hidden = visible !== 0;
    if (updateURL) syncURL();
  }
  function clear() {
    for (const field of Object.values(fields)) field.value = '';
    filter();
  }
  for (const field of Object.values(fields)) field.addEventListener('input',() => filter());
  document.querySelector('#reset').addEventListener('click',() => { clear(); search.focus(); });
  // With scripting disabled, noscript displays each chapter normally. With it enabled,
  // parse its MathML only when the reader opens that chapter or follows a deep link.
  function loadChapter(chapter) {
    const buffer = chapter && chapter.querySelector('noscript.chapter-markup');
    if (buffer) {
      buffer.insertAdjacentHTML('beforebegin',buffer.textContent);
      buffer.remove();
    }
  }
  document.querySelectorAll('details.chapter').forEach(chapter => {
    chapter.addEventListener('toggle', () => { if (chapter.open) loadChapter(chapter); });
  });
  addEventListener('beforeprint', () => document.querySelectorAll('details.chapter').forEach(loadChapter));
  function reveal() {
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
    if (id.startsWith('proof-')) {
      const chapterID = id.split('--')[0];
      loadChapter(document.getElementById(chapterID));
    }
    const element = id && document.getElementById(id);
    if (!element) return;
    let parent = element;
    let changed = false;
    while (parent) {
      if (parent.tagName === 'DETAILS' && !parent.open) { parent.open = true; changed = true; }
      if (parent.classList.contains('entry') && parent.hidden) {clear(); changed = true;}
      parent = parent.parentElement;
    }
    if (changed) requestAnimationFrame(() => element.scrollIntoView());
  }
  addEventListener('hashchange',reveal);
  document.addEventListener('click',e => {
    const a=e.target.closest('a[href^="#"]');
    if (a && a.hash === location.hash) reveal();
  });
  addEventListener('popstate', () => { readURL(); filter(false); reveal(); });
  readURL(); filter(false); reveal();
})();
