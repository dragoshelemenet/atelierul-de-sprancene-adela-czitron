(() => {
  const film = document.querySelector('#in-atelier video');
  const menu = document.querySelector('.lesson-chapters');
  if (!film || !menu) return;
  const buttons = Array.from(menu.querySelectorAll('button[data-second]'));
  function highlight() {
    const current = buttons.filter(b => Number(b.dataset.second) <= film.currentTime).pop();
    buttons.forEach(b => {
      if (b === current && !film.ended) b.setAttribute('aria-current', 'time');
      else b.removeAttribute('aria-current');
    });
  }
  buttons.forEach(button => button.addEventListener('click', () => {
    film.currentTime = Number(button.dataset.second);
    film.play().catch(() => film.focus());
    film.scrollIntoView({block: 'nearest'});
  }));
  film.addEventListener('timeupdate', highlight);
  film.addEventListener('seeked', highlight);
  film.addEventListener('ended', highlight);
  menu.hidden = false;
})();
