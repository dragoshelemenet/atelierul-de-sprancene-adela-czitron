(() => {
  const root = document.querySelector('.journal');
  const list = root.querySelector('.journal-list');
  const pager = root.querySelector('.journal-pages');
  const empty = root.querySelector('.journal-empty');
  const topics = [...root.querySelectorAll('[data-topic]')];
  const search = root.querySelector('input');
  const size = Number(root.dataset.size);
  const original = [...pager.children];
  const normalize = s => s.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  const reserve = root.querySelector('template').content;
  const cards = [...list.children, ...reserve.children]
    .sort((a,b) => a.dataset.order - b.dataset.order)
    .map(node => ({
      node, topics: node.dataset.topics.split(' '),
      terms: normalize(node.dataset.terms + ' ' + node.querySelector('h2').textContent)
    }));
  const state = () => new URLSearchParams(location.hash.slice(1));
  function render() {
    const params = state();
    const topic = topics.find(b => b.dataset.topic === params.get('subiect')) || topics[0];
    const query = (params.get('q') || '').slice(0, 80);
    if (search.value !== query) search.value = query;
    topics.forEach(button => button.setAttribute('aria-pressed', String(button === topic)));
    const words = normalize(query).split(' ');
    const filtered = topic !== topics[0] || query.trim();
    const matches = cards.filter(item => (!topic.dataset.topic || item.topics.includes(topic.dataset.topic))
      && words.every(word => item.terms.includes(word)));
    const count = matches.length;
    const pages = Math.ceil(count / size);
    const requested = filtered ? parseInt(params.get('pagina'), 10) : Number(root.dataset.page);
    const page = Math.max(1, Math.min(pages, requested || 1));
    const offset = (page-1)*size;
    const visible = matches.slice(offset, offset+size).map(item => item.node);
    if (list.children.length !== visible.length || visible.some((node, i) => list.children[i] !== node))
      list.replaceChildren(...visible);
    empty.hidden = count !== 0;
    root.querySelector('.journal-count').textContent = pages > 1
      ? (offset+1)+'-'+(offset+visible.length)+' din '+count
      : count === 1 ? '1 articol' : count+' articole';
    pager.hidden = pages < 2;
    if (!filtered) {
      pager.replaceChildren(...original);
      return;
    }
    const links = [];
    for (let i=0; i<=pages+1; i++) {
      const n = i === 0 ? page-1 : i === pages+1 ? page+1 : i;
      const link = document.createElement(n < 1 || n > pages ? 'span' : 'a');
      link.textContent = i === 0 ? '←' : i > pages ? '→' : String(i);
      if (link.tagName === 'A') {
        params.set('pagina', n);
        link.href = '#' + params;
        link.setAttribute('aria-label', i === 0 ? 'Pagina anterioară' : i > pages ? 'Pagina următoare' : 'Pagina '+n);
        if (n === page) link.setAttribute('aria-current', 'page');
      } else link.setAttribute('aria-hidden', 'true');
      links.push(link);
    }
    pager.replaceChildren(...links);
  }
  function update(topic, value, replace) {
    const params = new URLSearchParams();
    if (topic) params.set('subiect',topic);
    if (value) params.set('q',value);
    const url = location.pathname + location.search + (params.size ? '#'+params : '');
    history[replace ? 'replaceState' : 'pushState'](null, '', url);
    render();
  }
  topics.forEach(b => b.addEventListener('click', () => {
    if (b.getAttribute('aria-pressed') !== 'true') update(b.dataset.topic,search.value,false);
  }));
  search.addEventListener('input', () => update(state().get('subiect'),search.value,state().has('q')));
  empty.querySelector('button').addEventListener('click', () => { update('', '', false); search.focus(); });
  pager.addEventListener('click', e => {
    const link = e.target.closest('a[href^="#"]');
    if (!link || e.ctrlKey || e.metaKey || e.altKey || e.shiftKey) return;
    e.preventDefault();
    history.pushState(null, '', link.href);
    render();
    list.focus({preventScroll:true});
    root.querySelector('.journal-tools').scrollIntoView();
  });
  window.addEventListener('hashchange', render);
  window.addEventListener('pageshow', render);
  render();
  root.querySelector('.journal-search').hidden = false;
  root.querySelector('.journal-topics').hidden = false;
})();
