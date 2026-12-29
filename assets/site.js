/* Atelierul de Sprâncene Adela Czitron · Lightweight Interactive UI (0 dependencies) */
(function () {
  'use strict';

  // Clamp month-end dates, e.g. 31 August to the last day of February.
  function preferenceExpiry() {
    var until = new Date();
    var day = until.getUTCDate();
    until.setUTCMonth(until.getUTCMonth() + 7, 0);
    until.setUTCDate(Math.min(day, until.getUTCDate()));
    return until.getTime();
  }


(function () {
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

  // Google embeds are optional. A deep link, scrolling or dismissing the dialog never grants access.
  (function () {
    var dialog = document.querySelector('[data-cookie-dialog]');
    if (!dialog || typeof dialog.showModal !== 'function') return;
    var key = 'adela.maps.v1';
    var tour = document.querySelector('[data-tour]');
    var stage = tour && tour.querySelector('.tour-stage');
    var start = tour && tour.querySelector('.tour-start');
    var views = tour && tour.querySelectorAll('[data-scene]');
    var external = tour && tour.querySelector('.tour-external');
    var hint = tour && tour.querySelector('.tour-hint');
    var initialHint = hint && hint.textContent;
    var status = dialog.querySelector('[data-cookie-status]');
    var deny = dialog.querySelector('[data-cookie-deny]');
    var feedback = document.querySelector('[data-cookie-feedback]');
    var memory = null, pending = null, expiryTimer, feedbackTimer;

    function read() {
      var pref = memory;
      if (!pref) {
        try { pref = JSON.parse(localStorage.getItem(key)); } catch (_) { return null; }
      }
      if (!pref || typeof pref.maps !== 'boolean' || !Number.isSafeInteger(pref.expires)) return null;
      if (pref.expires <= Date.now()) {
        memory = null;
        try { localStorage.removeItem(key); } catch (_) {}
        return null;
      }
      return pref;
    }

    function resetMap() {
      if (!tour) return;
      if (!start.isConnected) stage.replaceChildren(start);
      views.forEach(function (link) { link.removeAttribute('aria-current'); });
      external.hidden = true;
      hint.textContent = initialHint;
    }

    function sync() {
      clearTimeout(expiryTimer);
      var pref = read();
      if (!pref || !pref.maps) resetMap();
      if (pref) expiryTimer = setTimeout(sync, Math.min(2147483000, pref.expires - Date.now() + 1));
      status.textContent = !pref ? 'Google Maps este oprit.' :
        (pref.maps ? 'Google Maps este permis.' : 'Ați refuzat încărcarea hărții.');
      deny.textContent = pref && pref.maps ? 'Retrag acordul' : 'Refuz';
    }

    function ask(view) {
      pending = view;
      sync();
      dialog.showModal();
    }

    function decide(allowed) {
      var pref = { maps: allowed, expires: preferenceExpiry() };
      memory = null;
      try { localStorage.setItem(key, JSON.stringify(pref)); }
      catch (_) {
        memory = pref;
        try { localStorage.removeItem(key); } catch (_) {}
      }
      var target = pending;
      pending = null;
      dialog.close();
      sync();
      if (allowed && target) openView(target);
      feedback.textContent = (allowed ? 'Google Maps permis.' : 'Google Maps oprit.') +
        (memory ? ' Alegerea se aplică doar pe această pagină.' : ' Preferință salvată.');
      feedback.hidden = false;
      clearTimeout(feedbackTimer);
      feedbackTimer = setTimeout(function () { feedback.hidden = true; }, 3600);
    }

    function openView(view) {
      var pref = read();
      if (!pref || !pref.maps) { ask(view); return; }
      var moveFocus = document.activeElement === start;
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
      if (moveFocus) view.focus({ preventScroll: true });
    }

    document.querySelectorAll('[data-cookie-settings], [data-cookie-open]').forEach(function (el) {
      el.hidden = false;
      if (el.hasAttribute('data-cookie-open')) el.addEventListener('click', function () { ask(null); });
    });
    dialog.querySelector('[data-cookie-close]').addEventListener('click', function () { dialog.close(); });
    dialog.querySelector('[data-cookie-allow]').addEventListener('click', function () { decide(true); });
    deny.addEventListener('click', function () { decide(false); });
    window.addEventListener('storage', function (e) {
      if (e.key === key || e.key === null) { memory = null; sync(); }
    });
    window.addEventListener('pageshow', sync);
    document.addEventListener('visibilitychange', function () { if (!document.hidden) sync(); });
    sync();
    if (!tour) return;
    function selectView(event) {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      openView(event.currentTarget === start ? views[0] : event.currentTarget);
    }
    start.addEventListener('click', selectView);
    views.forEach(function (view) { view.addEventListener('click', selectView); });
    function openLinkedTour() {
      var pref = read();
      if (window.location.hash === '#tur-360' && start.isConnected && pref && pref.maps) openView(views[0]);
    }
    window.addEventListener('hashchange', openLinkedTour);
    openLinkedTour();
  })();

  // Keep the first six Instagram covers and their original links without JS.
  var social = document.getElementById('instagram');
  if (social) {
    var expandPosts = social.querySelector('.ig-toggle');
    var topics = social.querySelector('#ig-topics');
    var posts = social.querySelectorAll('.ig-post');
    var previewCount = social.querySelectorAll('.ig-post:not([hidden])').length;
    var postActions = social.querySelector('.ig-bottom');
    var showPosts = function (expanded, topic) {
      expandPosts.setAttribute('aria-expanded', String(expanded));
      topics.hidden = postActions.hidden = !expanded;
      topics.querySelectorAll('button').forEach(function (button) {
        button.setAttribute('aria-pressed', String(button.dataset.topic === topic));
      });
      posts.forEach(function (post, index) {
        post.hidden = expanded ? topic !== 'all' && post.dataset.topic !== topic : index >= previewCount;
      });
    };
    expandPosts.hidden = false;
    expandPosts.addEventListener('click', function () {
      showPosts(topics.hidden, 'all');
    });
    topics.addEventListener('click', function (event) {
      var filter = event.target.closest('button');
      if (filter) showPosts(true, filter.dataset.topic);
    });
    postActions.querySelector('button').addEventListener('click', function () {
      showPosts(false, 'all');
      expandPosts.focus({ preventScroll: true });
      social.scrollIntoView({ block: 'start' });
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

  // Keep the comparison slider gesture separate from choosing a procedure.
  var picker = document.querySelector('.result-picker');
  if (picker) {
    var comparisonGrid = picker.nextElementSibling;
    var examples = comparisonGrid.querySelectorAll('.ba-card');
    var choices = picker.querySelectorAll('button');
    var smallScreen = window.matchMedia('(max-width: 740px)');
    var activeExample = 0;
    var inFrame = false;
    var manual = false;

    // The underline is the timer. Stop it while a visitor compares photos.
    var updateRotation = function () {
      var play = smallScreen.matches && motion.matches && inFrame && !manual && !document.hidden;
      picker.classList.toggle('rotating', play);
    };
    var displayExamples = function () {
      picker.hidden = !smallScreen.matches;
      examples.forEach(function (example, index) {
        var selected = activeExample === index;
        example.inert = smallScreen.matches && !selected;
        example.classList.toggle('current-result', selected);
        choices[index].setAttribute('aria-pressed', String(selected));
      });
      updateRotation();
    };
    var selectExample = function (index) {
      if (index === activeExample) return;
      examples.forEach(function (example, i) {
        example.classList.toggle('previous-result', i === activeExample);
      });
      comparisonGrid.classList.toggle('slide-back', manual && index < activeExample);
      activeExample = index;
      displayExamples();
    };
    var takeControl = function () {
      if (!smallScreen.matches) return;
      manual = true;
      updateRotation();
    };
    if (choices.length === examples.length && smallScreen.addEventListener) {
      choices.forEach(function (choice, index) {
        choice.addEventListener('click', function () {
          takeControl();
          selectExample(index);
        });
      });
      picker.addEventListener('animationend', function (event) {
        if (event.animationName !== 'result-progress' || !picker.classList.contains('rotating')) return;
        selectExample((activeExample + 1) % examples.length);
      });
      [picker, comparisonGrid].forEach(function (area) {
        area.addEventListener('focusin', takeControl);
        area.addEventListener('pointerdown', function (event) {
          if (event.target.closest('input, button')) takeControl();
        });
        area.addEventListener('input', takeControl);
      });
      if ('IntersectionObserver' in window) {
        new IntersectionObserver(function (entries) {
          var entry = entries[entries.length - 1];
          inFrame = entry.intersectionRatio >= .3;
          if (!entry.isIntersecting && !comparisonGrid.matches(':focus-within') && !picker.matches(':focus-within')) {
            manual = false;
          }
          updateRotation();
        }, { threshold: [0, .3] }).observe(comparisonGrid);
      }
      document.addEventListener('visibilitychange', updateRotation);
      motion.addEventListener('change', updateRotation);
      smallScreen.addEventListener('change', displayExamples);
      displayExamples();
    }
  }

  // Follow links from the homepage straight into the selected syllabus.
  var offers = document.querySelectorAll('details.offer');
  var booking = document.querySelectorAll('[data-booking]');
  if (offers.length && booking.length) {
    var defaultRequest = booking[0].href;
    var activeOffer = function () {
      return Array.from(offers).find(function (item) {
        if (!item.open) return false;
        var bounds = item.getBoundingClientRect();
        return bounds.bottom > 76 && bounds.top < window.innerHeight;
      });
    };
    var matchBooking = function () {
      var active = activeOffer();
      var request = active && active.querySelector('[data-request]');
      booking.forEach(function (link) {
        link.href = request ? request.href : defaultRequest;
      });
    };
    var openSelection = function () {
      var item = document.getElementById(location.hash.slice(1));
      if (!item || !item.matches('details.offer')) return;
      item.open = true;
      item.scrollIntoView({ block: 'start', behavior: 'instant' });
    };
    offers.forEach(function (item) {
      item.addEventListener('toggle', function () {
        matchBooking();
        if (!item.open || !item.getClientRects().length) return;
        var top = item.getBoundingClientRect().top;
        if (top < 76 || top > window.innerHeight * .55) item.scrollIntoView({ block: 'start' });
      });
    });
    document.querySelectorAll('.advisor input').forEach(function (input) {
      input.addEventListener('change', matchBooking);
    });
    if ('IntersectionObserver' in window) {
      var offerObserver = new IntersectionObserver(matchBooking, { rootMargin: '-76px 0px 0px' });
      offers.forEach(function (item) { offerObserver.observe(item); });
    }
    window.addEventListener('hashchange', openSelection);
    openSelection();
  }

  // Optional mobile review controls. The full set stays visible without JS.
  var reviewButtons = document.querySelector('.review-controls');
  if (reviewButtons && document.querySelector('.hero')) {
    var reviews = document.querySelectorAll('#opinii > article');
    var mobileReviews = window.matchMedia('(max-width: 740px)');
    var currentReview = 0;
    var showReview = function () {
      reviewButtons.hidden = !mobileReviews.matches;
      reviews.forEach(function (review, index) {
        review.hidden = mobileReviews.matches && index !== currentReview;
      });
      reviewButtons.querySelector('span').textContent = (currentReview + 1) + ' / ' + reviews.length;
    };
    if (reviews.length > 1 && mobileReviews.addEventListener) {
      reviewButtons.querySelectorAll('button').forEach(function (button, index) {
        button.addEventListener('click', function () {
          currentReview = (currentReview + (index ? 1 : -1) + reviews.length) % reviews.length;
          showReview();
        });
      });
      mobileReviews.addEventListener('change', showReview);
      showReview();
    }
  }

  // 4. Gallery category filters
  var filterBtns = document.querySelectorAll('[data-filter-btn]');
  var galleryItems = document.querySelectorAll('[data-gallery-cat]');
  if (filterBtns.length && galleryItems.length) {
    var applyCategory = function (cat) {
      var selected = Array.from(filterBtns).find(function (btn) { return btn.dataset.filterBtn === cat; });
      if (!selected) selected = filterBtns[0];
      filterBtns.forEach(function (btn) {
        btn.classList.toggle('active', btn === selected);
        btn.setAttribute('aria-pressed', String(btn === selected));
      });
      var total = 0;
      galleryItems.forEach(function (card) {
        card.hidden = selected.dataset.filterBtn !== 'all' && selected.dataset.filterBtn !== card.dataset.galleryCat;
        if (!card.hidden) total++;
      });
      document.querySelector('[data-gallery-count]').textContent = total + ' fotografii';
    };
    filterBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var category = btn.dataset.filterBtn;
        if (btn.classList.contains('active')) return;
        history.pushState(null, '', location.pathname + location.search + (category === 'all' ? '' : '#' + category));
        applyCategory(category);
      });
    });
    var readFilter = function () { applyCategory(location.hash.slice(1)); };
    window.addEventListener('popstate', readFilter);
    readFilter();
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

  // Keep the three arches in sync without a JavaScript frame loop.
  var demos = document.querySelector('.section-servicii');
  if (demos && 'IntersectionObserver' in window) {
    var onScreen = false;
    var updateDemos = function () {
      var playing = motion.matches && onScreen && !document.hidden;
      demos.style.setProperty('--demo-state', playing ? 'running' : 'paused');
    };
    // A clipped "before" image must load before its wipe can begin. Each
    // pair becomes ready independently so one slow photo cannot block all three.
    demos.querySelectorAll('.arch-card-before').forEach(function (card) {
      var photos = Array.from(card.querySelectorAll('img'));
      var checkPair = function () {
        card.classList.toggle('demo-ready', photos.every(function (photo) {
          return photo.complete && photo.naturalWidth > 0;
        }));
      };
      photos.forEach(function (photo) {
        photo.addEventListener('load', checkPair);
        photo.addEventListener('error', checkPair);
      });
      checkPair();
    });
    new IntersectionObserver(function (entries) {
      onScreen = entries[entries.length - 1].isIntersecting;
      updateDemos();
    }).observe(demos.querySelector('.arch-cards-grid'));
    document.addEventListener('visibilitychange', updateDemos);
    motion.addEventListener('change', updateDemos);
    updateDemos();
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
      if (smallScreen && smallScreen.matches && comparisonGrid.contains(card)) return;
      if (!motion.matches || card.matches(':focus-within, :target')) return;
      card.style.setProperty('--reveal-delay', Math.min(col++, 3) * 55 + 'ms');
      card.classList.add('entered');
    });
  }, { threshold: 0.06 });
  document.querySelectorAll('.arch-card, .academy-col, .reviews-editorial-grid .review-card-google, .ba-card, .post-card').forEach(function (card) {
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

// WSOD statistics and Google Maps have independent choices and expirations.
(function () {
  'use strict';
  const panel = document.getElementById('atelier-stats');
  if (!panel) return;
  const key = 'adela.stats.v1';
  const mapSettings = panel.querySelector('[data-stats-map]');
  const state = panel.querySelector('[data-stats-state]');
  const allow = panel.querySelector('[data-stats-allow]');
  const deny = panel.querySelector('[data-stats-deny]');
  const canonical = document.querySelector('link[rel="canonical"]');
  const publicPath = canonical && new URL(canonical.href).pathname;
  const onSite = ['atelieruldesprancene.ro', 'www.atelieruldesprancene.ro'].includes(location.hostname);
  const api = 'https://wsod.cloud/api/public/pulse-hit';
  let inMemory, expiry, started = 0, depth = 0, sent = false, opener;

  function choice() {
    let pref = inMemory;
    if (!pref) {
      try { pref = JSON.parse(localStorage.getItem(key)); } catch (_) { return null; }
    }
    if (!pref || typeof pref.allow !== 'boolean' || !Number.isSafeInteger(pref.expires)) return null;
    if (pref.expires <= Date.now()) {
      inMemory = null;
      try { localStorage.removeItem(key); } catch (_) {}
      return null;
    }
    return pref;
  }

  function send(event, extra) {
    if (!onSite || !publicPath || !choice()?.allow) return;
    fetch(api, {
      method: 'POST', credentials: 'omit', referrerPolicy: 'no-referrer', keepalive: true,
      headers: { 'Content-Type': 'text/plain' },
      body: JSON.stringify({s: 'adela-czitron', e: event, p: publicPath, ...extra})
    }).catch(() => {});
  }

  function measure() {
    if (!started) return;
    const max = document.documentElement.scrollHeight - innerHeight;
    if (max > 0) depth = Math.max(depth, Math.min(100, Math.round(scrollY * 100 / max)));
  }

  function leave() {
    if (!started) return;
    measure();
    const seconds = Math.round((Date.now() - started) / 1000);
    started = 0;
    if (seconds > 0) send('leave', {d: seconds, sc: depth});
  }

  function refresh() {
    clearTimeout(expiry);
    const pref = choice();
    if (pref) expiry = setTimeout(refresh, Math.min(2147483000, pref.expires - Date.now() + 1));
    panel.hidden = !!pref || location.pathname.includes('/politica-de-confidentialitate/');
    mapSettings.hidden = state.hidden = true;
    if (!pref?.allow) { started = 0; depth = 0; return; }
    if (sent || document.hidden || !publicPath || !onSite) return;
    sent = true;
    started = Date.now();
    let source = '';
    try {
      const url = new URL(document.referrer);
      if (['http:', 'https:'].includes(url.protocol)) source = url.protocol + '//' + url.hostname;
    } catch (_) {}
    send('view', {r: source});
  }

  function decide(accepted) {
    const value = {allow: accepted, expires: preferenceExpiry()};
    inMemory = null;
    try { localStorage.setItem(key, JSON.stringify(value)); }
    catch (_) { inMemory = value; try { localStorage.removeItem(key); } catch (_) {} }
    refresh();
    if (inMemory) {
      const note = document.querySelector('[data-cookie-feedback]');
      note.textContent = 'Browserul nu a putut salva alegerea. Se aplică doar pe această pagină.';
      note.hidden = false;
      setTimeout(() => { note.hidden = true; }, 4200);
    }
    if (opener) { opener.focus({preventScroll: true}); opener = null; }
  }

  document.querySelectorAll('[data-stats-open]').forEach(button => {
    button.closest('[data-cookie-settings]').hidden = false;
    button.addEventListener('click', () => {
      opener = button;
      const pref = choice();
      state.textContent = pref?.allow ? 'Colectarea statisticilor este activată.' : 'Colectarea statisticilor este dezactivată.';
      deny.textContent = pref?.allow ? 'Retrag acordul' : 'Refuz';
      panel.hidden = state.hidden = false;
      mapSettings.hidden = typeof document.querySelector('[data-cookie-dialog]')?.showModal !== 'function';
      deny.focus({preventScroll: true});
    });
  });
  allow.addEventListener('click', () => decide(true));
  deny.addEventListener('click', () => decide(false));
  panel.addEventListener('keydown', e => {
    if (e.key === 'Escape' && opener) { refresh(); opener.focus({preventScroll: true}); opener = null; }
  });
  window.addEventListener('storage', e => {
    if (e.key === key || e.key === null) { inMemory = null; refresh(); }
  });
  window.addEventListener('pageshow', refresh);
  window.addEventListener('pagehide', leave);
  document.addEventListener('visibilitychange', () => { if (document.hidden) leave(); else refresh(); });
  window.addEventListener('scroll', measure, {passive: true});
  document.addEventListener('click', e => {
    const a = e.target.closest?.('a[href]');
    if (!a || !e.isTrusted || e.defaultPrevented) return;
    if (a.protocol === 'tel:') send('call', {lb: 'Telefon'});
    else if (['wa.me', 'api.whatsapp.com'].includes(a.hostname)) send('lead', {lb: 'WhatsApp'});
  });
  refresh();
})();
})();
