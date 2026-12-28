/* Atelierul de Sprâncene Adela Czitron · Lightweight Interactive UI (0 dependencies) */
(function () {
  'use strict';

  var motion = window.matchMedia('(prefers-reduced-motion: no-preference)');

  // 1. Mobile navigation drawer
  var navToggle = document.querySelector('[data-nav-toggle]');
  var mainNav = document.querySelector('[data-main-nav]');
  if (navToggle && mainNav) {
    var setMenu = function (open) {
      navToggle.setAttribute('aria-expanded', String(open));
      navToggle.setAttribute('aria-label', open ? 'Închide meniul' : 'Deschide meniul');
      mainNav.classList.toggle('open', open);
    };
    navToggle.addEventListener('click', function () {
      var open = !mainNav.classList.contains('open');
      setMenu(open);
      if (open) mainNav.querySelector('a').focus({ preventScroll: true });
    });
    document.addEventListener('click', function (event) {
      if (mainNav.classList.contains('open') && !navToggle.contains(event.target)) setMenu(false);
    });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && mainNav.classList.contains('open')) {
        setMenu(false);
        navToggle.focus();
      }
    });
    document.addEventListener('focusin', function (event) {
      if (mainNav.classList.contains('open') && !mainNav.contains(event.target) && !navToggle.contains(event.target)) setMenu(false);
    });
    var compact = window.matchMedia('(max-width: 960px)');
    if (compact.addEventListener) compact.addEventListener('change', function () { setMenu(false); });
  }

  // Load a single official Maps view, only after an explicit choice.
  var tour = document.querySelector('[data-tour]');
  if (tour) {
    var views = tour.querySelectorAll('[data-scene]');
    var stage = tour.querySelector('.tour-stage');
    var external = tour.querySelector('.tour-external');
    var hint = tour.querySelector('.tour-hint');
    var start = tour.querySelector('.tour-start');
    function openView(view) {
      var frame = document.createElement('iframe');
      frame.allowFullscreen = true;
      frame.referrerPolicy = 'strict-origin-when-cross-origin';
      frame.width = 600;
      frame.height = 450;
      frame.title = 'Google Maps · ' + view.textContent + ' · Strada Ana Ipătescu 2, Pitești';
      var loading = document.createElement('span');
      loading.className = 'tour-loading';
      loading.setAttribute('role', 'status');
      loading.textContent = 'Se încarcă imaginile din Google Maps…';
      frame.addEventListener('load', function () { loading.remove(); }, { once: true });
      frame.src = view.dataset.scene;
      stage.replaceChildren(frame, loading);
      views.forEach(function (link) {
        if (link === view) link.setAttribute('aria-current', 'true');
        else link.removeAttribute('aria-current');
      });
      hint.textContent = view.dataset.hint;
      external.href = view.href;
      external.hidden = false;
    }
    function selectView(event) {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      var isStart = event.currentTarget === start;
      openView(isStart ? views[0] : event.currentTarget);
      if (isStart) views[0].focus({ preventScroll: true });
    }
    start.addEventListener('click', selectView);
    views.forEach(function (view) { view.addEventListener('click', selectView); });
    function openLinkedTour() {
      if (window.location.hash === '#tur-360' && start.isConnected) openView(views[0]);
    }
    window.addEventListener('hashchange', openLinkedTour);
    openLinkedTour();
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

  // Keep the comparison slider gesture separate from choosing a procedure.
  var picker = document.querySelector('.result-picker');
  if (picker) {
    var examples = picker.nextElementSibling.querySelectorAll('.ba-card');
    var choices = picker.querySelectorAll('button');
    var smallScreen = window.matchMedia('(max-width: 740px)');
    var activeExample = 0;
    var displayExamples = function () {
      picker.hidden = !smallScreen.matches;
      examples.forEach(function (example, index) {
        example.hidden = smallScreen.matches && activeExample !== index;
        choices[index].setAttribute('aria-pressed', String(activeExample === index));
      });
    };
    if (choices.length === examples.length && smallScreen.addEventListener) {
      choices.forEach(function (choice, index) {
        choice.addEventListener('click', function () {
          activeExample = index;
          displayExamples();
        });
      });
      smallScreen.addEventListener('change', displayExamples);
      displayExamples();
    }
  }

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
        filterBtns.forEach(function (b) {
          b.classList.toggle('active', b === btn);
          b.setAttribute('aria-pressed', String(b === btn));
        });
        galleryItems.forEach(function (card) {
          var match = cat === 'all' || card.getAttribute('data-gallery-cat') === cat;
          card.hidden = !match;
        });
      });
    });
  }

  // 5. Keep the full-size image links usable when native dialogs are unavailable.
  var lightbox = document.querySelector('[data-lightbox]');
  if (lightbox && typeof lightbox.showModal === 'function') {
    var slot = lightbox.querySelector('[data-lightbox-slot]');
    var caption = lightbox.querySelector('[data-lightbox-cap]');
    var count = lightbox.querySelector('[data-lightbox-count]');
    var arrows = lightbox.querySelectorAll('[data-step]');
    var photos = [];
    var current = 0;
    var startPoint = null;

    var showPhoto = function (index) {
      current = (index + photos.length) % photos.length;
      var link = photos[current];
      var pair = link.querySelector('.eye-pair');
      var enlarged = pair ? pair.cloneNode(true) : new Image();
      var layers = pair ? enlarged.querySelectorAll('img') : [enlarged];
      layers.forEach(function (img) {
        img.removeAttribute('srcset');
        img.loading = 'eager';
        img.alt = link.querySelector('img').alt;
        img.draggable = false;
        img.onerror = function () {
          img.onerror = null;
          img.src = link.querySelector('img').currentSrc;
        };
        img.src = link.href;
      });
      slot.replaceChildren(enlarged);
      count.textContent = (current + 1) + ' / ' + photos.length;
      caption.textContent = link.dataset.caption;
    };

    document.querySelectorAll('a.gallery-item').forEach(function (link) {
      link.addEventListener('click', function (event) {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        photos = Array.from(link.closest('.gallery-grid').querySelectorAll('a.gallery-item:not([hidden])'));
        arrows.forEach(function (button) { button.disabled = photos.length < 2; });
        showPhoto(photos.indexOf(link));
        lightbox.showModal();
        document.documentElement.classList.add('gallery-open');
      });
    });
    arrows.forEach(function (button) {
      button.addEventListener('click', function () { showPhoto(current + Number(button.dataset.step)); });
    });
    lightbox.addEventListener('keydown', function (event) {
      if (event.altKey || event.ctrlKey || event.metaKey || photos.length < 2) return;
      if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
        event.preventDefault();
        showPhoto(current + (event.key === 'ArrowRight' ? 1 : -1));
      }
    });

    // A horizontal gesture changes the picture. Leave zoom and vertical scrolling to the browser.
    slot.addEventListener('touchstart', function (event) {
      startPoint = event.touches.length === 1 ? event.touches[0] : null;
    }, { passive: true });
    slot.addEventListener('touchcancel', function () { startPoint = null; });
    slot.addEventListener('touchend', function (event) {
      if (!startPoint || photos.length < 2) return;
      var dx = event.changedTouches[0].clientX - startPoint.clientX;
      var dy = event.changedTouches[0].clientY - startPoint.clientY;
      startPoint = null;
      if (window.visualViewport && window.visualViewport.scale > 1) return;
      if (Math.abs(dx) > 44 && Math.abs(dx) > 1.5 * Math.abs(dy)) {
        showPhoto(current + (dx < 0 ? 1 : -1));
      }
    }, { passive: true });

    lightbox.querySelector('[data-lightbox-close]').addEventListener('click', function () { lightbox.close(); });
    lightbox.addEventListener('click', function (event) {
      if (event.target === lightbox) lightbox.close();
    });
    lightbox.addEventListener('close', function () {
      document.documentElement.classList.remove('gallery-open');
      startPoint = null;
      slot.replaceChildren();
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

  // The full course demonstration plays in view. A visitor's pause takes priority.
  var film = document.querySelector('.training-film video');
  if (film) {
    var toggleFilm = film.parentElement.querySelector('button');
    var inView = !('IntersectionObserver' in window);
    var manualPlay = null;
    film.muted = true;
    film.controls = false;
    toggleFilm.hidden = false;
    var reflectPlayback = function () {
      toggleFilm.classList.toggle('is-playing', !film.paused);
      toggleFilm.setAttribute('aria-label', film.paused ? 'Redă demonstrația' : 'Pauză demonstrație');
    };
    var syncFilm = function () {
      var shouldPlay = manualPlay === null ? motion.matches && 'IntersectionObserver' in window : manualPlay;
      if (!inView || document.hidden || !shouldPlay) {
        film.pause();
      } else if (film.paused) {
        var request = film.play();
        if (request) request.catch(reflectPlayback);
      }
    };
    film.addEventListener('play', reflectPlayback);
    film.addEventListener('pause', reflectPlayback);
    toggleFilm.addEventListener('click', function () {
      manualPlay = film.paused;
      if (manualPlay) inView = true;
      syncFilm();
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        inView = entries[entries.length - 1].intersectionRatio >= 0.2;
        syncFilm();
      }, { threshold: [0, 0.2] }).observe(film);
    }
    document.addEventListener('visibilitychange', syncFilm);
    if (motion.addEventListener) motion.addEventListener('change', function () {
      if (manualPlay !== false) manualPlay = null;
      syncFilm();
    });
  }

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
