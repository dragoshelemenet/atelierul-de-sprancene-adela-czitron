(() => {
  const box = document.querySelector('.lash-clock');
  if (!box) return;
  const day = box.querySelector('#lash-day');
  const hour = box.querySelector('#lash-time');
  const label = box.querySelector('#lash-label');
  const answer = box.querySelector('output');
  const zone = 'Europe/Bucharest';
  const date = new Intl.DateTimeFormat('sv-SE', {
    timeZone: zone, year: 'numeric', month: '2-digit', day: '2-digit',
    hour: '2-digit', minute: '2-digit', hourCycle: 'h23'
  });
  const result = new Intl.DateTimeFormat('ro-RO', {
    timeZone: zone, weekday: 'long', month: 'long', day: 'numeric', year: 'numeric',
    hour: '2-digit', minute: '2-digit', hourCycle: 'h23'
  });
  const oneHour = 3600000;
  function wallTime(time) {
    const parts = Object.fromEntries(date.formatToParts(time).map(p => [p.type, p.value]));
    return parts.year + '-' + parts.month + '-' + parts.day + ' ' + parts.hour + ':' + parts.minute;
  }
  // Match Romanian local time even on devices abroad. Reject gaps and repeats at clock changes.
  function show() {
    const planning = box.querySelector(':checked').value === 'makeup';
    label.textContent = planning ? 'Ora machiajului' : 'Ora de final';
    if (!day.validity.valid || !hour.validity.valid || !day.value || !hour.value) {
      answer.textContent = 'Alege data și ora pentru calcul.';
      return;
    }
    const wall = day.value + ' ' + hour.value;
    const utc = Date.parse(day.value + 'T' + hour.value + ':00Z');
    if (!Number.isFinite(utc)) {
      answer.textContent = 'Verifică data și ora introduse.';
      return;
    }
    const matches = [2, 3].map(offset => utc - offset * oneHour)
      .filter(time => wallTime(time) === wall);
    if (matches.length !== 1) {
      answer.textContent = 'În noaptea schimbării orei, alege o oră în afara intervalului 03:00–03:59.';
      return;
    }
    const target = matches[0] + (planning ? -24 : 24) * oneHour;
    answer.textContent = planning
      ? 'Laminarea ar trebui să se termine cel târziu ' + result.format(target) + '.'
      : 'Poți folosi rimel începând de ' + result.format(target) + '.';
  }
  const today = new Date(wallTime(Date.now()).slice(0, 10) + 'T00:00Z');
  const saturday = new Date(today);
  saturday.setUTCDate(today.getUTCDate() + (6 - today.getUTCDay() || 7));
  const values = {
    makeup: [saturday.toISOString().slice(0, 10), '10:00'],
    done: [today.toISOString().slice(0, 10), '17:00']
  };
  let mode = box.querySelector(':checked').value;
  function select(next) {
    mode = next;
    [day.value, hour.value] = values[mode];
    show();
  }
  box.addEventListener('input', event => {
    if (event.target.type === 'radio') select(event.target.value);
    else {
      values[mode] = [day.value, hour.value];
      show();
    }
  });
  select(mode);
  box.hidden = false;
  document.querySelector('[href="#ora-machiajului"]').hidden = false;
})();
