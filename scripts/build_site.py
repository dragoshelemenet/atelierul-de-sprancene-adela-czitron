#!/usr/bin/env python3
"""Static multi-page SEO & GEO site builder for Atelierul de Sprâncene Adela Czitron (Pitești)."""
import html
import json
from pathlib import Path
from urllib.parse import quote
from content_data import COURSES, BLOG_POSTS, BRAND, GALLERY_ITEMS, REAL_REVIEWS, REPO_NAME, SITE_URL

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = json.loads((ROOT / "assets" / "media-manifest.json").read_text(encoding="utf-8"))

NAV_ITEMS = [
    ("Acasă", ""),
    ("Servicii", "servicii/"),
    ("Cursuri Academie", "cursuri-academie/"),
    ("Galerie", "galerie/"),
    ("Blog", "blog/"),
    ("Recenzii", "recenzii/"),
    ("Cum ajung", "cum-ajung/"),
    ("Contact", "contact/"),
]


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def prefix_for(slug_path: str) -> str:
    if not slug_path:
        return ""
    parts = [p for p in slug_path.strip("/").split("/") if p]
    return "../" * len(parts)


def href_to(target_slug: str, current_slug: str) -> str:
    p = prefix_for(current_slug)
    if not target_slug:
        return p if p else "./"
    return f"{p}{target_slug}"


def render_img(
    media_slug: str,
    alt: str,
    current_slug: str,
    priority: bool = False,
    sizes: str = "(max-width: 760px) 92vw, 380px",
    cls: str = "",
) -> str:
    item = MANIFEST[media_slug]
    p = prefix_for(current_slug)
    s760 = item["760w"]
    s1200 = item["1200w"]
    v = "?v=6"
    src = f"{p}{s760['file']}{v}"
    srcset = f"{p}{s760['file']}{v} {s760['w']}w, {p}{s1200['file']}{v} {s1200['w']}w"
    load_attr = 'fetchpriority="high" decoding="async"' if priority else 'loading="lazy" decoding="async"'
    cls_attr = f' class="{esc(cls)}"' if cls else ""
    return (
        f'<img src="{esc(src)}" srcset="{esc(srcset)}" sizes="{esc(sizes)}" '
        f'width="{s760["w"]}" height="{s760["h"]}" alt="{esc(alt)}" {load_attr}{cls_attr}>'
    )


def base_org_graph() -> list:
    return [
        {
            "@type": ["BeautySalon", "HealthAndBeautyBusiness", "LocalBusiness"],
            "@id": f"{SITE_URL}#salon",
            "name": BRAND["name"],
            "alternateName": "Adela Czitron Atelierul de Sprâncene Pitești",
            "url": SITE_URL,
            "image": f"{SITE_URL}assets/brand/og-cover.jpg",
            "logo": f"{SITE_URL}assets/brand/icon-512.png",
            "description": "Atelier specializat în stilizarea naturală a sprâncenelor, tonare, laminare sprâncene, laminare gene Korean Lash Lift și cursuri fizice individuale 1-la-1 în Pitești.",
            "telephone": BRAND["phone_e164"],
            "priceRange": "$$",
            "address": {
                "@type": "PostalAddress",
                "streetAddress": BRAND["street"],
                "addressLocality": BRAND["city"],
                "addressRegion": BRAND["county"],
                "postalCode": BRAND["postal_code"],
                "addressCountry": "RO",
            },
            "hasMap": BRAND["maps_url"],
            "geo": {
                "@type": "GeoCoordinates",
                "latitude": float(BRAND["geo_lat"]),
                "longitude": float(BRAND["geo_lng"]),
            },
            "areaServed": [
                {"@type": "City", "name": "Pitești"},
                {"@type": "AdministrativeArea", "name": "Argeș"},
            ],
            "sameAs": [
                BRAND["instagram_url"],
                BRAND["threads_url"],
                BRAND["firmadeaur_url"],
            ],
            "founder": {"@id": f"{SITE_URL}#adela-czitron"},
            "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": BRAND["rating_value"],
                "bestRating": "5",
                "worstRating": "1",
                "reviewCount": BRAND["rating_count"],
            },
        },
        {
            "@type": "Person",
            "@id": f"{SITE_URL}#adela-czitron",
            "name": BRAND["person"],
            "jobTitle": BRAND["role"],
            "image": f"{SITE_URL}{MANIFEST['adela-czitron-hero-portrait']['1200w']['file']}",
            "worksFor": {"@id": f"{SITE_URL}#salon"},
            "knowsAbout": [
                "Stilizare sprâncene adaptată fizionomiei",
                "Laminare sprâncene",
                "Laminare gene tehnica coreeană (Korean Lash Lift)",
                "Colorimetrie și tonare chimică sprâncene",
                "Rarefiere mecanică a sprâncenelor",
                "Vopsire cu henna sau vopsea chimică",
                "Cursuri individuale 1-la-1 brow artist",
            ],
            "sameAs": [BRAND["instagram_url"], BRAND["threads_url"]],
        },
    ]


def build_json_ld(
    slug_path: str,
    title: str,
    desc: str,
    breadcrumbs: list,
    faqs: list = None,
    extra_nodes: list = None,
    include_reviews: bool = False,
) -> str:
    page_url = f"{SITE_URL}{slug_path}"
    graph = base_org_graph()
    if include_reviews:
        graph[0]["review"] = [
            {
                "@type": "Review",
                "author": {"@type": "Person", "name": r["author"]},
                "reviewRating": {"@type": "Rating", "ratingValue": str(r["rating"]), "bestRating": "5"},
                "reviewBody": r["quote"],
            }
            for r in REAL_REVIEWS
        ]

    graph.append(
        {
            "@type": "WebSite",
            "@id": f"{SITE_URL}#website",
            "url": SITE_URL,
            "name": BRAND["name"],
            "inLanguage": "ro",
            "publisher": {"@id": f"{SITE_URL}#salon"},
        }
    )

    graph.append(
        {
            "@type": "WebPage",
            "@id": f"{page_url}#webpage",
            "url": page_url,
            "name": title,
            "description": desc,
            "inLanguage": "ro",
            "isPartOf": {"@id": f"{SITE_URL}#website"},
            "about": {"@id": f"{SITE_URL}#salon"},
            "datePublished": BRAND["date_published"],
            "dateModified": BRAND["date_published"],
            "speakable": {
                "@type": "SpeakableSpecification",
                "cssSelector": ["h1", ".quick-answer-box", ".hero-lead"],
            },
        }
    )

    if breadcrumbs:
        graph.append(
            {
                "@type": "BreadcrumbList",
                "@id": f"{page_url}#breadcrumbs",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": idx + 1,
                        "name": b_name,
                        "item": f"{SITE_URL}{b_slug}",
                    }
                    for idx, (b_name, b_slug) in enumerate(breadcrumbs)
                ],
            }
        )

    if extra_nodes:
        graph.extend(extra_nodes)

    if faqs:
        graph.append(
            {
                "@type": "FAQPage",
                "@id": f"{page_url}#faq",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in faqs
                ],
            }
        )

    payload = {"@context": "https://schema.org", "@graph": graph}
    return json.dumps(payload, ensure_ascii=False, separators=(",", ":"))


def render_faqs_html(faqs: list, heading: str = "Întrebări frecvente") -> str:
    items_html = []
    for idx, (q, a) in enumerate(faqs):
        items_html.append(
            f'<details class="clean-acc">'
            f"<summary>{esc(q)}</summary>"
            f'<div class="acc-body"><p>{esc(a)}</p></div>'
            f"</details>"
        )
    return (
        '<section class="section section-alt">'
        '<div class="container">'
        f'<div class="section-header section-header-split"><h2>{esc(heading)}</h2><p>Răspunsuri clare din practica zilnică a atelierului din Pitești.</p></div>'
        f'<div class="details-stack">{"".join(items_html)}</div>'
        "</div></section>"
    )


def render_ba_slider(
    before_slug: str,
    after_slug: str,
    title: str,
    caption: str,
    current_slug: str,
) -> str:
    img_after = render_img(after_slug, f"După: {title}", current_slug, sizes="(max-width: 760px) 92vw, 360px")
    img_before = render_img(before_slug, f"Înainte: {title}", current_slug, sizes="(max-width: 760px) 92vw, 360px")
    return f"""<article class="ba-card">
  <div class="ba-stage" data-ba-slider>
    {img_after}
    <div class="ba-before-wrap">{img_before}</div>
    <div class="ba-divider"><span class="ba-knob" aria-hidden="true">↔</span></div>
    <span class="ba-tag ba-tag-before">Înainte</span>
    <span class="ba-tag ba-tag-after">După</span>
    <input type="range" class="ba-range" min="5" max="95" value="50" aria-label="Compară înainte și după pentru {esc(title)}">
  </div>
  <div class="ba-caption">
    <h3>{esc(title)}</h3>
    <p>{esc(caption)}</p>
  </div>
</article>"""


def render_lightbox():
    return """<dialog class="lightbox" data-lightbox aria-label="Galerie foto">
    <div class="lightbox-inner">
      <div class="lightbox-bar">
        <span data-lightbox-count></span>
        <button type="button" class="lightbox-close" data-lightbox-close autofocus>Închide <span aria-hidden="true">×</span></button>
      </div>
      <div class="lightbox-stage" data-lightbox-slot></div>
      <div class="lightbox-controls">
        <button type="button" data-step="-1" aria-label="Fotografia anterioară">←</button>
        <div class="lightbox-caption" aria-live="polite" aria-atomic="true" data-lightbox-cap></div>
        <button type="button" data-step="1" aria-label="Fotografia următoare">→</button>
      </div>
    </div>
  </dialog>"""


def render_shell(
    slug_path: str,
    title: str,
    desc: str,
    body_html: str,
    json_ld: str,
    active_nav: str = "",
    noindex: bool = False,
    og_image_rel: str = "assets/brand/og-cover.jpg",
) -> str:
    p = prefix_for(slug_path)
    canonical = f"{SITE_URL}{slug_path}"
    robots_val = "noindex,follow" if noindex else "index,follow,max-image-preview:large"
    og_img_abs = f"{SITE_URL}{og_image_rel}"

    nav_links = []
    for label, target in NAV_ITEMS:
        curr = ' aria-current="page"' if target == active_nav else ""
        nav_links.append(f'<a href="{esc(href_to(target, slug_path))}"{curr}>{esc(label)}</a>')

    hreflang_tags = ""
    if not noindex:
        hreflang_tags = (
            f'<link rel="canonical" href="{esc(canonical)}">'
            f'<link rel="alternate" hreflang="ro" href="{esc(canonical)}">'
            f'<link rel="alternate" hreflang="x-default" href="{esc(canonical)}">'
        )

    wa_programare = f"{BRAND['whatsapp_url']}?text=Bun%C4%83%2C%20Adela!%20A%C8%99%20dori%20o%20programare%20sau%20detalii%20despre%20cursuri%20%C3%AEn%20Pite%C8%99ti."

    return f"""<!doctype html>
<html lang="ro">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#F5EFE8">
  <meta name="color-scheme" content="light">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="robots" content="{robots_val}">
  {hreflang_tags}
  <meta property="og:type" content="website">
  <meta property="og:locale" content="ro_RO">
  <meta property="og:site_name" content="{esc(BRAND['name'])}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta property="og:image" content="{esc(og_img_abs)}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Adela Czitron, Atelierul de Sprâncene și Cursuri 1-la-1 Pitești">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{esc(og_img_abs)}">
  <meta name="geo.region" content="RO-AG">
  <meta name="geo.placename" content="Pitești">
  <meta name="geo.position" content="{BRAND['geo_lat']},{BRAND['geo_lng']}">
  <meta name="ICBM" content="{BRAND['geo_lat']}, {BRAND['geo_lng']}">
  <link rel="icon" href="{p}assets/brand/favicon.png" type="image/png" sizes="64x64">
  <link rel="icon" href="{p}favicon.ico" sizes="32x32">
  <link rel="apple-touch-icon" href="{p}assets/brand/apple-touch-icon.png">
  <link rel="manifest" href="{p}site.webmanifest">
  <link rel="alternate" type="application/rss+xml" title="Blog Atelierul de Sprâncene Adela Czitron" href="{p}feed.xml">
  <link rel="preload" as="font" type="font/woff2" href="{p}assets/fonts/AdelaDisplay.woff2?v=4" crossorigin>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" media="print" onload="this.media='all'">
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap"></noscript>
  <link rel="stylesheet" href="{p}assets/site.css?v=41">
  <script type="application/ld+json">{json_ld}</script>
</head>
<body>
  <a class="skip-link" href="#continut">Sari la conținutul principal</a>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand-logo" href="{esc(href_to('', slug_path))}" aria-label="Adela Czitron Atelierul de Sprâncene, pagina principală">
        <img class="brand-arch-icon" src="{p}assets/brand/logo-ac.webp" width="44" height="44" alt="Logo Adela Czitron" decoding="sync">
        <span class="brand-text">
          <span class="brand-name">ADELA CZITRON</span>
          <span class="brand-sub"><span>ATELIERUL</span><span>DE</span><span>SPRÂNCENE</span></span>
        </span>
      </a>
      <nav id="main-nav" class="main-nav" aria-label="Meniu principal" data-main-nav>
        {"".join(nav_links)}
      </nav>
      <div class="header-actions">
        <a class="btn btn-primary btn-sm header-cta-desktop" href="{esc(wa_programare)}" target="_blank" rel="noopener noreferrer">PROGRAMĂRI<span class="cta-city"> • PITEȘTI</span></a>
        <button class="nav-toggle" type="button" aria-label="Deschide meniul" aria-controls="main-nav" aria-expanded="false" data-nav-toggle>
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
            <line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/>
          </svg>
        </button>
      </div>
    </div>
  </header>

  <main id="continut">
    {body_html}
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-minimal-row">
        <div class="footer-min-col">
          <div class="footer-brand-row">
            <img src="{p}assets/brand/logo-ac-light.webp" width="32" height="32" alt="Logo Adela Czitron" class="footer-brand-logo" loading="lazy">
            <div>
              <div class="footer-title">ADELA CZITRON</div>
              <p class="footer-min-sub">Atelierul de Sprâncene • Pitești</p>
            </div>
          </div>
        </div>
        <div class="footer-min-col">
          <p><a href="{esc(BRAND['maps_url'])}" target="_blank" rel="noopener noreferrer">Str. Ana Ipătescu nr. 2, Pitești</a></p>
          <p><a href="{esc(href_to('cum-ajung/', slug_path))}#tur-360">Tur 360° • Google Maps</a></p>
          <p><a href="tel:{BRAND['phone_e164']}">{esc(BRAND['phone_display'])}</a> • <a href="{esc(wa_programare)}" target="_blank" rel="noopener noreferrer">WhatsApp</a></p>
        </div>
        <div class="footer-min-col footer-min-right">
          <p><a href="{esc(BRAND['instagram_url'])}" target="_blank" rel="noopener noreferrer">{esc(BRAND['instagram_handle'])}</a></p>
          <p>Ambasador {esc(BRAND['ambassador_brand'])} • Cod: <strong>{esc(BRAND['ambassador_code'])}</strong></p>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 Atelierul de Sprâncene Adela Czitron • <a href="{esc(href_to('politica-de-confidentialitate/', slug_path))}">Confidențialitate</a> • <a href="{esc(href_to('termeni-si-conditii/', slug_path))}">Termeni</a></span>
        <span>Design &amp; SEO: <a href="https://wsod.cloud/" target="_blank" rel="sponsored nofollow">wsod.cloud</a></span>
      </div>
    </div>
  </footer>

  <div class="mobile-sticky-bar" aria-label="Contact rapid pe mobil">
    <a class="btn btn-outline" href="tel:{BRAND['phone_e164']}">Sună: {esc(BRAND['phone_display'])}</a>
    <a class="btn btn-primary" href="{esc(wa_programare)}" target="_blank" rel="noopener noreferrer">WhatsApp Rapid</a>
  </div>

{render_lightbox() if 'class="gallery-item"' in body_html else ""}

  <script defer src="{p}assets/site.js?v=12"></script>
</body>
</html>
"""


def write_page(slug_path: str, content: str):
    out_file = ROOT / slug_path / "index.html" if slug_path else ROOT / "index.html"
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(content, encoding="utf-8")


def course_price(course):
    return f"{course['price']:,} lei".replace(",", ".")


def course_message(course):
    return f"Bună, Adela! Ce date ai disponibile pentru cursul individual «{course['name']}» în Pitești?"


def render_finder_widget() -> str:
    choices = [
        {
            "label": course["label"],
            "title": course["name"],
            "desc": f"{course['duration']} • {course['hours']} • {course_price(course)}. {course['summary']}",
            "msg": course_message(course),
        }
        for course in COURSES
    ]
    return f"""<section class="section">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">ALEGE POTRIVIT PENTRU TINE</span>
      <h2>Ce procedură sau curs ți se potrivește?</h2>
      <p>Selectează ce îți dorești și primești pe loc recomandarea din atelier împreună cu mesajul pregătit pentru WhatsApp.</p>
    </div>
    <div class="finder-box" data-finder data-courses="{esc(json.dumps(choices, ensure_ascii=False))}">
      <div class="finder-grid">
        <div class="finder-field">
          <label for="finder-goal">1. Ce te interesează în atelier?</label>
          <select id="finder-goal" data-finder-goal>
            <option value="salon">Programare în salon (Sprâncene sau Gene)</option>
            <option value="curs">Curs fizic individual 1-la-1 cu Adela în Pitești</option>
          </select>
        </div>
        <div class="finder-field">
          <label for="finder-detail">2. Alege situația ta actuală:</label>
          <select id="finder-detail" data-finder-detail></select>
        </div>
      </div>
      <div class="finder-result">
        <div class="finder-result-text">
          <strong data-finder-title>Recomandare: Laminare &amp; Arhitectură Sprâncene</strong>
          <span data-finder-desc>Așezăm firele în direcția firească, corectăm simetria pe fizionomia ta și hrănim firul fără aspect rigid.</span>
        </div>
        <a class="btn btn-primary" href="https://wa.me/40785697475" target="_blank" rel="noopener noreferrer" data-finder-wa>Trimite pe WhatsApp</a>
      </div>
    </div>
  </div>
</section>"""


def render_reviews_block(current_slug: str, show_more_link: bool = True, open_editorial: bool = False) -> str:
    google_g = '<svg class="google-g-badge" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="#4285F4" d="M21.8 12.23c0-.72-.06-1.41-.18-2.07H12v3.92h5.5a4.7 4.7 0 0 1-2.04 3.08v2.56h3.3c1.93-1.78 3.04-4.4 3.04-7.49z"/><path fill="#34A853" d="M12 22c2.76 0 5.07-.91 6.76-2.48l-3.3-2.56c-.91.61-2.08.98-3.46.98-2.66 0-4.91-1.8-5.72-4.21H2.87v2.64A10.2 10.2 0 0 0 12 22z"/><path fill="#FBBC05" d="M6.28 13.73a6.12 6.12 0 0 1 0-3.9V7.19H2.87a10.2 10.2 0 0 0 0 9.18l3.41-2.64z"/><path fill="#EA4335" d="M12 5.62c1.5 0 2.85.52 3.91 1.53l2.93-2.93C17.06 2.57 14.76 1.56 12 1.56A10.2 10.2 0 0 0 2.87 7.19l3.41 2.64C7.09 7.42 9.34 5.62 12 5.62z"/></svg>'
    cards = []
    for r in REAL_REVIEWS:
        initial = esc(r["author"][0].upper())
        cards.append(
            f'<article class="review-card review-card-google">'
            f'<blockquote class="review-quote">„{esc(r["quote"])}”</blockquote>'
            f'<div class="review-google-foot">'
            f'<div class="review-avatar" aria-hidden="true">{initial}</div>'
            f'<div class="review-meta"><strong>{esc(r["author"])}</strong><span class="review-stars-mini" aria-label="5 din 5 stele">★★★★★</span></div>'
            f"{google_g}"
            f"</div></article>"
        )
    more_btn = ""
    if show_more_link:
        more_btn = (
            f'<div style="text-align:center;margin-top:26px">'
            f'<a class="post-link" href="{esc(href_to("recenzii/", current_slug))}">Vezi toate recenziile pe Google Maps (11 recenzii) →</a>'
            f"</div>"
        )
    return f"""<section class="section section-card-bg" id="recenzii">
  <div class="container">
    <div class="section-header section-header-split">
      <div>
        <div class="reviews-eyebrow">5.0 <span class="stars-gold" aria-label="5 din 5 stele">★★★★★</span> • 11 RECENZII GOOGLE MAPS</div>
        <h2>Ce spun clientele noastre</h2>
      </div>
      {f'<a class="section-side-link" href="{esc(href_to("recenzii/", current_slug))}">Toate recenziile Google Maps →</a>' if show_more_link else ''}
    </div>
    <div class="reviews-editorial-grid">{"".join(cards)}</div>
  </div>
</section>"""


# ==============================================================================
# 1. HOMEPAGE (/)
# ==============================================================================
def build_home():
    slug = ""
    title = "Adela Czitron Pitești | Atelierul de Sprâncene & Cursuri 1-la-1"
    desc = "Atelierul de Sprâncene Adela Czitron în Pitești (Str. Ana Ipătescu nr. 2): stilizare, tonare, laminare sprâncene, Korean Lash Lift și cursuri 1-la-1."
    faqs = [
        (
            "Unde se află Atelierul de Sprâncene Adela Czitron în Pitești?",
            "Atelierul se află în Pitești, pe Strada Ana Ipătescu nr. 2, bloc 2, scara A, apartament 1, cod poștal 110001. Lucrăm pe bază de programare la numărul 0785 697 475 sau pe WhatsApp.",
        ),
        (
            "Cum se desfășoară cursurile fizice susținute de Adela Czitron?",
            "Toate cursurile sunt 100% individuale (1-la-1) în atelierul din Pitești, atât pentru începătoare cât și pentru specialiste care vor perfecționare pe o temă aleasă: stilizare, colorimetrie, tonare, henna, laminare sprâncene sau Korean Lash Lift.",
        ),
        (
            "Ce diferență este între laminarea coreeană de gene (Korean Lash Lift) și laminarea clasică?",
            "Tehnica Korean Lash Lift ridică genele chiar de la baza pleoapei cu soluții blânde, oferă un efect care durează până la 7 săptămâni și prinde foarte bine inclusiv pe genele mici, drepte sau țepoase.",
        ),
        (
            "Pot deschide culoarea sprâncenelor dacă mi-am vopsit părul mai deschis?",
            "Da. Realizăm o deschidere chimică blândă (tonare controlată, nu decolorare agresivă), prin care îmblânzim sprâncenele prea închise și le aducem în armonie cu nuanța părului din cap.",
        ),
    ]

    post_cards = []
    for post in BLOG_POSTS[:3]:
        p_slug = f"blog/{post['slug']}/"
        post_cards.append(
            f'<article class="post-card">'
            f'<a href="{esc(href_to(p_slug, slug))}" class="post-card-img">'
            f'{render_img(post["hero_img"], post["title"], slug, sizes="(max-width: 760px) 92vw, 360px")}'
            f"</a>"
            f'<div class="post-card-body">'
            f'<span class="post-tag">{esc(post["tag"])} • {esc(post["read_min"])}</span>'
            f'<h3><a href="{esc(href_to(p_slug, slug))}">{esc(post["title"])}</a></h3>'
            f'<p>{esc(post["excerpt"])}</p>'
            f'<a class="post-link" href="{esc(href_to(p_slug, slug))}">Citește articolul complet →</a>'
            f"</div></article>"
        )

    body = f"""
<section class="hero">
  <picture>
    <source media="(max-width: 740px)" srcset="assets/images/blank.webp">
    <source media="(min-width: 741px)" srcset="assets/images/hero-plaster-desktop-1024w.webp 1024w, assets/images/hero-plaster-desktop-1600w.webp 1600w" sizes="100vw" type="image/webp">
    <img src="assets/images/hero-plaster-desktop-1600w.webp" width="1600" height="900" alt="Adela Czitron, Trainer Brow Artist și fondatoare Atelierul de Sprâncene Pitești, în nișa arhitecturală din travertin" class="hero-bg-img" fetchpriority="high" decoding="sync">
  </picture>
  <div class="hero-scrim" aria-hidden="true"></div>
  <div class="container hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">TRAINER SPRÂNCENE &amp; LAMINARE • PITEȘTI</p>
      <h1>
        <span class="hero-title-main">ADELA CZITRON</span>
        <span class="hero-title-sub">Atelierul de <span class="hero-signature">Sprâncene<svg viewBox="0 0 180 20" aria-hidden="true" focusable="false"><path d="M1 15Q2 10 7 9.5C38 7 78 1 108 1C133 1 157 8 179 19C152 10 132 5.5 109 5.5C80 5.5 36 15 5 16Q1 16 1 15Z"/></svg></span></span>
      </h1>
      <p class="hero-lead">Arta sprâncenelor naturale, sculptate cu precizie și pasiune în Pitești.</p>
      <div class="hero-ctas">
        <a class="btn btn-primary" href="servicii/">Vezi Serviciile →</a>
        <a class="btn btn-outline" href="cursuri-academie/">Cursuri 1-la-1</a>
      </div>
    </div>
    <div class="hero-mobile-arch">
      <picture>
        <source media="(min-width: 741px)" srcset="assets/images/blank.webp">
        <source media="(max-width: 740px)" srcset="assets/images/hero-plaster-mobile-480w.webp 480w, assets/images/hero-plaster-mobile-760w.webp 760w" sizes="100vw" type="image/webp">
        <img src="assets/images/hero-plaster-mobile-760w.webp" width="760" height="950" alt="Adela Czitron în Atelierul de Sprâncene Pitești" fetchpriority="high" decoding="sync">
      </picture>
    </div>
  </div>
</section>

<div class="atelier-proof-bar" aria-label="Repere Atelierul de Sprâncene Adela Czitron">
  <div class="container atelier-proof-grid">
    <div class="atelier-proof-item"><strong>10+ ani</strong><span>Experiență în Pitești</span></div>
    <div class="atelier-proof-item"><strong>100% 1-la-1</strong><span>Cursuri fizice individuale</span></div>
    <div class="atelier-proof-item"><strong>5.0 ★</strong><span>Evaluare Google Maps</span></div>
    <div class="atelier-proof-item"><strong>Cod ADELA10</strong><span>Ambasador @beautyandart.ro</span></div>
  </div>
</div>

<section class="section section-servicii" id="servicii">
  <div class="container">
    <div class="section-header section-header-split">
      <div>
        <h2>Servicii &amp; Specializări</h2>
        <p>Tratamente personalizate pentru sprâncene și gene, adaptate trăsăturilor tale.</p>
      </div>
      <a class="section-side-link" href="servicii/">Vezi toate serviciile →</a>
    </div>
    <div class="arch-cards-grid">
      <a class="arch-card arch-card-unified arch-card-before" href="laminare-sprancene-pitesti/">
        <div class="arch-card-photo">
          {render_img("card-arch-laminare-sprancene", "Laminare și arhitectură sprâncene naturale în Pitești, lucrare reală Adela Czitron", slug, sizes="(max-width: 760px) 46vw, 265px")}
          <img class="arch-hover-before" src="assets/images/card-arch-laminare-inainte.webp" width="560" height="658" alt="Sprâncene înainte de laminare" loading="lazy" decoding="async">
          <span class="arch-hover-pill" aria-hidden="true">ÎNAINTE</span>
        </div>
        <div class="arch-card-body">
          <h3 class="arch-card-title">Laminare Sprâncene</h3>
          <p class="arch-card-sub">Așezarea ordonată a firelor și definirea formei naturale.</p>
          <span class="arch-card-link">Rezervă sau detalii →</span>
        </div>
      </a>

      <a class="arch-card arch-card-unified arch-card-before" href="laminare-sprancene-pitesti/#tonare-vopsit">
        <div class="arch-card-photo">
          {render_img("card-arch-stilizare-tonare-vopsit", "Stilizare, tonare chimică și vopsire sprâncene în armonie cu părul", slug, sizes="(max-width: 760px) 46vw, 265px")}
          <img class="arch-hover-before" src="assets/images/card-arch-vopsit-inainte.webp" width="560" height="658" alt="Sprâncene înainte de stilizare și vopsit" loading="lazy" decoding="async">
          <span class="arch-hover-pill" aria-hidden="true">ÎNAINTE</span>
        </div>
        <div class="arch-card-body">
          <h3 class="arch-card-title">Stilizare &amp; Vopsit</h3>
          <p class="arch-card-sub">Corectarea asimetriei, vopsire și tonare în armonie cu părul.</p>
          <span class="arch-card-link">Rezervă sau detalii →</span>
        </div>
      </a>

      <a class="arch-card arch-card-unified arch-card-before" href="laminare-gene-korean-pitesti/">
        <div class="arch-card-photo">
          {render_img("card-arch-korean-lash-lift", "Laminare gene tehnica coreeană Korean Lash Lift în Pitești, detaliu macro", slug, sizes="(max-width: 760px) 46vw, 265px")}
          <img class="arch-hover-before" src="assets/images/card-arch-korean-inainte.webp" width="560" height="658" alt="Gene naturale înainte de Korean Lash Lift" loading="lazy" decoding="async">
          <span class="arch-hover-pill" aria-hidden="true">ÎNAINTE</span>
        </div>
        <div class="arch-card-body">
          <h3 class="arch-card-title">Korean Lash Lift</h3>
          <p class="arch-card-sub">Ridicare de la rădăcină și curbură naturală de lungă durată.</p>
          <span class="arch-card-link">Rezervă sau detalii →</span>
        </div>
      </a>

      <a class="arch-card arch-card-unified arch-card-video" href="cursuri-academie/" data-hover-video-card>
        <div class="arch-card-photo">
          {render_img("card-arch-cursuri-1-on-1", "Cursuri fizice individuale 1-la-1 stilizare și laminare sprâncene cu Adela Czitron în Pitești", slug, sizes="(max-width: 760px) 46vw, 265px")}
          <video class="arch-hover-video" data-src="assets/video/cursuri-1-la-1-hover.mp4?v=2" muted loop playsinline preload="none" aria-hidden="true"></video>
          <span class="arch-hover-pill" aria-hidden="true">ÎN ATELIER 1-LA-1</span>
        </div>
        <div class="arch-card-body">
          <h3 class="arch-card-title">Cursuri &amp; Masterclass 1&#8209;la&#8209;1</h3>
          <p class="arch-card-sub">Formare practică individuală pentru viitoare specialiste.</p>
          <span class="arch-card-link">Rezervă sau detalii →</span>
        </div>
      </a>
    </div>
  </div>
</section>

<section class="section section-espresso" id="academie">
  <div class="container">
    <div class="section-header section-header-split">
      <div>
        <h2>ACADEMIE &amp; CURSURI 1&#8209;LA&#8209;1</h2>
        <p>Lucrăm 1-la-1 în atelierul din Pitești. Stabilim împreună data cursului.</p>
      </div>
      <a class="section-side-link section-side-link-light" href="cursuri-academie/">Vezi detaliile academiei →</a>
    </div>
    <div class="academy-editorial-split">
      <article class="academy-col">
        <span class="academy-pill-tag">Curs de bază • 2 zile • 1.750 lei</span>
        <h3>Stilizarea sprâncenelor de la A la Z</h3>
        <p>Primești suportul tipărit cu două săptămâni înainte de curs. În atelier lucrezi pe câte două modele în fiecare zi.</p>
        <ul class="academy-checks">
          <li>Prima zi include măsurători, mapping și pensat</li>
          <li>A doua zi exersezi vopsirea și corecția formei</li>
          <li>Materiale incluse și diplomă de participare</li>
        </ul>
        <a class="btn btn-light-outline btn-sm-pill" href="cursuri-academie/#curs-baza">Vezi programa pe zile →</a>
      </article>
      <article class="academy-col">
        <span class="academy-pill-tag">Cursuri de laminare • 1 sau 2 zile</span>
        <h3>Laminare sprâncene și Korean Lash Lift</h3>
        <p>Poți alege un singur curs sau le poți urma pe amândouă. Fiecare zi include teorie, demonstrație și practică.</p>
        <ul class="academy-checks">
          <li>Laminare sprâncene • 1 zi • 950 lei</li>
          <li>Laminare gene (Korean Lash Lift) • 1 zi • 950 lei</li>
          <li>Pachet gene și sprâncene • 2 zile • 1.750 lei</li>
        </ul>
        <a class="btn btn-light-outline btn-sm-pill" href="cursuri-academie/#curs-laminare-sprancene">Vezi cursurile de laminare →</a>
      </article>
    </div>
    <div class="academy-espresso-foot">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="15" height="15" aria-hidden="true"><circle cx="12" cy="8" r="5"/><path d="M8.5 13.5 7 22l5-2.5L17 22l-1.5-8.5"/></svg>
      <span>Ambasador Oficial <strong>@beautyandart.ro</strong> • Cod 10% reducere: <strong>ADELA10</strong></span>
    </div>
  </div>
</section>

{render_reviews_block(slug, show_more_link=True)}

<section class="section section-alt" id="transformari">
  <div class="container">
    <div class="section-header section-header-split">
      <div>
        <h2>Transformări Înainte &amp; După</h2>
        <p>Trage cursorul stânga sau dreapta pe fiecare fotografie ca să vezi diferența reală.</p>
      </div>
      <a class="section-side-link" href="galerie/">Vezi toate cele 28 de lucrări →</a>
    </div>
    <div class="ba-sliders-grid">
      {render_ba_slider("laminare-sprancene-inainte-blonda", "laminare-sprancene-dupa-blonda", "Laminare & Nuanțare Sprâncene", "Așezarea ordonată a firelor și definirea caldă a formei pe păr blond.", slug)}
      {render_ba_slider("tonare-vopsire-sprancene-inainte", "tonare-vopsire-sprancene-dupa", "Tonare + Vopsire & Simetrie", "Corectarea asimetriei și aducerea sprâncenelor în ton cu șuvițele părului.", slug)}
      {render_ba_slider("korean-lash-lift-inainte-profil", "korean-lash-lift-dupa-profil", "Laminare Gene Korean Lash Lift", "Ridicare vizibilă direct de la baza genelor drepte, fără extensii.", slug)}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header section-header-split">
      <div>
        <h2>Din Atelier: Blog &amp; Sfaturi Utile</h2>
        <p>Explicații sincere din practica de zi cu zi pentru cliente și viitoare specialiste.</p>
      </div>
      <a class="section-side-link" href="blog/">Toate articolele →</a>
    </div>
    <div class="cards-3-grid">
      {"".join(post_cards)}
    </div>
  </div>
</section>

{render_faqs_html(faqs, "Întrebări Frecvente")}
"""
    jld = build_json_ld(slug, title, desc, [("Acasă", "")], faqs=faqs, include_reviews=True)
    write_page(slug, render_shell(slug, title, desc, body, jld, active_nav=""))


# ==============================================================================
# 2. SERVICII HUB (/servicii/)
# ==============================================================================
def build_servicii():
    slug = "servicii/"
    title = "Servicii Sprâncene & Laminare Pitești | Adela Czitron"
    desc = "Stilizare sprâncene în Pitești cu Adela Czitron. Rarefiere mecanică, tonare, vopsire cu henna sau vopsea chimică și laminare de sprâncene și gene."
    faqs = [
        (
            "Cum știu dacă am nevoie de laminare sprâncene sau doar de stilizare și vopsit?",
            "La începutul programării mă uit la direcția de creștere și la textura firelor. Dacă se așază bine după ce le pieptăn, putem păstra forma prin pensat și vopsire. Pentru firele rebele sau ondulate, verific dacă se potrivesc pentru laminare.",
        ),
        (
            "Cât timp durează o programare în atelierul din Pitești?",
            "Stilizarea sprâncenelor durează 45 de minute, iar stilizarea cu vopsire durează 60 de minute. Pentru laminarea sprâncenelor rezervă între 75 și 90 de minute, iar pentru laminarea genelor (Korean Lash Lift), 90 de minute.",
        ),
        (
            "Cum mă programez și cum aflu tariful exact pentru procedura mea?",
            "Îmi poți scrie direct pe WhatsApp sau poți suna la 0785 697 475. Îmi spui ce îți dorești (sau îmi trimiți o poză la lumină naturală dacă vrei o corecție de ton) și îți confirm imediat varianta potrivită, tariful și primul loc liber.",
        ),
    ]

    extra = [
        {
            "@type": "ItemList",
            "@id": f"{SITE_URL}{slug}#lista-servicii",
            "name": "Servicii Atelierul de Sprâncene Adela Czitron Pitești",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Stilizare, pensat și rarefiere mecanică a sprâncenelor"},
                {"@type": "ListItem", "position": 2, "name": "Decolorare chimică (tonare) și vopsire"},
                {"@type": "ListItem", "position": 3, "name": "Stilizare și vopsire cu henna sau vopsea chimică"},
                {"@type": "ListItem", "position": 4, "name": "Laminare Sprâncene cu Tratament Nutritiv"},
                {"@type": "ListItem", "position": 5, "name": "Laminare Gene Tehnica Coreeană (Korean Lash Lift)"},
            ],
        }
    ]

    body = f"""
<section class="page-hero">
  <div class="container page-hero-split">
    <div>
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Servicii</span></nav>
      <h1>Servicii de Stilizare Sprâncene și Laminare Gene în Pitești</h1>
      <div class="quick-answer-box">
        În atelierul din Pitești poți alege stilizarea sprâncenelor, rarefierea mecanică, tonarea sau vopsirea cu henna ori cu vopsea chimică. Fac și laminare de sprâncene și de gene (Korean Lash Lift).
      </div>
      <div class="hero-ctas">
        <a class="btn btn-primary" href="{BRAND['whatsapp_url']}?text=Bun%C4%83%2C%20Adela!%20A%C8%99%20dori%20o%20programare%20pentru%20spr%C3%A2ncene%20%2F%20gene%20%C3%AEn%20Pite%C8%99ti." target="_blank" rel="noopener noreferrer">Programează-te pe WhatsApp</a>
        <a class="btn btn-outline" href="tel:{BRAND['phone_e164']}">Sună: {esc(BRAND['phone_display'])}</a>
      </div>
    </div>
    <div class="hero-arch-wrap">
      <div class="hero-arch-frame" style="max-width:330px">
        <div class="hero-arch-inner">
          {render_img("adela-czitron-penseta-brow-artist", "Adela Czitron în atelierul de stilizare sprâncene din Pitești", slug, priority=True, sizes="(max-width: 760px) 80vw, 330px")}
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">ALEGE PROCEDURA POTRIVITĂ</span>
      <h2>Comparație clară între procedurile din atelier</h2>
      <p>Fiecare fir reacționează diferit, așa că alegem tehnica în funcție de densitate, culoarea părului și rezultatul pe care vrei să îl vezi dimineața în oglindă.</p>
    </div>
    <div class="table-wrap">
      <table class="clean-table service-times">
        <thead>
          <tr>
            <th>Procedură</th>
            <th>Pentru cine este ideală</th>
            <th>Durată ședință</th>
            <th>Menținere efect</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Stilizare și pensat</strong></td>
            <td>Stabilim forma după trăsăturile tale. Acolo unde firele sunt prea dese, putem face și rarefiere mecanică.</td>
            <td>45 min</td>
            <td>3 la 4 săptămâni</td>
          </tr>
          <tr>
            <td><strong>Decolorare chimică (tonare) și vopsire</strong></td>
            <td>Sprâncene foarte închise sau reci care înăspresc chipul față de părul vopsit blond, șaten cald ori arămiu</td>
            <td>45-60 min</td>
            <td>4 la 6 săptămâni</td>
          </tr>
          <tr>
            <td><strong>Stilizare și vopsire cu henna sau vopsea chimică</strong></td>
            <td>Aleg produsul după fir și piele. Efectul natural sau grafic ține de tehnica de aplicare. Acopăr golurile prin vopsire fir cu fir.</td>
            <td>60 min</td>
            <td>3 la 5 săptămâni pe fir</td>
          </tr>
          <tr>
            <td><strong>Laminare sprâncene</strong></td>
            <td>Fire rebele sau ondulate care au nevoie de o așezare mai uniformă</td>
            <td>75-90 min</td>
            <td>5 la 7 săptămâni</td>
          </tr>
          <tr>
            <td><strong>Laminare Gene Korean Lash Lift</strong></td>
            <td>Toate tipurile de gene, în special genele mici, drepte sau țepoase care au nevoie de ridicare de la bază</td>
            <td>90 min</td>
            <td>până la 7 săptămâni</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="cards-2-grid" style="margin-top:34px">
      <article class="post-card">
        <a class="post-card-img" href="../laminare-sprancene-pitesti/">
          {render_img("tonare-asimetrie-sprancene-before-after", "Stilizare, laminare și tonare sprâncene în Pitești", slug, sizes="(max-width: 760px) 92vw, 520px")}
        </a>
        <div class="post-card-body">
          <span class="post-tag">SPRÂNCENE • PITEȘTI</span>
          <h3><a href="../laminare-sprancene-pitesti/">Stilizare, rarefiere, tonare și laminare sprâncene</a></h3>
          <p>Vezi cum aleg între henna și vopsea chimică și cum obțin un efect natural sau grafic prin tehnica de aplicare.</p>
          <a class="post-link" href="../laminare-sprancene-pitesti/">Deschide pagina dedicată sprâncenelor →</a>
        </div>
      </article>

      <article class="post-card">
        <a class="post-card-img" href="../laminare-gene-korean-pitesti/">
          {render_img("korean-lash-lift-transformare-completa", "Laminare gene tehnica coreeană Korean Lash Lift în Pitești", slug, sizes="(max-width: 760px) 92vw, 520px")}
        </a>
        <div class="post-card-body">
          <span class="post-tag">GENE NATURALE • KOREAN LASH LIFT</span>
          <h3><a href="../laminare-gene-korean-pitesti/">Laminare Gene Tehnica Coreeană (Korean Lash Lift)</a></h3>
          <p>Curbură pornită direct de la baza pleoapei, vopsire intensă și tratament nutritiv pentru o privire deschisă timp de până la 7 săptămâni, fără grija întreținerii extensiilor.</p>
          <a class="post-link" href="../laminare-gene-korean-pitesti/">Vezi rezultate macro Korean Lash Lift →</a>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section section-card-bg">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">DETALII PRACTICE</span>
      <h2>Cum decurge vizita în atelier și ce recomandăm după</h2>
    </div>
    <div class="details-stack">
      <details class="clean-acc" open>
        <summary>1. Analiza fizionomiei cu ochii deschiși înainte de orice pensat</summary>
        <div class="acc-body">
          <p>Nu începem niciodată direct pe patul cosmetic fără să vedem cum se mișcă sprâncenele tale când vorbești și privești înainte. Așa identificăm asimetriile de mimică și stabilim împreună cât de naturală sau definită vrei să fie nuanța finală.</p>
        </div>
      </details>
      <details class="clean-acc">
        <summary>2. Când îți spun sincer că nu e momentul pentru laminare</summary>
        <div class="acc-body">
          <p>Dacă vii după o laminare recentă făcută în urmă cu două sau trei săptămâni sau firul este deshidratat, nu forțăm o nouă procedură chimică doar ca să bifăm serviciul. Preferăm să facem stilizare curată, vopsire blândă și tratament de hrănire ca firul să își păstreze luciul și rezistența.</p>
        </div>
      </details>
      <details class="clean-acc">
        <summary>3. Îngrijirea acasă în primele 24 de ore</summary>
        <div class="acc-body">
          <p>După laminarea sprâncenelor sau a genelor, primele 24 de ore sunt esențiale: evită contactul cu apa fierbinte, aburul, solarul, sauna și produsele demachiante pe bază de ulei. Ulterior, pieptănarea ușoară dimineața și un ser hidratant păstrează forma ordonată săptămâni la rând.</p>
        </div>
      </details>
    </div>
  </div>
</section>

{render_faqs_html(faqs)}
"""
    jld = build_json_ld(
        slug,
        title,
        desc,
        [("Acasă", ""), ("Servicii", slug)],
        faqs=faqs,
        extra_nodes=extra,
    )
    write_page(slug, render_shell(slug, title, desc, body, jld, active_nav=slug))


# ==============================================================================
# 3. LAMINARE & STILIZARE SPRÂNCENE PITEȘTI (/laminare-sprancene-pitesti/)
# ==============================================================================
def build_sprancene():
    slug = "laminare-sprancene-pitesti/"
    title = "Laminare & Stilizare Sprâncene Pitești | Adela Czitron"
    desc = "Stilizare și laminare de sprâncene în Pitești cu Adela Czitron. Rarefiere mecanică, tonare și vopsire cu henna sau vopsea chimică, inclusiv fir cu fir."
    faqs = [
        (
            "Laminarea sprâncenelor lasă firele lipite de piele?",
            "Nu. Lucrăm laminarea în direcția naturală de creștere a arcului tău, astfel încât sprâncenele să pară mai pline, ordonate și moi la atingere, nu lipite rigid în sus.",
        ),
        (
            "Care este diferența dintre rarefierea mecanică și tonare?",
            "Prin rarefiere mecanică reduc densitatea în zonele în care firele se suprapun. Prin tonare deschid nuanța firelor. Alegem tehnica în funcție de cât de dese sunt sprâncenele și de culoarea lor.",
        ),
        (
            "La cât timp se repetă laminarea sprâncenelor?",
            "Las cel puțin 8 săptămâni între două ședințe de laminare a sprâncenelor, ca firele să aibă timp să se regenereze. După 3 sau 4 săptămâni poți reveni pentru pensat, hidratare și reîmprospătarea culorii.",
        ),
    ]

    brow_gallery_slugs = [
        ("sprancene-detaliu-macro-before-after", "Detaliu apropiat stilizare și definire sprâncene"),
        ("tonare-mecanica-si-chimica-sprancene", "Tonare mecanică și chimică pentru îmblânzirea nuanței"),
        ("deschidere-ton-vopsire-sprancene", "Deschidere de ton și vopsire caldă pe sprâncene închise"),
        ("stilizare-sprancene-blonda-before-after", "Stilizare și nuanțare echilibrată pe păr blond"),
        ("simetrie-sprancene-stilizare-pitesti", "Corectarea simetriei fără subțierea sprâncenei"),
        ("definire-sprancene-bruneta-pitesti", "Ordonare și contur curat pe sprâncene dese"),
        ("tonare-chimica-rezultat-natural", "Armonizare sprâncene cu șatenul deschis"),
        ("armonizare-sprancene-satena-before-after", "Colorimetrie caldă în ton cu șuvițele"),
    ]

    g_cards = []
    for m_slug, cap in brow_gallery_slugs:
        full_src = f"../{MANIFEST[m_slug]['1200w']['file']}"
        g_cards.append(
            f'<a class="gallery-item" aria-haspopup="dialog" href="{esc(full_src)}" data-caption="{esc(cap)}">'
            f'<div class="gallery-thumb" aria-hidden="true">{render_img(m_slug, cap, slug, sizes="(max-width: 760px) 46vw, 265px")}</div>'
            f'<div class="gallery-meta"><strong>{esc(cap)}</strong><span>Click pentru mărire</span></div>'
            f"</a>"
        )

    extra = [
        {
            "@type": "Service",
            "@id": f"{SITE_URL}{slug}#service",
            "name": "Stilizare, rarefiere mecanică, tonare și laminare sprâncene în Pitești",
            "serviceType": ["Stilizare sprâncene", "Rarefiere mecanică", "Tonare", "Vopsire cu henna sau vopsea chimică", "Laminare sprâncene"],
            "provider": {"@id": f"{SITE_URL}#salon"},
            "areaServed": {"@type": "City", "name": "Pitești"},
            "description": desc,
        }
    ]

    body = f"""
<section class="page-hero">
  <div class="container page-hero-split">
    <div>
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <a href="../servicii/">Servicii</a> <span>/</span> <span>Sprâncene Pitești</span></nav>
      <h1>Stilizare, rarefiere și laminare de sprâncene în Pitești</h1>
      <div class="quick-answer-box">
        <strong>Stilizare, decolorare mecanică (rarefiere) și decolorare chimică (tonare)</strong><br>
        Pentru vopsire aleg henna sau vopsea chimică în funcție de fir și de piele. În atelier fac și laminare de sprâncene și <a href="../laminare-gene-korean-pitesti/">laminare de gene</a>.
      </div>
      <div class="hero-ctas">
        <a class="btn btn-primary" href="{BRAND['whatsapp_url']}?text=Bun%C4%83%2C%20Adela!%20Vreau%20o%20programare%20pentru%20stilizare%20%2F%20laminare%20spr%C3%A2ncene%20%C3%AEn%20Pite%C8%99ti." target="_blank" rel="noopener noreferrer">Programare Sprâncene WhatsApp</a>
        <a class="btn btn-outline" href="../cursuri-academie/">Vreau să învăț la Curs 1-la-1</a>
      </div>
    </div>
    <div class="hero-arch-wrap">
      <div class="hero-arch-frame" style="max-width:330px">
        <div class="hero-arch-inner">
          {render_img("card-arch-laminare-sprancene", "Rezultat real laminare și stilizare sprâncene Pitești", slug, priority=True, sizes="(max-width: 760px) 80vw, 330px")}
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">COMPARĂ ÎNAINTE ȘI DUPĂ</span>
      <h2>Două cazuri frecvente lucrate în atelier</h2>
      <p>De la sprâncene blonde fără direcție clară până la sprâncene închise și asimetrice aduse în ton cu părul.</p>
    </div>
    <div class="cards-2-grid">
      {render_ba_slider("laminare-sprancene-inainte-blonda", "laminare-sprancene-dupa-blonda", "Cazul 1: Laminare și definire caldă pe păr blond", "Ordonarea firelor, volum natural și contur luminos fără asprime.", slug)}
      {render_ba_slider("tonare-vopsire-sprancene-inainte", "tonare-vopsire-sprancene-dupa", "Cazul 2: Tonare + vopsire pentru corectarea asimetriei", "Deschidere controlată și echilibrare optică în ton cu șuvițele părului.", slug)}
    </div>
  </div>
</section>

<section class="section section-alt" id="tonare-vopsit">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">PORTOFOLIU SPRÂNCENE PITEȘTI</span>
      <h2>Lucrări reale: Stilizare, Tonare și Vopsit</h2>
      <p>Fotografii realizate direct în atelier la finalul procedurii, la lumină clară.</p>
    </div>
    <div class="gallery-grid">
      {"".join(g_cards)}
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">TEHNICI EXPLICATE SIMPLU</span>
      <h2>Cum alegem tehnica pentru sprâncenele tale</h2>
    </div>
    <div class="details-stack">
      <details class="clean-acc" open>
        <summary>Laminarea sprâncenelor: ordine și volum fără aspect rigid</summary>
        <div class="acc-body">
          <p>La început pieptăn sprâncenele și mă uit la direcția firelor. Dacă sunt rebele sau ondulate, verific dacă le putem așeza prin laminare. Pentru această programare rezervă între 75 și 90 de minute.</p>
        </div>
      </details>
      <details class="clean-acc">
        <summary>Decolorare mecanică (rarefiere) pentru sprâncene dese</summary>
        <div class="acc-body">
          <p>Uneori, sprânceana pare mai închisă doar în locurile în care se suprapun multe fire. Prin rarefiere mecanică reduc densitatea exact acolo și păstrez conturul sprâncenei. Predau această tehnică și la <a href="../cursuri-academie/#curs-baza">cursul individual de bază</a>.</p>
        </div>
      </details>
      <details class="clean-acc">
        <summary>Decolorare chimică (tonare) pentru sprâncene prea închise</summary>
        <div class="acc-body">
          <p>Atunci când îți deschizi părul la coafor dar sprâncenele rămân negre sau cenușiu închis, simpla aplicare a unei vopsele maro nu poate deschide un fir deja întunecat. Prin tonare coborâm blând treapta de culoare cu 1 sau 2 tonuri, fără decolorare agresivă, apoi nuanțăm exact pe subtonul părului tău.</p>
          <p>Am explicat pas cu pas această procedură și în <a href="../blog/deschidere-chimica-tonare-sprancene-vs-decolorare/" style="color:var(--terracotta);font-weight:600">articolul dedicat tonării sprâncenelor de pe blog</a>.</p>
        </div>
      </details>
      <details class="clean-acc">
        <summary>Vopsire cu henna sau vopsea chimică</summary>
        <div class="acc-body">
          <p>Aleg produsul după nevoile firului și ale pielii tale. Și cu henna pot obține un rezultat foarte natural. În ambele cazuri, efectul natural sau grafic ține de felul în care aplic culoarea. Unde sunt goluri, folosesc tehnica de vopsire fir cu fir.</p>
        </div>
      </details>
    </div>
  </div>
</section>

{render_faqs_html(faqs)}
"""
    jld = build_json_ld(
        slug,
        title,
        desc,
        [("Acasă", ""), ("Servicii", "servicii/"), ("Laminare & Stilizare Sprâncene", slug)],
        faqs=faqs,
        extra_nodes=extra,
    )
    write_page(slug, render_shell(slug, title, desc, body, jld, active_nav="servicii/"))


# ==============================================================================
# 4. LAMINARE GENE KOREAN LASH LIFT PITEȘTI (/laminare-gene-korean-pitesti/)
# ==============================================================================
def build_korean_lash():
    slug = "laminare-gene-korean-pitesti/"
    title = "Laminare Gene Korean Lash Lift Pitești | Adela Czitron"
    desc = "Laminare gene tehnica coreeană (Korean Lash Lift) în Pitești: curbură de la baza genelor, efect până la 7 săptămâni, ideală și pe gene mici sau drepte."
    faqs = [
        (
            "De ce să aleg tehnica Korean Lash Lift față de laminarea clasică de gene?",
            "Față de laminarea clasică, tehnica coreeană ridică genele chiar de la bază, punând în valoare toată lungimea firului natural. Efectul durează până la 7 săptămâni și funcționează foarte bine inclusiv pe genele mici, drepte sau țepoase.",
        ),
        (
            "Deteriorează laminarea coreeană genele naturale?",
            "Nu, deoarece lucrăm cu soluții moderne pe bază de cisteamină și timpi adaptați grosimii genelor tale, urmați de vopsire și tratament de hidratare.",
        ),
        (
            "Ce restricții am după ședința de Korean Lash Lift?",
            "Doar în primele 24 de ore trebuie să eviți apa, aburul fierbinte, frecarea ochilor și demachiantele uleioase. După această primă zi, îți poți relua rutina normală fără griji.",
        ),
    ]

    lash_gallery = [
        ("korean-lash-lift-dupa-ochi-caprui", "Curbură de la rădăcină după Korean Lash Lift"),
        ("korean-lash-lift-macro-curbura-radacina", "Separare curată și vopsire intensă a genelor naturale"),
        ("korean-lash-lift-transformare-completa", "Transformare completă înainte și după Korean Lash Lift"),
        ("stilizare-sprancene-gene-ochi-albastri", "Privire luminoasă: sprâncene stilizate și gene laminate"),
    ]
    g_cards = []
    for m_slug, cap in lash_gallery:
        full_src = f"../{MANIFEST[m_slug]['1200w']['file']}"
        g_cards.append(
            f'<a class="gallery-item" aria-haspopup="dialog" href="{esc(full_src)}" data-caption="{esc(cap)}">'
            f'<div class="gallery-thumb" aria-hidden="true">{render_img(m_slug, cap, slug, sizes="(max-width: 760px) 46vw, 265px")}</div>'
            f'<div class="gallery-meta"><strong>{esc(cap)}</strong><span>Click pentru mărire</span></div>'
            f"</a>"
        )

    extra = [
        {
            "@type": "Service",
            "@id": f"{SITE_URL}{slug}#service",
            "name": "Laminare Gene Tehnica Coreeană (Korean Lash Lift) Pitești",
            "serviceType": "Korean Lash Lift / Laminare gene",
            "provider": {"@id": f"{SITE_URL}#salon"},
            "areaServed": {"@type": "City", "name": "Pitești"},
            "description": desc,
        }
    ]

    body = f"""
<section class="page-hero">
  <div class="container page-hero-split">
    <div>
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <a href="../servicii/">Servicii</a> <span>/</span> <span>Korean Lash Lift Pitești</span></nav>
      <h1>Laminare Gene Tehnica Coreeană (Korean Lash Lift) în Pitești</h1>
      <div class="quick-answer-box">
        <strong>De ce Korean Lash Lift:</strong> Spre deosebire de laminarea clasică, tehnica coreeană oferă curbură ridicată chiar de la baza genelor, cu efect care rezistă până la 7 săptămâni. Este destinată tuturor tipurilor de gene și în special genelor mici, drepte sau țepoase.
      </div>
      <div class="hero-ctas">
        <a class="btn btn-primary" href="{BRAND['whatsapp_url']}?text=Bun%C4%83%2C%20Adela!%20A%C8%99%20dori%20o%20programare%20pentru%20Laminare%20Gene%20Korean%20Lash%20Lift%20%C3%AEn%20Pite%C8%99ti." target="_blank" rel="noopener noreferrer">Programează Korean Lash Lift</a>
        <a class="btn btn-outline" href="../cursuri-academie/">Învăță tehnica la Curs 1-la-1</a>
      </div>
    </div>
    <div class="hero-arch-wrap">
      <div class="hero-arch-frame" style="max-width:330px">
        <div class="hero-arch-inner">
          {render_img("korean-lash-lift-macro-curbura-radacina", "Gene ridicate de la rădăcină după Korean Lash Lift în atelierul din Pitești", slug, priority=True, sizes="(max-width: 760px) 80vw, 330px")}
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">REZULTATE MACRO ÎNAINTE &amp; DUPĂ</span>
      <h2>Ridicare vizibilă de la baza genelor</h2>
      <p>Compară poziția genelor înainte și imediat după ședința de Korean Lash Lift lucrată în atelier.</p>
    </div>
    <div class="cards-2-grid">
      {render_ba_slider("korean-lash-lift-inainte-profil", "korean-lash-lift-dupa-profil", "Gene drepte ridicate de la rădăcină", "Toată lungimea naturală devine vizibilă prin ridicarea bazei firului.", slug)}
      {render_ba_slider("korean-lash-lift-inainte-ochi-caprui", "korean-lash-lift-dupa-ochi-caprui", "Gene scurte orientate în jos → Curbură curată", "Deschiderea privirii și vopsire intensă fără un singur fir fals adăugat.", slug)}
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">COMPARAȚIE OBIECTIVĂ</span>
      <h2>Korean Lash Lift vs Laminare Clasică vs Extensii</h2>
    </div>
    <div class="table-wrap">
      <table class="clean-table">
        <thead>
          <tr>
            <th>Criteriu</th>
            <th>Korean Lash Lift</th>
            <th>Laminare Clasică</th>
            <th>Extensii Fir cu Fir</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>De unde pleacă ridicarea</strong></td>
            <td>Direct de la baza genelor</td>
            <td>Mai mult pe mijlocul și vârful firului</td>
            <td>Fire sintetice lipite pe geana naturală</td>
          </tr>
          <tr>
            <td><strong>Rezultat pe gene mici, drepte, țepoase</strong></td>
            <td>Foarte vizibil și stabil</td>
            <td>Adesea moderat pe fir rigid</td>
            <td>Vizibil, dar îngreunează firul scurt</td>
          </tr>
          <tr>
            <td><strong>Durată de menținere</strong></td>
            <td>Până la 7 săptămâni</td>
            <td>4 la 5 săptămâni</td>
            <td>Întreținere obligatorie la 2 sau 3 săptămâni</td>
          </tr>
          <tr>
            <td><strong>Confort zilnic</strong></td>
            <td>Poți dormi oricum și te poți spăla normal după 24h</td>
            <td>Fără restricții după 24h</td>
            <td>Atenție permanentă la frecare, uleiuri și căderea firelor</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="gallery-grid" style="margin-top:32px">
      {"".join(g_cards)}
    </div>
  </div>
</section>

{render_faqs_html(faqs)}
"""
    jld = build_json_ld(
        slug,
        title,
        desc,
        [("Acasă", ""), ("Servicii", "servicii/"), ("Korean Lash Lift", slug)],
        faqs=faqs,
        extra_nodes=extra,
    )
    write_page(slug, render_shell(slug, title, desc, body, jld, active_nav="servicii/"))


# ==============================================================================
# 5. CURSURI ACADEMIE 1-LA-1 (/cursuri-academie/)
# ==============================================================================
def render_course(course):
    topics = "".join(
        f"<h4>{esc(title)}</h4><ul>" + "".join(f"<li>{esc(item)}</li>" for item in items) + "</ul>"
        for title, items in course["topics"]
    )
    wa = f"{BRAND['whatsapp_url']}?text={quote(course_message(course))}"
    return f"""
      <article class="academy-card course" id="{course['id']}">
        <div>
          <span class="post-tag">{esc(course['type'])}</span>
          <h3>{esc(course['name'])}</h3>
          <div class="course-facts">
            <span>{course['duration']} • {course['hours']}</span>
            <strong>{course_price(course)}</strong>
          </div>
          <p>{esc(course['summary'])}</p>
          <details class="clean-acc">
            <summary>Vezi programa</summary>
            <div class="acc-body">{topics}</div>
          </details>
        </div>
        <div><a class="btn btn-primary" href="{esc(wa)}" target="_blank" rel="noopener noreferrer"
          aria-label="Întreabă pe WhatsApp despre datele pentru {esc(course['name'])}">Verifică datele pe WhatsApp</a></div>
      </article>"""


def build_cursuri():
    slug = "cursuri-academie/"
    title = "Cursuri Sprâncene & Laminare Pitești 1-la-1 | Adela Czitron"
    desc = "Cursuri individuale în Pitești cu Adela Czitron. Stilizare sprâncene în două zile, laminare sprâncene sau Korean Lash Lift. Vezi programa, orele și prețurile."
    faqs = [
        (
            "Cursurile se țin în grup sau individual?",
            "Lucrez cu o singură cursantă la fiecare curs. Ne întâlnim în atelierul din Pitești, pe strada Ana Ipătescu nr. 2.",
        ),
        (
            "Cum mă pregătesc pentru cursul de bază?",
            "Poți începe de la zero. Îți trimit suportul tipărit cu două săptămâni înainte, ca să te familiarizezi cu termenii. Apoi lucrăm două zile în atelier, pe câte două modele pe zi. Asigur toate materialele.",
        ),
        (
            "Cât costă cursurile individuale?",
            "Cursul de bază pentru stilizarea sprâncenelor costă 1.750 lei pentru două zile. Laminarea sprâncenelor și Korean Lash Lift sunt cursuri separate, de câte o zi, la 950 lei fiecare. Pachetul cu ambele cursuri de laminare costă 1.750 lei pentru două zile.",
        ),
        (
            "Cum aleg data cursului?",
            "Scrie-mi pe WhatsApp la 0785 697 475 ce curs te interesează și când ai putea veni. Stabilim împreună zilele în funcție de programul tău și de locurile disponibile în atelier.",
        ),
    ]

    extra = []
    for course in COURSES:
        url = f"{SITE_URL}{slug}#{course['id']}"
        extra.append({
            "@type": "Course",
            "@id": url + "-schema",
            "url": url,
            "name": course["name"],
            "description": course["summary"],
            "provider": {"@id": f"{SITE_URL}#salon"},
            "inLanguage": "ro",
            "offers": {"@type": "Offer", "price": course["price"], "priceCurrency": "RON", "url": url},
            "hasCourseInstance": {
                "@type": "CourseInstance",
                "instructor": {"@id": f"{SITE_URL}#adela-czitron"},
                "courseMode": "onsite",
                "location": {"@type": "Place", "name": BRAND["name"], "address": BRAND["full_address"]},
            },
        })

    body = f"""
<section class="page-hero">
  <div class="container page-hero-split">
    <div>
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Cursuri Academie 1-la-1</span></nav>
      <h1>Cursuri individuale de stilizare și laminare în Pitești</h1>
      <div class="quick-answer-box">
        <strong>Lucrăm 1-la-1.</strong> Dacă ești la început, îți arăt cum alegi forma sprâncenelor și cum o corectezi prin pensat și vopsire. Pentru laminare poți alege sprâncenele, genele sau ambele tehnici.
      </div>
      <div class="hero-ctas">
        <a class="btn btn-outline" href="#programa">Vezi programa și prețurile</a>
        <a class="btn btn-primary" href="{BRAND['whatsapp_url']}?text=Bun%C4%83%2C%20Adela!%20CURS%20-%20A%C8%99%20dori%20detalii%20despre%20cursurile%20individuale%201-la-1%20din%20Pite%C8%99ti." target="_blank" rel="noopener noreferrer">Scrie „CURS” pe WhatsApp</a>
      </div>
    </div>
    <div class="hero-arch-wrap">
      <div class="hero-arch-frame" style="max-width:340px">
        <div class="hero-arch-inner">
          {render_img("adela-czitron-trainer-costum-alb", "Adela Czitron, trainer pentru cursurile individuale din Pitești", slug, priority=True, sizes="(max-width: 760px) 80vw, 340px")}
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section" id="programa">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">CURSURI 1-LA-1 ÎN PITEȘTI</span>
      <h2>Programă și prețuri</h2>
      <p>Stabilim împreună data. În fiecare zi avem o pauză de masă de 30 de minute. La toate cursurile primești suport tipărit și poți să-mi scrii pe WhatsApp și după curs.</p>
    </div>
    <div class="academy-two-grid">
{"".join(render_course(course) for course in COURSES)}
    </div>
    <div class="section-header" id="masterclass-perfectionare">
      <h3>Masterclass de perfecționare pe o temă aleasă</h3>
      <p>Dacă lucrezi deja în salon, putem aprofunda corectarea asimetriilor, colorimetria, tonarea chimică sau vopsirea cu henna. Spune-mi unde întâmpini dificultăți și îți propun o temă de lucru.</p>
      <a class="btn btn-outline" href="{BRAND['whatsapp_url']}?text=Bun%C4%83%2C%20Adela!%20Vreau%20detalii%20despre%20masterclassul%20de%20perfec%C8%9Bionare." target="_blank" rel="noopener noreferrer">Discută tema pe WhatsApp</a>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">IMAGINI REALE DE LA CURS</span>
      <h2>Cum lucrăm în atelierul din Pitești</h2>
      <p>Fără săli aglomerate: întâi îți arăt cum așez firele, apoi lucrezi tu, cu mine lângă tine la fiecare pas.</p>
    </div>
    <div class="gallery-grid">
      <a class="gallery-item" aria-haspopup="dialog" href="../{MANIFEST['suport-curs-laminare-sprancene-adela']['1200w']['file']}" data-caption="Suport de curs tipărit realizat de Adela Czitron">
        <div class="gallery-thumb">{render_img("suport-curs-laminare-sprancene-adela", "Suport de curs tipărit în laminarea sprâncenelor Adela Czitron", slug, sizes="(max-width: 760px) 46vw, 265px")}</div>
        <div class="gallery-meta"><strong>1. Suport de curs tipărit</strong><span>Rămâne al tău pentru recapitulare în salon</span></div>
      </a>
      <a class="gallery-item" aria-haspopup="dialog" href="../{MANIFEST['curs-individual-explicatii-tehnica']['1200w']['file']}" data-caption="Analiza fizionomiei și explicații 1-la-1 pe model">
        <div class="gallery-thumb">{render_img("curs-individual-explicatii-tehnica", "Adela Czitron explicând analiza fizionomiei la cursul individual", slug, sizes="(max-width: 760px) 46vw, 265px")}</div>
        <div class="gallery-meta"><strong>2. Înțelegi logica formei</strong><span>De ce alegem un unghi sau o formulă</span></div>
      </a>
      <a class="gallery-item" aria-haspopup="dialog" href="../{MANIFEST['curs-individual-demonstratie-adela']['1200w']['file']}" data-caption="Demonstrație pas cu pas realizată de Adela Czitron">
        <div class="gallery-thumb">{render_img("curs-individual-demonstratie-adela", "Demonstrație live realizată de trainer Adela Czitron la curs 1-la-1", slug, sizes="(max-width: 760px) 46vw, 265px")}</div>
        <div class="gallery-meta"><strong>3. Demonstrație aproape de tine</strong><span>Vezi clar poziția mâinii și presiunea corectă</span></div>
      </a>
      <a class="gallery-item" aria-haspopup="dialog" href="../{MANIFEST['curs-individual-practica-cursanta-model']['1200w']['file']}" data-caption="Practică reală pe model asistată pas cu pas">
        <div class="gallery-thumb">{render_img("curs-individual-practica-cursanta-model", "Cursantă lucrând practic pe model real în timpul cursului individual", slug, sizes="(max-width: 760px) 46vw, 265px")}</div>
        <div class="gallery-meta"><strong>4. Lucrezi tu pe model real</strong><span>Corectăm împreună pe loc fiecare detaliu</span></div>
      </a>
    </div>
  </div>
</section>

{render_finder_widget()}

{render_faqs_html(faqs, "Întrebări frecvente despre cursurile individuale 1-la-1")}
"""
    jld = build_json_ld(
        slug,
        title,
        desc,
        [("Acasă", ""), ("Cursuri Academie", slug)],
        faqs=faqs,
        extra_nodes=extra,
    )
    write_page(slug, render_shell(slug, title, desc, body, jld, active_nav=slug))


# ==============================================================================
# 6. GALERIE (/galerie/)
# ==============================================================================
def build_galerie():
    slug = "galerie/"
    title = "Galerie Înainte & După Sprâncene Pitești | Adela Czitron"
    desc = f"Portofoliu cu {len(GALLERY_ITEMS)} de fotografii reale înainte și după din Atelierul de Sprâncene Adela Czitron Pitești: laminare sprâncene, tonare, Korean Lash Lift și cursuri."

    cards = []
    for idx, item in enumerate(GALLERY_ITEMS):
        m_slug = item["slug"]
        full_src = f"../{MANIFEST[m_slug]['1200w']['file']}"
        cap = f"{item['title']} • {item['sub']}"
        cards.append(
            f'<a class="gallery-item" aria-haspopup="dialog" data-gallery-cat="{esc(item["cat"])}" href="{esc(full_src)}" data-caption="{esc(cap)}">'
            f'<div class="gallery-thumb" aria-hidden="true">{render_img(m_slug, item["title"], slug, priority=(idx < 2), sizes="(max-width: 760px) 46vw, 265px")}</div>'
            f'<div class="gallery-meta"><strong>{esc(item["title"])}</strong><span>{esc(item["sub"])}</span></div>'
            f"</a>"
        )

    body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Galerie Lucrări</span></nav>
    <h1>Galerie Foto Înainte și După: Lucrări Reale din Atelier</h1>
    <div class="quick-answer-box" style="max-width:780px">
      <strong>100% lucrări reale:</strong> Toate fotografiile de mai jos sunt realizate de Adela Czitron în atelierul din Pitești, fără filtre de înfrumusețare. Filtrează după procedură sau apasă pe orice imagine ca să o vezi mărită.
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="filter-bar" role="group" aria-label="Filtrează lucrările din galerie">
      <button type="button" class="filter-btn active" aria-pressed="true" data-filter-btn="all">Toate<span class="filter-detail"> lucrările</span> ({len(GALLERY_ITEMS)})</button>
      <button type="button" class="filter-btn" aria-pressed="false" data-filter-btn="laminare"><span class="filter-detail">Laminare &amp; Stilizare </span>Sprâncene</button>
      <button type="button" class="filter-btn" aria-pressed="false" data-filter-btn="tonare">Tonare<span class="filter-detail"> &amp; Colorimetrie</span></button>
      <button type="button" class="filter-btn" aria-pressed="false" data-filter-btn="korean-lash">Korean Lash Lift<span class="filter-detail"> Gene</span></button>
      <button type="button" class="filter-btn" aria-pressed="false" data-filter-btn="atelier"><span class="filter-detail">Din </span>Atelier &amp; Cursuri<span class="filter-detail"> 1-la-1</span></button>
    </div>
    <div class="gallery-grid">
      {"".join(cards)}
    </div>
  </div>
</section>
"""
    jld = build_json_ld(slug, title, desc, [("Acasă", ""), ("Galerie", slug)])
    write_page(slug, render_shell(slug, title, desc, body, jld, active_nav=slug))


# ==============================================================================
# 7. DESPRE ADELA CZITRON (/despre-adela/)
# ==============================================================================
def build_despre():
    slug = "despre-adela/"
    title = "Despre Adela Czitron | Trainer Brow Artist Pitești (10+ Ani)"
    desc = "Cunoaște-o pe Adela Czitron, trainer brow artist cu peste 10 ani de experiență în Pitești, fondatoarea Atelierului de Sprâncene și ambasador @beautyandart.ro."

    body = f"""
<section class="page-hero">
  <div class="container page-hero-split">
    <div>
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Despre Adela Czitron</span></nav>
      <h1>Adela Czitron, Trainer Brow Artist cu peste 10 ani de experiență în Pitești</h1>
      <div class="quick-answer-box">
        <strong>Filosofia mea de lucru:</strong> Fie că ești clientă în scaun, fie că vii la un curs individual 1-la-1, nu lucrez niciodată după șabloane fixe. Citesc structura firului, subtonul pielii și mimica feței ca rezultatul să pară firesc și ușor de purtat în fiecare zi.
      </div>
      <div class="hero-ctas">
        <a class="btn btn-primary" href="../cursuri-academie/">Vezi Cursurile 1-la-1</a>
        <a class="btn btn-outline" href="{BRAND['instagram_url']}" target="_blank" rel="noopener noreferrer">Urmărește pe Instagram</a>
      </div>
    </div>
    <div class="hero-arch-wrap">
      <div class="hero-arch-frame" style="max-width:340px">
        <div class="hero-arch-inner">
          {render_img("adela-czitron-sacou-alb", "Portret Adela Czitron, Trainer Brow Artist Pitești", slug, priority=True, sizes="(max-width: 760px) 80vw, 340px")}
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="container article-shell article-prose">
    <h2>Peste un deceniu dedicat naturaleții și echilibrului pe chip</h2>
    <p>Sunt Adela Czitron (multe dintre clientele mele vechi îmi spun Ada) și lucrez de peste 10 ani în domeniul beauty și în arta sprâncenelor în Pitești. De-a lungul anilor am văzut cum s-au schimbat tendințele, de la sprâncenele foarte subțiri sau desenate grafic până la revenirea la textura naturală, sănătoasă și luminoasă pe care o iubim astăzi.</p>
    <p>Multe dintre clientele mele îmi calcă pragul de 5, 8 sau chiar 10 ani fără întrerupere. Cred că această încredere vine dintr-un lucru simplu: nu promit transformări artificiale și nu subțiez o sprânceană doar ca să obțin o linie rapidă pe moment. Prefer să construim forma corect în timp, să armonizăm tonul sprâncenelor cu părul și să păstrăm firul sănătos.</p>

    <div class="article-figure-grid">
      <figure class="article-figure">
        {render_img("adela-czitron-pensule-trainer", "Adela Czitron cu instrumentele profesionale de stilizare", slug, sizes="(max-width: 760px) 92vw, 370px")}
        <figcaption>Selecție atentă a instrumentelor și produselor testate zilnic în atelier.</figcaption>
      </figure>
      <figure class="article-figure">
        {render_img("adela-czitron-zambet-atelier", "Adela Czitron în studioul foto", slug, sizes="(max-width: 760px) 92vw, 370px")}
        <figcaption>Ambasador oficial @beautyandart.ro și formator 1-la-1 în Pitești.</figcaption>
      </figure>
    </div>

    <h2>De ce predau exclusiv individual, 1-la-1</h2>
    <p>Când am început să formez viitoare specialiste, mi-am dat seama cât de ușor este ca o cursantă aflată la început să plece de la un curs aglomerat cu caietul plin, dar cu teamă în mâini când îi intră prima clientă pe ușă. Pentru mine, un curs nu înseamnă doar să îți arăt o tehnică, ci să te ajut să înțelegi de ce o folosim și cum alegem forma potrivită pentru fiecare fizionomie.</p>
    <p>De aceea toate cursurile mele fizice din Pitești sunt individuale. Stăm împreună lângă model, analizăm direcția firelor, calculăm timpii de acțiune la laminare sau la Korean Lash Lift, testăm formulele de colorimetrie și tonare, iar tu pleci nu doar cu informații, ci cu siguranță reală în ceea ce faci.</p>
    <p>În calitate de <strong>Ambasador Oficial @beautyandart.ro</strong>, lucrez cu produse profesionale verificate pe sute de proceduri și le ofer cursantelor și comunității mele codul <strong>ADELA10</strong> pentru 10% reducere la achiziția produselor.</p>
  </div>
</section>

{render_reviews_block(slug, show_more_link=False)}
"""
    jld = build_json_ld(slug, title, desc, [("Acasă", ""), ("Despre Adela", slug)], include_reviews=True)
    write_page(slug, render_shell(slug, title, desc, body, jld, active_nav=""))


# ==============================================================================
# 8. RECENZII (/recenzii/)
# ==============================================================================
def build_recenzii():
    slug = "recenzii/"
    title = "Recenzii Cliente (5.0 / 5 Google Maps) | Adela Czitron Pitești"
    desc = "Citește recenziile reale de pe Google Maps (scor 5.0 din 5, Laureat Firma de Aur) pentru Atelierul de Sprâncene Adela Czitron din Pitești."

    body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Recenzii Cliente</span></nav>
    <h1>Recenzii Reale și Reputație în Pitești (5.0 / 5 pe Google Maps)</h1>
    <div class="quick-answer-box" style="max-width:780px">
      <strong>Evaluare verificată public:</strong> Atelierul de Sprâncene Adela Czitron are nota maximă <strong>5.0 din 5</strong> pe Google Maps (pe baza a 11 evaluări publice) și este laureat al proiectului <strong>Firma de Aur</strong> în Pitești.
    </div>
  </div>
</section>

{render_reviews_block(slug, show_more_link=False)}

<section class="section">
  <div class="container article-shell">
    <div class="academy-card">
      <div>
        <span class="post-tag">FEEDBACK VERIFICAT • PITEȘTI</span>
        <h3>Ai fost deja în atelier sau la cursul individual?</h3>
        <p style="margin-top:8px">Fiecare părere sinceră scrisă pe Google Maps le ajută pe alte femei din Pitești și din Argeș să aleagă în cunoștință de cauză un specialist pentru sprâncenele lor sau un trainer pentru începutul lor în domeniu.</p>
      </div>
      <div class="hero-ctas" style="margin-bottom:0">
        <a class="btn btn-primary" href="{esc(BRAND['maps_url'])}" target="_blank" rel="noopener noreferrer">Vezi profilul pe Google Maps</a>
        <a class="btn btn-outline" href="{esc(BRAND['firmadeaur_url'])}" target="_blank" rel="noopener noreferrer">Certificare Firma de Aur</a>
      </div>
    </div>
  </div>
</section>
"""
    jld = build_json_ld(slug, title, desc, [("Acasă", ""), ("Recenzii", slug)], include_reviews=True)
    write_page(slug, render_shell(slug, title, desc, body, jld, active_nav=slug))


# ==============================================================================
# 9. BLOG HUB (/blog/) & 4 BLOG ARTICLES (/blog/<slug>/)
# ==============================================================================
def build_blog():
    slug = "blog/"
    title = "Blog Sprâncene, Korean Lash Lift & Cursuri | Adela Czitron"
    desc = "Articole practice și studii de caz din Atelierul de Sprâncene Adela Czitron Pitești: tonare vs decolorare, Korean Lash Lift, simetrie și cursuri 1-la-1."

    cards = []
    for idx, post in enumerate(BLOG_POSTS):
        p_slug = f"{post['slug']}/"
        cards.append(
            f'<article class="post-card">'
            f'<a href="{esc(p_slug)}" class="post-card-img">'
            f'{render_img(post["hero_img"], post["title"], slug, priority=(idx == 0), sizes="(max-width: 760px) 92vw, 520px")}'
            f"</a>"
            f'<div class="post-card-body">'
            f'<span class="post-tag">{esc(post["tag"])} • Lectură {esc(post["read_min"])}</span>'
            f'<h3><a href="{esc(p_slug)}">{esc(post["title"])}</a></h3>'
            f'<p>{esc(post["excerpt"])}</p>'
            f'<a class="post-link" href="{esc(p_slug)}">Citește ghidul pas cu pas →</a>'
            f"</div></article>"
        )

    body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Blog &amp; Studii de Caz</span></nav>
    <h1>Blog &amp; Studii de Caz Reale din Atelierul de Sprâncene</h1>
    <div class="quick-answer-box" style="max-width:780px">
      <strong>Explicații aplicate pe cazuri reale:</strong> Fiecare articol pornește dintr-o procedură lucrată în atelierul din Pitești, cu fotografii reale și răspunsuri clare pentru cliente și viitoare cursante.
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cards-2-grid">
      {"".join(cards)}
    </div>
  </div>
</section>
"""
    jld = build_json_ld(slug, title, desc, [("Acasă", ""), ("Blog", slug)])
    write_page(slug, render_shell(slug, title, desc, body, jld, active_nav=slug))

    # Individual Blog Posts
    for post in BLOG_POSTS:
        a_slug = f"blog/{post['slug']}/"
        sections_html = []
        figs = post["figures"]

        for idx, (sec_h2, paras) in enumerate(post["sections"]):
            p_html = "".join(f"<p>{esc(pr)}</p>" for pr in paras)
            fig_block = ""
            if idx == 0 and len(figs) >= 2:
                fig_block = (
                    '<div class="article-figure-grid">'
                    f'<figure class="article-figure">{render_img(figs[0][0], figs[0][1], a_slug, sizes="(max-width: 760px) 92vw, 370px")}<figcaption>{esc(figs[0][1])}</figcaption></figure>'
                    f'<figure class="article-figure">{render_img(figs[1][0], figs[1][1], a_slug, sizes="(max-width: 760px) 92vw, 370px")}<figcaption>{esc(figs[1][1])}</figcaption></figure>'
                    "</div>"
                )
            elif idx == 1 and len(figs) >= 4:
                fig_block = (
                    '<div class="article-figure-grid">'
                    f'<figure class="article-figure">{render_img(figs[2][0], figs[2][1], a_slug, sizes="(max-width: 760px) 92vw, 370px")}<figcaption>{esc(figs[2][1])}</figcaption></figure>'
                    f'<figure class="article-figure">{render_img(figs[3][0], figs[3][1], a_slug, sizes="(max-width: 760px) 92vw, 370px")}<figcaption>{esc(figs[3][1])}</figcaption></figure>'
                    "</div>"
                )
            sections_html.append(f"<h2>{esc(sec_h2)}</h2>{p_html}{fig_block}")

        other_links = []
        for other in BLOG_POSTS:
            if other["slug"] != post["slug"] and len(other_links) < 3:
                other_links.append(
                    f'<a class="btn btn-outline" href="../{esc(other["slug"])}/">{esc(other["tag"])}: {esc(other["title"][:44])}...</a>'
                )

        extra = [
            {
                "@type": "BlogPosting",
                "@id": f"{SITE_URL}{a_slug}#article",
                "headline": post["title"],
                "description": post["meta_desc"],
                "image": f"{SITE_URL}{MANIFEST[post['hero_img']]['1200w']['file']}",
                "datePublished": post["date"],
                "dateModified": post["date"],
                "inLanguage": "ro",
                "author": {"@id": f"{SITE_URL}#adela-czitron"},
                "publisher": {"@id": f"{SITE_URL}#salon"},
                "mainEntityOfPage": f"{SITE_URL}{a_slug}",
            }
        ]

        a_body = f"""
<section class="page-hero">
  <div class="container page-hero-split">
    <div>
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../../">Acasă</a> <span>/</span> <a href="../">Blog</a> <span>/</span> <span>{esc(post['tag'])}</span></nav>
      <span class="eyebrow">{esc(post['tag'])} • DE ADELA CZITRON • LECTURĂ {esc(post['read_min'])}</span>
      <h1>{esc(post['title'])}</h1>
      <div class="quick-answer-box">
        <strong>Esențial de reținut:</strong> {esc(post['quick_answer'])}
      </div>
    </div>
    <div class="hero-arch-wrap">
      <div class="hero-arch-frame" style="max-width:330px">
        <div class="hero-arch-inner">
          {render_img(post['hero_img'], post['title'], a_slug, priority=True, sizes="(max-width: 760px) 80vw, 330px")}
        </div>
      </div>
    </div>
  </div>
</section>

<article class="section">
  <div class="container article-shell article-prose">
    {"".join(sections_html)}

    <div class="academy-card" style="margin-top:36px">
      <div>
        <span class="post-tag">ATELIERUL DE SPRÂNCENE ADELA CZITRON • PITEȘTI</span>
        <h3>Vrei o programare în salon sau vrei să stăpânești tehnica la un curs 1-la-1?</h3>
        <p style="margin-top:8px">Scrie-mi pe WhatsApp la 0785 697 475 și îți răspund cu toate detaliile, fie pentru o ședință în atelierul de pe Str. Ana Ipătescu nr. 2, fie pentru un curs individual adaptat nivelului tău.</p>
      </div>
      <div class="hero-ctas" style="margin-bottom:0">
        <a class="btn btn-primary" href="{BRAND['whatsapp_url']}?text=Bun%C4%83%2C%20Adela!%20Am%20citit%20articolul%20de%20pe%20site%20%C8%99i%20a%C8%99%20dori%20mai%20multe%20detalii." target="_blank" rel="noopener noreferrer">Scrie-i Adelei pe WhatsApp</a>
        <a class="btn btn-outline" href="../../cursuri-academie/">Vezi Cursurile 1-la-1</a>
      </div>
    </div>

    <div style="margin-top:36px">
      <h3>Citește și alte studii de caz din atelier</h3>
      <div class="hero-ctas" style="margin-top:12px">
        {"".join(other_links)}
      </div>
    </div>
  </div>
</article>

{render_faqs_html(post["faqs"], "Întrebări frecvente pe această temă")}
"""
        a_jld = build_json_ld(
            a_slug,
            post["meta_title"],
            post["meta_desc"],
            [("Acasă", ""), ("Blog", "blog/"), (post["tag"], a_slug)],
            faqs=post["faqs"],
            extra_nodes=extra,
        )
        write_page(
            a_slug,
            render_shell(
                a_slug,
                post["meta_title"],
                post["meta_desc"],
                a_body,
                a_jld,
                active_nav="blog/",
                og_image_rel=MANIFEST[post["hero_img"]]["1200w"]["file"],
            ),
        )


# ==============================================================================
# 10. CONTACT (/contact/)
# ==============================================================================
def build_arrival():
    slug = "cum-ajung/"
    title = "Cum ajung la Atelierul de Sprâncene Pitești | Tur 360°"
    desc = "Strada Ana Ipătescu nr. 2, bloc 2, scara A, ap. 1, Pitești. Vezi intrarea în turul 360° din stradă și deschide traseul spre atelierul Adelei Czitron."
    interior_photo = "https://www.google.com/maps/place/Atelierul+de+Spr%C3%A2ncene+Adela+Czitron/@44.8599652,24.8693839,3a,75y,90t/data=!3m8!1e2!3m6!1sCIABIhDlO9_QXKUY3TUoDuipFK4P!2e10!3e12!6shttps:%2F%2Flh3.googleusercontent.com%2Fgps-cs-s%2FALf8eb7q9YpKHIvjbGy4zqJvmkG653o78Zp57gOfrvAwv-PLceZnWGVp1a_DRtW648s6_D-ZIUzevWTfXhGb0PB-fWKpTwqJHPMfx5bRzwzivQ4SBjzN_k6DdY7p_gqS41nKvjJTGyeeTvGc3r26%3Dw203-h360-k-no!7i2268!8i4032!4m9!3m8!1s0x40b2bdec6aff1837:0x4691771318e128db!8m2!3d44.8598964!4d24.8694595!10e5!14m1!1BCgIgAQ!16s%2Fg%2F11xnn05jzq"
    # Official Maps embeds. The profile's default panorama shows staircase C.
    scenes = [
        ("Intrarea", "Caută plăcuța „BL. 2, SC. A”. Numărul afișat de Street View indică poziția camerei în stradă.",
         "https://www.google.com/maps/embed?pb=!4v1798480634042!6m8!1m7!1srjmhEEwM48zQUJIfA5Zawg!2m2!1d44.86015800582737!2d24.86971018582343!3f124.78384686985643!4f0!5f0.7820865974627469",
         "https://www.google.com/maps/@?api=1&map_action=pano&pano=rjmhEEwM48zQUJIfA5Zawg&heading=124.78&pitch=0"),
        ("Din stradă", "Urmează fațada din dreapta până la copertina albă.",
         "https://www.google.com/maps/embed?pb=!4v1798480569487!6m8!1m7!1sdSgSKPa79waISmoQAADAaA!2m2!1d44.86005782049578!2d24.86949790462348!3f78.25596315789487!4f0!5f0.7820865974627469",
         "https://www.google.com/maps/@?api=1&map_action=pano&pano=dSgSKPa79waISmoQAADAaA&heading=78.26&pitch=0"),
        ("De la colț", "Copertina albă „Illusion” și treptele scării A se văd una lângă alta.",
         "https://www.google.com/maps/embed?pb=!4v1798480658698!6m8!1m7!1sH1J6WWAw_BNbWsf-HIfIdA!2m2!1d44.86021286223184!2d24.86982391657314!3f201.13226792248747!4f0!5f0.7820865974627469",
         "https://www.google.com/maps/@?api=1&map_action=pano&pano=H1J6WWAw_BNbWsf-HIfIdA&heading=201.13&pitch=0"),
        ("Hartă", "Pe hartă vezi profilul atelierului. Pe stradă, caută copertina albă de lângă scara A.",
         "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d2828.117809294447!2d24.8694595!3d44.8598964!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x40b2bdec6aff1837%3A0x4691771318e128db!2sAtelierul%20de%20Spr%C3%A2ncene%20Adela%20Czitron!5e0!3m2!1sro!2sro!4v1798480508865!5m2!1sro!2sro",
         BRAND['maps_url']),
    ]
    links = "".join(
        f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer" data-scene="{esc(embed)}" data-hint="{esc(hint)}">{label}</a>'
        for label, hint, embed, url in scenes
    )
    body = f"""<section class="arrival">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Cum ajung</span></nav>
    <div class="arrival-grid">
      <div class="arrival-copy">
        <p class="eyebrow">Atelierul de Sprâncene • Pitești</p>
        <h1>Cum ajung la atelier</h1>
        <p class="arrival-address">Strada Ana Ipătescu nr. 2<br><strong>Bloc 2, scara A, apartament 1</strong></p>
        <p>Caută copertina albă „Illusion”. Chiar lângă ea, în dreapta, se vede plăcuța albastră „BL. 2, SC. A”.</p>
        <a class="btn btn-primary" href="{esc(BRAND['directions_url'])}" target="_blank" rel="noopener noreferrer">Traseu spre scara A ↗</a>
        <p class="arrival-help">Ai nevoie de un reper? <a href="tel:{BRAND['phone_e164']}">Sună la {esc(BRAND['phone_display'])}</a></p>
      </div>
      <div class="arrival-tour" id="tur-360" data-tour>
        <div class="tour-stage">
          <a class="tour-start" href="{esc(scenes[0][3])}" target="_blank" rel="noopener noreferrer">
            <span class="eyebrow">Google Street View</span>
            <span class="tour-title">Exteriorul atelierului</span>
            <span class="btn btn-primary">Pornește turul 360°</span>
          </a>
        </div>
        <div class="tour-views" role="group" aria-label="Vederi din Google Maps">{links}</div>
        <p class="tour-hint" aria-live="polite">Alege o vedere pentru a încărca imaginile din Google Maps.</p>
        <a class="tour-external" hidden href="{esc(scenes[0][3])}" target="_blank" rel="noopener noreferrer">Deschide în Google Maps ↗</a>
        <a class="inside-link" href="{esc(interior_photo)}" target="_blank" rel="noopener noreferrer">
          <span>În atelier</span>
          <span>Vezi fotografia pe Google Maps ↗</span>
        </a>
      </div>
    </div>
  </div>
</section>
"""
    jld = build_json_ld(slug, title, desc, [("Acasă", ""), ("Cum ajung", slug)])
    write_page(slug, render_shell(slug, title, desc, body, jld, active_nav=slug))


def build_contact():
    slug = "contact/"
    title = "Contact & Programări Pitești (Ana Ipătescu 2) | Adela Czitron"
    desc = "Contact Atelierul de Sprâncene Adela Czitron Pitești, Strada Ana Ipătescu nr. 2, bl. 2, sc. A, ap. 1. Programări și cursuri 1-la-1: 0785 697 475."
    faqs = [
        (
            "Se poate veni fără programare în prealabil?",
            "Lucrăm exclusiv pe bază de programare, deoarece atât clientele din salon cât și cursantele de la cursurile 1-la-1 beneficiază de timp dedicat integral, fără întreruperi.",
        ),
        (
            "Care este cea mai rapidă metodă de programare?",
            "Cel mai rapid îmi poți lăsa un mesaj pe WhatsApp la 0785 697 475. Atunci când sunt în timpul unei proceduri sau al unui curs nu pot răspunde imediat la apel, dar revin la toate mesajele imediat ce termin ședința.",
        ),
        (
            "Cum găsesc exact intrarea pe Strada Ana Ipătescu nr. 2 în Pitești?",
            "Atelierul este situat central în Pitești, pe Strada Ana Ipătescu nr. 2, bloc 2, scara A, apartament 1 (cod poștal 110001). Ca reper, caută copertina albă „Illusion” de lângă scara A.",
        ),
    ]

    body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Contact &amp; Locație Pitești</span></nav>
    <h1>Contact, Adresă și Programări în Pitești</h1>
    <div class="quick-answer-box" style="max-width:780px">
      <strong>Adresă verificată:</strong> Strada Ana Ipătescu nr. 2, bl. 2, sc. A, ap. 1, 110001 Pitești, jud. Argeș • <strong>Telefon &amp; WhatsApp:</strong> <a href="tel:{BRAND['phone_e164']}" style="text-decoration:underline">{esc(BRAND['phone_display'])}</a> • <strong>Instagram:</strong> <a href="{esc(BRAND['instagram_url'])}" target="_blank" rel="noopener noreferrer" style="text-decoration:underline">{esc(BRAND['instagram_handle'])}</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="container academy-two-grid">
    <div class="academy-card">
      <div>
        <span class="post-tag">PROGRAMĂRI SALON &amp; CURSURI 1-LA-1</span>
        <h3>Scrie direct pe WhatsApp sau sună</h3>
        <p style="margin-top:10px">Pentru o programare rapidă în salon, scrie-mi ce procedură îți dorești și în ce interval orar îți este mai comod. Pentru cursurile individuale 1-la-1, scrie cuvântul <strong>CURS</strong> și nivelul tău actual.</p>
        <p style="margin-top:12px"><strong>Telefon:</strong> {esc(BRAND['phone_display'])}<br>
        <strong>Instagram:</strong> {esc(BRAND['instagram_handle'])}<br>
        <strong>Program:</strong> Pe bază de programare (Luni până Sâmbătă)</p>
      </div>
      <div class="hero-ctas" style="margin-bottom:0">
        <a class="btn btn-primary" href="{BRAND['whatsapp_url']}?text=Bun%C4%83%2C%20Adela!%20A%C8%99%20dori%20o%20programare%20%C3%AEn%20atelierul%20din%20Pite%C8%99ti." target="_blank" rel="noopener noreferrer">Deschide WhatsApp</a>
        <a class="btn btn-outline" href="tel:{BRAND['phone_e164']}">Apelează {esc(BRAND['phone_display'])}</a>
      </div>
    </div>

    <div class="academy-card">
      <div>
        <span class="post-tag">LOCAȚIE CENTRALĂ ÎN PITEȘTI</span>
        <h3>Atelierul de Sprâncene Adela Czitron</h3>
        <p style="margin-top:10px"><strong>Adresă completă:</strong><br>{esc(BRAND['street'])}<br>Cod poștal {esc(BRAND['postal_code'])}, {esc(BRAND['city'])}, județul {esc(BRAND['county'])}</p>
        <p style="margin-top:12px">Caută copertina albă „Illusion” de lângă scara A. Poți vedea intrarea din stradă în turul 360°.</p>
      </div>
      <div class="hero-ctas" style="margin-bottom:0">
        <a class="btn btn-primary" href="../cum-ajung/#tur-360">Tur 360° • Google Maps</a>
        <a class="btn btn-outline" href="{esc(BRAND['directions_url'])}" target="_blank" rel="noopener noreferrer">Traseu Google Maps ↗</a>
      </div>
    </div>
  </div>
</section>

{render_finder_widget()}

{render_faqs_html(faqs)}
"""
    jld = build_json_ld(slug, title, desc, [("Acasă", ""), ("Contact", slug)], faqs=faqs)
    write_page(slug, render_shell(slug, title, desc, body, jld, active_nav=slug))


# ==============================================================================
# 11. LEGAL PAGES & 404
# ==============================================================================
def build_legal_and_404():
    # Privacy
    p_slug = "politica-de-confidentialitate/"
    p_title = "Politică de Confidențialitate | Adela Czitron Pitești"
    p_desc = "Informații despre confidențialitatea datelor pe site-ul Atelierul de Sprâncene Adela Czitron Pitești (zero cookie-uri publicitare de urmărire)."
    p_body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Politică de Confidențialitate</span></nav>
    <h1>Politică de Confidențialitate și Cookie-uri</h1>
  </div>
</section>
<section class="section">
  <div class="container article-shell article-prose">
    <h2>1. Fără cookie-uri de urmărire sau publicitate pe site</h2>
    <p>Acest website de prezentare al Atelierului de Sprâncene Adela Czitron din Pitești este construit static, fără scripturi invazive de profilare publicitară și fără formulare care să stocheze datele dumneavoastră într-o bază de date externă pe server.</p>
    <p>Pe pagina „Cum ajung”, harta și panoramele se încarcă de la Google doar după ce alegeți o vedere sau porniți turul. Google primește atunci date tehnice precum adresa IP a dispozitivului. <a href="https://policies.google.com/privacy?hl=ro" target="_blank" rel="noopener noreferrer">Politica de confidențialitate Google</a></p>
    <h2>2. Cum ne contactați</h2>
    <p>Atunci când apăsați pe butoanele de telefon, WhatsApp, Instagram sau Google Maps, sunteți direcționat către aplicația respectivă pentru a comunica direct cu Adela Czitron la numărul {esc(BRAND['phone_display'])}. Datele transmise voluntar în conversație (nume, număr de telefon, preferința de programare sau înscriere la curs) sunt folosite strict pentru confirmarea programării sau a cursului solicitat.</p>
    <h2>3. Drepturile dumneavoastră conform GDPR</h2>
    <p>Aveți oricând dreptul de acces, rectificare sau ștergere a datelor de contact transmise în vederea unei programări, printr-un mesaj direct la numărul {esc(BRAND['phone_display'])}.</p>
  </div>
</section>
"""
    p_jld = build_json_ld(p_slug, p_title, p_desc, [("Acasă", ""), ("Politică de Confidențialitate", p_slug)])
    write_page(p_slug, render_shell(p_slug, p_title, p_desc, p_body, p_jld, noindex=True))

    # Terms
    t_slug = "termeni-si-conditii/"
    t_title = "Termeni și Condiții | Adela Czitron Pitești"
    t_desc = "Termeni și condiții de utilizare a website-ului Atelierul de Sprâncene Adela Czitron Pitești."
    t_body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Termeni și Condiții</span></nav>
    <h1>Termeni și Condiții de Utilizare</h1>
  </div>
</section>
<section class="section">
  <div class="container article-shell article-prose">
    <h2>1. Scopul site-ului</h2>
    <p>Informațiile, fotografiile cu lucrări reale și ghidurile publicate pe acest site aparțin Atelierului de Sprâncene Adela Czitron ({esc(BRAND['full_address'])}) și au rol informativ pentru cliente și cursante.</p>
    <h2>2. Drepturi de autor asupra fotografiilor</h2>
    <p>Toate portretele și fotografiile înainte și după cu lucrări din atelier sunt proprietatea Adela Czitron și nu pot fi preluate sau folosite în scop comercial de alte saloane ori pagini fără acordul scris al autoarei.</p>
    <h2>3. Programări și reprogramări</h2>
    <p>Programările în salon și stabilirea zilelor pentru cursurile individuale 1-la-1 se confirmă direct telefonic sau pe WhatsApp la {esc(BRAND['phone_display'])}. Dacă intervine o situație neprevăzută, vă rugăm să anunțați cu cel puțin 24 de ore înainte pentru a putea oferi locul unei alte cliente.</p>
  </div>
</section>
"""
    t_jld = build_json_ld(t_slug, t_title, t_desc, [("Acasă", ""), ("Termeni și Condiții", t_slug)])
    write_page(t_slug, render_shell(t_slug, t_title, t_desc, t_body, t_jld, noindex=True))

    # 404.html at root
    e_title = "Pagina nu a fost găsită | Atelierul de Sprâncene Adela Czitron"
    e_desc = "Pagina căutată nu există sau a fost mutată. Revino pe pagina principală a Atelierului de Sprâncene Adela Czitron din Pitești."
    e_body = """
<section class="section">
  <div class="container" style="text-align:center;max-width:620px">
    <span class="eyebrow">EROARE 404</span>
    <h1 style="font-size:2.6rem;margin-bottom:14px">Pagina căutată nu a fost găsită</h1>
    <p style="color:var(--ink-soft);margin-bottom:24px">Linkul poate fi vechi sau scris incomplet. Poți reveni oricând la pagina principală, la lista de servicii sau la cursurile individuale 1-la-1 din Pitești.</p>
    <div class="hero-ctas" style="justify-content:center">
      <a class="btn btn-primary" href="./">Înapoi la Pagina Principală</a>
      <a class="btn btn-outline" href="cursuri-academie/">Cursuri 1-la-1</a>
      <a class="btn btn-outline" href="contact/">Contact Pitești</a>
    </div>
  </div>
</section>
"""
    e_jld = build_json_ld("", e_title, e_desc, [])
    # GitHub Pages serves this file at the requested URL, including nested paths.
    missing_page = render_shell("", e_title, e_desc, e_body, e_jld, noindex=True)
    (ROOT / "404.html").write_text(missing_page.replace("<head>", '<head>\n  <base href="/">', 1), encoding="utf-8")


# ==============================================================================
# 12. DISCOVERY FILES: sitemap.xml, robots.txt, llms.txt, llms-full.txt, feed.xml, manifest
# ==============================================================================
def build_discovery_files():
    indexable_slugs = [
        "",
        "servicii/",
        "laminare-sprancene-pitesti/",
        "laminare-gene-korean-pitesti/",
        "cursuri-academie/",
        "galerie/",
        "despre-adela/",
        "recenzii/",
        "blog/",
        *[f"blog/{p['slug']}/" for p in BLOG_POSTS],
        "cum-ajung/",
        "contact/",
    ]

    # sitemap.xml with xhtml:link hreflang
    url_nodes = []
    for s in indexable_slugs:
        loc = f"{SITE_URL}{s}"
        url_nodes.append(
            f"  <url>\n"
            f"    <loc>{esc(loc)}</loc>\n"
            f"    <lastmod>{BRAND['date_published']}</lastmod>\n"
            f'    <xhtml:link rel="alternate" hreflang="ro" href="{esc(loc)}"/>\n'
            f'    <xhtml:link rel="alternate" hreflang="x-default" href="{esc(loc)}"/>\n'
            f"  </url>"
        )
    sitemap_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(url_nodes)
        + "\n</urlset>\n"
    )
    (ROOT / "sitemap.xml").write_text(sitemap_xml, encoding="utf-8")

    # robots.txt welcoming search & AI search engines
    robots_txt = f"""User-agent: *
Allow: /

User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: GPTBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: {SITE_URL}sitemap.xml
"""
    (ROOT / "robots.txt").write_text(robots_txt, encoding="utf-8")

    # llms.txt & llms-full.txt (GEO / AI Browsing readiness)
    llms_txt = f"""# {BRAND['name']} (Pitești, România)

> Atelier specializat în stilizarea sprâncenelor, rarefiere mecanică, tonare, vopsire cu henna sau vopsea chimică, laminare sprâncene, laminare gene tehnica coreeană (Korean Lash Lift) și cursuri fizice individuale 1-la-1 în Pitești, fondat de trainer brow artist Adela Czitron (peste 10 ani de experiență).

## Date oficiale verificate (NAP)
- Denumire: {BRAND['name']}
- Trainer & Fondator: {BRAND['person']} ({BRAND['role']}, 10+ ani experiență)
- Adresă: {BRAND['full_address']}
- Telefon & WhatsApp: {BRAND['phone_display']} ({BRAND['phone_e164']})
- Instagram: {BRAND['instagram_url']} ({BRAND['instagram_handle']})
- Evaluare Google Maps: {BRAND['rating_value']} / 5 ({BRAND['rating_count']} recenzii publice, Laureat Firma de Aur)
- Parteneriat oficial: Ambasador {BRAND['ambassador_brand']} (cod 10% reducere: {BRAND['ambassador_code']})

## Pagini principale
- [Acasă]({SITE_URL}): Prezentare atelier, servicii, transformări înainte și după, cursuri 1-la-1 și recenzii.
- [Servicii Salon Pitești]({SITE_URL}servicii/): Comparație completă între procedurile pentru sprâncene și gene.
- [Laminare, Tonare și Stilizare Sprâncene Pitești]({SITE_URL}laminare-sprancene-pitesti/): Rarefiere mecanică, tonare, laminare și vopsire fir cu fir.
- [Laminare Gene Tehnica Coreeană (Korean Lash Lift) Pitești]({SITE_URL}laminare-gene-korean-pitesti/): Curbură de la baza genelor timp de până la 7 săptămâni, ideală și pentru gene scurte sau drepte.
- [Cursuri Fizice Individuale 1-la-1 Pitești]({SITE_URL}cursuri-academie/): Stilizare de bază în 2 zile (1.750 lei), laminare sprâncene sau Korean Lash Lift (950 lei fiecare), pachet de laminare în 2 zile (1.750 lei) și masterclass de perfecționare.
- [Galerie Foto Înainte și După]({SITE_URL}galerie/): 28 de fotografii reale din atelier, fără filtre.
- [Despre Adela Czitron]({SITE_URL}despre-adela/): Experiență, filosofie de lucru și formare individuală.
- [Recenzii Cliente]({SITE_URL}recenzii/): Evaluări reale 5.0 / 5 pe Google Maps.
- [Cum ajung la atelier]({SITE_URL}cum-ajung/): Traseu spre scara A și trei panorame Street View din exterior.
- [Contact și Adresă Pitești]({SITE_URL}contact/): Str. Ana Ipătescu nr. 2, Pitești, telefon și WhatsApp.

## Ghiduri și studii de caz pe blog
""" + "\n".join(
        f"- [{p['title']}]({SITE_URL}blog/{p['slug']}/): {p['quick_answer']}" for p in BLOG_POSTS
    ) + "\n"
    (ROOT / "llms.txt").write_text(llms_txt, encoding="utf-8")

    llms_full_parts = [llms_txt, "\n## Conținut detaliat studii de caz și întrebări frecvente\n"]
    for p in BLOG_POSTS:
        llms_full_parts.append(f"\n### {p['title']}\nURL: {SITE_URL}blog/{p['slug']}/\nRezumat: {p['quick_answer']}\n")
        for sh, paras in p["sections"]:
            llms_full_parts.append(f"#### {sh}\n" + "\n\n".join(paras) + "\n")
    (ROOT / "llms-full.txt").write_text("\n".join(llms_full_parts), encoding="utf-8")

    # feed.xml (RSS 2.0)
    rss_items = []
    for p in BLOG_POSTS:
        link = f"{SITE_URL}blog/{p['slug']}/"
        rss_items.append(
            f"    <item>\n"
            f"      <title>{esc(p['title'])}</title>\n"
            f"      <link>{esc(link)}</link>\n"
            f"      <guid>{esc(link)}</guid>\n"
            f"      <description>{esc(p['quick_answer'])}</description>\n"
            f"      <pubDate>Sun, 27 Dec 2026 07:00:00 +0200</pubDate>\n"
            f"    </item>"
        )
    feed_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<rss version="2.0">\n'
        "  <channel>\n"
        f"    <title>Blog {esc(BRAND['name'])}</title>\n"
        f"    <link>{esc(SITE_URL)}blog/</link>\n"
        f"    <description>Studii de caz reale și ghiduri despre stilizarea sprâncenelor, tonare, Korean Lash Lift și cursuri 1-la-1 în Pitești.</description>\n"
        "    <language>ro</language>\n"
        + "\n".join(rss_items)
        + "\n  </channel>\n</rss>\n"
    )
    (ROOT / "feed.xml").write_text(feed_xml, encoding="utf-8")

    # site.webmanifest
    manifest_json = {
        "name": BRAND["name"],
        "short_name": "Adela Czitron",
        "description": "Atelierul de Sprâncene și Cursuri Individuale 1-la-1 în Pitești",
        "start_url": "./",
        "display": "standalone",
        "background_color": "#F5EFE8",
        "theme_color": "#A66D57",
        "icons": [
            {"src": "assets/brand/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "assets/brand/icon-512.png", "sizes": "512x512", "type": "image/png"},
        ],
    }
    (ROOT / "site.webmanifest").write_text(json.dumps(manifest_json, indent=2, ensure_ascii=False), encoding="utf-8")

    # _headers (for Cloudflare Pages compatibility too) & .nojekyll (for GitHub Pages clean static serving)
    headers_txt = """/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: SAMEORIGIN
  Referrer-Policy: strict-origin-when-cross-origin

/assets/*
  Cache-Control: public, max-age=31536000, immutable
"""
    (ROOT / "_headers").write_text(headers_txt, encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")

    readme_md = f"""# {BRAND['name']} · Pitești

Website oficial de prezentare, portofoliu Înainte & După, blog educațional și pagină de înscriere la cursurile fizice individuale 1-la-1 susținute de **Adela Czitron** în Pitești (`{BRAND['full_address']}`).

- **Site (GitHub Pages)** {SITE_URL}
- **Instagram:** [{BRAND['instagram_handle']}]({BRAND['instagram_url']})
- **Telefon / WhatsApp:** `{BRAND['phone_display']}`

## Structură și Verificare Locală

```bash
# Regenerare pagini statice, JSON-LD, sitemap.xml și llms.txt
python3 scripts/build_site.py

# Rularea testelor automate de integritate HTML, SEO/JSON-LD 1:1 și Anti-Slop
python3 scripts/check-site.py
python3 scripts/check-seo.py
python3 scripts/check-anti-slop.py
```
"""
    (ROOT / "README.md").write_text(readme_md, encoding="utf-8")


def main():
    build_home()
    build_servicii()
    build_sprancene()
    build_korean_lash()
    build_cursuri()
    build_galerie()
    build_despre()
    build_recenzii()
    build_blog()
    build_arrival()
    build_contact()
    build_legal_and_404()
    build_discovery_files()
    print(f"Built full multi-page website at {ROOT} (SITE_URL={SITE_URL})")


if __name__ == "__main__":
    main()
