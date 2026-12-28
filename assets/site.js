/* Atelierul de Sprâncene Adela Czitron · Lightweight Interactive UI (0 dependencies) */
(function () {
  'use strict';

  var motion = window.matchMedia('(prefers-reduced-motion: no-preference)');

  // 1. Mobile navigation drawer
  var navToggle = document.querySelector('[data-nav-toggle]');
  var mainNav = document.querySelector('[data-main-nav]');
  if (navToggle && mainNav) {
    navToggle.addEventListener('click', function () {
      var expanded = navToggle.getAttribute('aria-expanded') === 'true';
      navToggle.setAttribute('aria-expanded', String(!expanded));
      mainNav.classList.toggle('open', !expanded);
    });
  }

  // 2. Interactive Before / After comparison sliders
  document.querySelectorAll('[data-ba-slider]').forEach(function (stage) {
    var input = stage.querySelector('.ba-range');
    if (!input) return;
    var update = function () {
      stage.style.setProperty('--pos', input.value + '%');
    };
    input.addEventListener('input', update);
    update();
  });

  // 3. Interactive Service & Course 1-on-1 Recommender -> Pre-filled WhatsApp CTA
  var finder = document.querySelector('[data-finder]');
  if (finder) {
    var goalSel = finder.querySelector('[data-finder-goal]');
    var detailSel = finder.querySelector('[data-finder-detail]');
    var outTitle = finder.querySelector('[data-finder-title]');
    var outDesc = finder.querySelector('[data-finder-desc]');
    var outLink = finder.querySelector('[data-finder-wa]');

    var optionsMap = {
      salon: [
        {
          val: 'laminare-sprancene',
          label: 'Sprâncene rebele, asimetrice sau fără direcție',
          title: 'Recomandare: Laminare & Arhitectură Sprâncene',
          desc: 'Așezăm firele în direcția firească, corectăm simetria pe fizionomia ta și hrănim firul fără aspect rigid.',
          msg: 'Bună, Adela! Aș dori o programare în Pitești pentru laminare și stilizare sprâncene.'
        },
        {
          val: 'rarefiere-mecanica',
          label: 'Sprâncene prea dese sau fire care se suprapun',
          title: 'Rarefiere mecanică a sprâncenelor',
          desc: 'Verificăm unde se suprapun firele și dacă putem reduce densitatea păstrând forma sprâncenelor.',
          msg: 'Bună, Adela! Aș dori o programare pentru rarefierea mecanică a sprâncenelor.'
        },
        {
          val: 'tonare-vopsit',
          label: 'Sprâncene prea închise la culoare sau nearmonizate cu părul',
          title: 'Recomandare: Tonare Chimică Blândă + Vopsire / Colorimetrie',
          desc: 'Deschidem controlat cu 1 sau 2 tonuri fără decolorare agresivă și armonizăm nuanța sprâncenelor cu părul.',
          msg: 'Bună, Adela! Aș dori o programare în Pitești pentru tonare și vopsire sprâncene.'
        },
        {
          val: 'korean-lash-lift',
          label: 'Gene mici, drepte sau lăsate (vreau curbură fără extensii)',
          title: 'Recomandare: Laminare Gene Tehnica Coreeană (Korean Lash Lift)',
          desc: 'Ridică genele direct de la bază, cu efect natural care ține până la 7 săptămâni, inclusiv pe gene scurte sau drepte.',
          msg: 'Bună, Adela! Aș dori o programare în Pitești pentru laminare gene Korean Lash Lift.'
        },
        {
          val: 'stilizare-henna',
          label: 'Vreau o formă mai definită sau am goluri în sprâncene',
          title: 'Stilizare și vopsire cu henna sau vopsea chimică',
          desc: 'Alegem produsul după fir și piele. Pentru goluri, Adela aplică vopseaua fir cu fir. Rezervă 60 de minute.',
          msg: 'Bună, Adela! Aș dori o programare în Pitești pentru stilizare și vopsit sprâncene.'
        }
      ],
      curs: JSON.parse(finder.dataset.courses).concat([
        {
          val: 'curs-colorimetrie',
          label: 'Am experiență și vreau să stăpânesc Colorimetria, Tonarea & Henna',
          title: 'Recomandare: Masterclass Individual 1-la-1 Colorimetrie, Tonare & Vopsire',
          desc: 'Înveți practic deschiderea chimică blândă (tonarea fără decolorare agresivă), corecția asimetriilor și formulele de culoare.',
          msg: 'Bună, Adela! Vreau detalii despre cursul individual 1-la-1 pe Colorimetrie, Tonare și Vopsire sprâncene.'
        }
      ])
    };

    var populateDetails = function () {
      var mode = goalSel.value || 'salon';
      var list = optionsMap[mode] || optionsMap.salon;
      detailSel.innerHTML = '';
      list.forEach(function (item, idx) {
        var opt = document.createElement('option');
        opt.value = String(idx);
        opt.textContent = item.label;
        detailSel.appendChild(opt);
      });
      renderChoice();
    };

    var renderChoice = function () {
      var mode = goalSel.value || 'salon';
      var list = optionsMap[mode] || optionsMap.salon;
      var chosen = list[Number(detailSel.value) || 0] || list[0];
      outTitle.textContent = chosen.title;
      outDesc.textContent = chosen.desc;
      outLink.href = 'https://wa.me/40785697475?text=' + encodeURIComponent(chosen.msg);
    };

    goalSel.addEventListener('change', populateDetails);
    detailSel.addEventListener('change', renderChoice);
    populateDetails();
  }

  // 4. Gallery category filters
  var filterBtns = document.querySelectorAll('[data-filter-btn]');
  var galleryItems = document.querySelectorAll('[data-gallery-cat]');
  if (filterBtns.length && galleryItems.length) {
    filterBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var cat = btn.getAttribute('data-filter-btn');
        filterBtns.forEach(function (b) { b.classList.toggle('active', b === btn); });
        galleryItems.forEach(function (card) {
          var match = cat === 'all' || card.getAttribute('data-gallery-cat') === cat;
          card.hidden = !match;
        });
      });
    });
  }

  // 5. Accessible Lightbox for gallery cards (creates <img> lazily on first open so 0 empty <img> in static DOM)
  var lightbox = document.querySelector('[data-lightbox]');
  if (lightbox) {
    var lbSlot = lightbox.querySelector('[data-lightbox-slot]');
    var lbCap = lightbox.querySelector('[data-lightbox-cap]');
    var lbClose = lightbox.querySelector('[data-lightbox-close]');
    var lbImg = null;
    var closeLb = function () {
      lightbox.hidden = true;
      if (lbImg) lbImg.removeAttribute('src');
    };
    document.querySelectorAll('[data-full-src]').forEach(function (el) {
      el.addEventListener('click', function () {
        if (!lbImg) {
          lbImg = document.createElement('img');
          lbSlot.appendChild(lbImg);
        }
        lbImg.src = el.getAttribute('data-full-src');
        lbImg.alt = el.getAttribute('data-caption') || 'Lucrare Atelierul de Sprâncene Adela Czitron';
        lbCap.textContent = el.getAttribute('data-caption') || '';
        lightbox.hidden = false;
        lbClose.focus();
      });
    });
    lbClose.addEventListener('click', closeLb);
    lightbox.addEventListener('click', function (e) {
      if (e.target === lightbox) closeLb();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && !lightbox.hidden) closeLb();
    });
  }

  // 6. Lazy hover B-roll video for Masterclass 1-la-1 card (0 bytes on initial load)
  document.querySelectorAll('[data-hover-video-card]').forEach(function (card) {
    var vid = card.querySelector('video[data-src]');
    if (!vid) return;
    vid.muted = true;
    vid.defaultMuted = true;
    vid.playsInline = true;
    var start = function () {
      if (!motion.matches) return;
      card.classList.add('is-playing');
      if (!vid.getAttribute('src')) {
        vid.setAttribute('src', vid.getAttribute('data-src'));
        vid.load();
      }
      var p = vid.play();
      if (p && typeof p.catch === 'function') {
        p.catch(function () {});
      }
    };
    var stop = function () {
      card.classList.remove('is-playing');
      vid.pause();
    };
    if (motion.addEventListener) motion.addEventListener('change', stop);
    card.addEventListener('mouseenter', start);
    card.addEventListener('mouseleave', stop);
    card.addEventListener('focusin', start);
    card.addEventListener('focusout', stop);
  });

  // 7. Sticky header scroll shadow
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () {
      header.classList.toggle('is-scrolled', window.scrollY > 24);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  // One short entrance per card. Content remains visible without JS or observation.
  if (!motion.matches || !('IntersectionObserver' in window)) return;
  var reveal = new IntersectionObserver(function (entries) {
    var col = 0;
    entries.forEach(function (entry) {
      if (!entry.isIntersecting) return;
      var card = entry.target;
      reveal.unobserve(card);
      if (!motion.matches || card.matches(':focus-within, :target')) return;
      card.style.setProperty('--reveal-delay', Math.min(col++, 3) * 55 + 'ms');
      card.classList.add('entered');
    });
  }, { threshold: 0.06 });
  document.querySelectorAll('.arch-card, .academy-col, .reviews-editorial-grid .review-card-google, .ba-card, .post-card, .course').forEach(function (card) {
    reveal.observe(card);
  });

  // Demonstrate the first comparison once, without changing the range value.
  var demo = document.querySelector('[data-ba-slider]');
  if (!demo) return;
  var hint = new IntersectionObserver(function (entries) {
    if (!entries.some(function (entry) { return entry.intersectionRatio >= 0.45; })) return;
    hint.disconnect();
    var images = demo.querySelectorAll('img');
    var ready = function () {
      return Array.prototype.every.call(images, function (img) { return img.complete && img.naturalWidth; });
    };
    if (motion.matches && ready() && !demo.matches(':focus-within') && demo.querySelector('input').value === '50') {
      demo.classList.add('compare-hint');
    }
  }, { threshold: 0.45 });
  var cancelHint = function () {
    hint.disconnect();
    demo.classList.remove('compare-hint');
  };
  ['pointerdown', 'focusin', 'input'].forEach(function (event) {
    demo.addEventListener(event, cancelHint, { once: true });
  });
  if (motion.addEventListener) motion.addEventListener('change', cancelHint, { once: true });
  hint.observe(demo);
})();
