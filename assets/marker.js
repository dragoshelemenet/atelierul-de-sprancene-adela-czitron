(() => {
  const panel = document.querySelector('.marker-work');
  if (!panel) return;
  const paper = panel.querySelector('.marker-paper');
  const ink = panel.querySelector('.marker-ink');
  const guides = panel.querySelectorAll('.marker-guides path');
  const undo = panel.querySelector('[data-undo]');
  const clear = panel.querySelector('[data-clear]');
  const trace = panel.querySelector('[data-trace]');
  const status = panel.querySelector('[role=status]');
  let current = null;

  function update(message = '') {
    undo.disabled = clear.disabled = !ink.childElementCount;
    status.textContent = message;
  }

  function stroke(d) {
    const path = document.createElementNS(ink.namespaceURI, 'path');
    path.setAttribute('d', d);
    ink.append(path);
    return path;
  }

  function point(event) {
    const p = new DOMPoint(event.clientX, event.clientY).matrixTransform(paper.getScreenCTM().inverse());
    return [Math.round(Math.max(182, Math.min(358, p.x))), Math.round(Math.max(36, Math.min(175, p.y)))];
  }

  function removeExample() {
    ink.querySelectorAll('[data-example]').forEach(p => p.remove());
  }

  paper.addEventListener('pointerdown', e => {
    if (e.button !== 0 || current) return;
    removeExample();
    if (ink.childElementCount >= 30) return update('Apasă „Reia” pentru o fișă nouă.');
    paper.setPointerCapture(e.pointerId);
    const [x,y] = point(e);
    const d = 'M' + x + ' ' + y;
    current = {id:e.pointerId, x, y, d, path:stroke(d), moved:false};
  });
  paper.addEventListener('pointermove', e => {
    if (current?.id !== e.pointerId) return;
    const [x,y] = point(e);
    if (Math.hypot(x - current.x, y - current.y) < 1.5) return;
    current.d += 'L' + x + ' ' + y;
    current.path.setAttribute('d', current.d);
    Object.assign(current, {x,y,moved:true});
  });
  function finish(e) {
    if (current?.id !== e.pointerId) return;
    if (!current.moved || e.type === 'pointercancel') current.path.remove();
    const moved = current.moved;
    current = null;
    update(moved ? '' : 'Ține apăsat și trasează de jos în sus.');
  }
  ['pointerup','pointercancel','lostpointercapture'].forEach(name => paper.addEventListener(name, finish));
  undo.addEventListener('click', () => {
    if (current) return;
    ink.lastElementChild?.remove();
    update('Am șters ultimul fir.');
  });
  clear.addEventListener('click', () => {
    if (current) return;
    ink.replaceChildren();
    update('Fișa e liberă.');
  });
  trace.addEventListener('click', () => {
    if (current) return;
    removeExample();
    const animate = !matchMedia('(prefers-reduced-motion: reduce)').matches;
    guides.forEach((g,i) => {
      const path = stroke(g.getAttribute('d'));
      path.dataset.example = '';
      path.setAttribute('pathLength', '1');
      if (animate && path.animate) {
        path.setAttribute('stroke-dasharray', '1');
        path.animate([{strokeDashoffset:'1'},{strokeDashoffset:'0'}],
          {duration:600, delay:i*780, fill:'backwards', easing:'ease-out'});
      }
    });
    update('Modelul dispare când începi să desenezi.');
  });
  panel.classList.add('is-ready');
  panel.querySelector('.marker-tools').hidden = false;
  panel.querySelector('#marker-help').hidden = false;
})();
