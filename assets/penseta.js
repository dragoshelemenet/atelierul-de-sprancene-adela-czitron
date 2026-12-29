(() => {
  const film = document.querySelector('#lectie');
  const replay = document.querySelector('button[data-replay]');
  if (!film || !replay) return;
  const label = replay.querySelector('span');
  const start = label.textContent;
  const speed = replay.querySelector("strong");
  function refresh() {
    speed.textContent = film.playbackRate === 0.5 ? "1×" : "0,5×";
    label.textContent = film.playbackRate === 0.5 ? 'Revino la viteza normală' : start;
  }
  function normal() {
    film.playbackRate = 1;
    film.defaultPlaybackRate = 1;
  }
  replay.addEventListener('click', () => {
    if (film.playbackRate === 0.5) {
      normal();
      return;
    }
    film.defaultPlaybackRate = 0.5;
    film.playbackRate = 0.5;
    film.currentTime = Number(replay.dataset.replay);
    film.play().catch(() => film.focus());
    film.scrollIntoView({block: 'nearest'});
  });
  document.querySelectorAll('.lesson-chapters [data-second]').forEach(button => {
    button.addEventListener('click', normal);
  });
  film.addEventListener('ended', normal);
  film.addEventListener('ratechange', refresh);
  refresh();
})();
