(() => {
  const panel = document.querySelector('#mesaj-programare');
  if (!panel) return;
  const fields = [...panel.querySelectorAll('select')];
  const preview = document.querySelector('.preference-preview output');
  const reset = panel.querySelector('button');
  const original = preview.textContent;
  const links = [...document.querySelectorAll('a[href^="https://wa.me/"]')]
    .filter(a => new URL(a.href).searchParams.get('text') === original);
  if (!links.length) return;
  const base = links[0].href;
  function refresh() {
    const choices = fields.map(field => field.value).filter(Boolean);
    const message = [preview.dataset.intro, ...choices, preview.dataset.question].join(' ');
    const url = new URL(base);
    url.searchParams.set('text', message);
    preview.textContent = message;
    reset.disabled = !choices.length;
    links.forEach(a => { a.href = choices.length ? url.href : base; });
  }
  panel.addEventListener('change', refresh);
  reset.addEventListener('click', () => {
    fields.forEach(field => { field.selectedIndex = 0; });
    refresh();
    fields[0].focus();
  });
  window.addEventListener('pageshow', refresh);
  refresh();
  panel.hidden = false;
  preview.parentElement.hidden = false;
  document.querySelector('a[href="#mesaj-programare"]').hidden = false;
})();
