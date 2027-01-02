#!/usr/bin/env python3
"""Static multi-page SEO & GEO site builder for Atelierul de Sprâncene Adela Czitron (Pitești)."""
import html
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
import json
from pathlib import Path
from urllib.parse import quote
from instagram_posts import COVER_FOCUS, INSTAGRAM_POSTS
from content_data import COURSES, BLOG_POSTS, BRAND, GALLERY_ITEMS, REAL_REVIEWS, REPO_NAME, SITE_URL

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = json.loads((ROOT / "assets" / "media-manifest.json").read_text(encoding="utf-8"))

# The archived portrait is available at its native video resolution only.
MANIFEST["arc-sprancene"] = {"1200w": {"file": "assets/video/arc-sprancene.jpg", "w": 360, "h": 640}}

MANIFEST["arc-sprancene-dupa"] = {"1200w": {"file": "assets/video/arc-sprancene-dupa.jpg", "w": 360, "h": 640}}
MANIFEST["periere-adela"] = {"1200w": {"file": "assets/images/periere-adela.jpg", "w": 360, "h": 368}}
MANIFEST["contrast-sprancene"] = {"1200w": {"file": "assets/video/contrast-sprancene.jpg", "w": 360, "h": 248}}
MANIFEST["degrade-sprancene"] = {"1200w": {"file": "assets/video/degrade-sprancene.jpg", "w": 360, "h": 640}}
MANIFEST["inceput-sprancene-adela"] = {"1200w": {"file": "assets/images/inceput-sprancene-adela.jpg", "w": 1088, "h": 1344}}
MANIFEST["probe-culoare"] = {"1200w": {"file": "assets/video/probe-culoare.jpg", "w": 720, "h": 1280}}

for frame in ("vopsea-lichida-crema", "aplicare-vopsea", "prima-clienta-trasare", "penseta-in-atelier", "oxidant-paleta", "masuratori-curs", "trusa-brow-artist"):
    MANIFEST[frame] = {"1200w": {"file": f"assets/video/{frame}.jpg", "w": 720, "h": 1280}}

MANIFEST["aplicare-vopsea"]["1200w"]["focus_y"] = 46

STUDIO_CARD = "assets/brand/adela-atelier-v2.jpg"
JOURNAL_CARD = "assets/brand/adela-jurnal-v2.jpg"

NAV_ITEMS = [
    ("Servicii", "servicii/"),
    ("Cursuri", "cursuri-academie/"),
    ("Galerie", "galerie/"),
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


PORTRAIT_CROPS = {
    "laminare-sprancene-inainte-blonda": "lamination",
    "laminare-sprancene-dupa-blonda": "lamination",
    "tonare-vopsire-sprancene-inainte": "tint",
    "tonare-vopsire-sprancene-dupa": "tint",
}

# Vertical offset of the right-hand portrait as a percentage of the source
# height. Keep lettering that spans the two portraits in its original place.
PAIR_CROPS = {
    # slug: (offset, start of photo area, end of photo area)
    "tonare-mecanica-si-chimica-sprancene": (1.9, 0, 100),
    "tonare-asimetrie-sprancene-before-after": (-5.1, 0, 100),
    "armonizare-sprancene-satena-before-after": (-8.7, 0, 78),
    "korean-lash-lift-transformare-completa": (2, 0, 62),
    "tonare-chimica-rezultat-natural": (1.9, 0, 77),
    "stilizare-sprancene-blonda-before-after": (1.7, 0, 78),
    "simetrie-sprancene-stilizare-pitesti": (1.2, 0, 78),
    "corectie-forma-sprancene-pitesti": (-1.6, 0, 78),
    "stilizare-sprancene-gene-ochi-albastri": (1.1, 0, 68),
}


def render_img(
    media_slug: str,
    alt: str,
    current_slug: str,
    priority: bool = False,
    sizes: str = "(max-width: 760px) 92vw, 380px",
    cls: str = "",
    raw: bool = False,
) -> str:
    item = MANIFEST[media_slug]
    alt_attr = f'alt="{esc(alt)}"' if alt else 'alt="" aria-hidden="true"'
    p = prefix_for(current_slug)
    if "760w" not in item:
        frame = item["1200w"]
        load = 'fetchpriority="high"' if priority else 'loading="lazy"'
        position = f' style="object-position:50% {frame["focus_y"]}%"' if "focus_y" in frame else ""
        return f'<img src="{p}{frame["file"]}" width="{frame["w"]}" height="{frame["h"]}" {alt_attr} {load} decoding="async"{position}>'
    s760 = item["760w"]
    s1200 = item["1200w"]
    v = "?v=6"
    src = f"{p}{s760['file']}{v}"
    srcset = f"{p}{s760['file']}{v} {s760['w']}w, {p}{s1200['file']}{v} {s1200['w']}w"
    load_attr = 'fetchpriority="high" decoding="async"' if priority else 'loading="lazy" decoding="async"'
    cls_attr = f' class="{esc(cls)}"' if cls else ""
    image = (
        f'<img src="{esc(src)}" srcset="{esc(srcset)}" sizes="{esc(sizes)}" '
        f'width="{s760["w"]}" height="{s760["h"]}" {alt_attr} {load_attr}{cls_attr}>'
    )
    if raw:
        return image
    if media_slug in PORTRAIT_CROPS:
        crop = PORTRAIT_CROPS[media_slug]
        return f'<span class="eye-pair portrait-{crop}" style="--ratio:.8"><span class="eye-source">{image}</span></span>'
    if media_slug not in PAIR_CROPS:
        return image
    offset, start, end = PAIR_CROPS[media_slug]
    ratio = s760["w"] / s760["h"]
    # Trim the newly exposed strip on pairs with no printed labels.
    pair_class = "eye-pair cropped-pair" if end == 100 else "eye-pair"
    if media_slug == "armonizare-sprancene-satena-before-after":
        pair_class += " caption-collar"
    if media_slug == "korean-lash-lift-transformare-completa":
        pair_class += " caption-middle"
    trim = 1 / (1 - abs(offset) / 100) + .008 if end == 100 else 1
    decorative = image.replace(f'alt="{esc(alt)}"', 'alt=""').replace('fetchpriority="high"', 'fetchpriority="auto"')
    duplicate = decorative.replace("<img ", '<img aria-hidden="true" ', 1)
    return (
        f'<span class="{pair_class}" style="--ratio:{ratio:.6f};--trim:{trim:.4f};--offset:{offset}%;--start:{start}%;--end:{end}%">'
        f'<span class="eye-source">{image}<span class="eye-right">{duplicate}</span></span></span>'
    )


def base_org_graph() -> list:
    return [
        {
            "@type": ["BeautySalon", "HealthAndBeautyBusiness", "LocalBusiness"],
            "@id": f"{SITE_URL}#salon",
            "name": BRAND["name"],
            "alternateName": "Adela Czitron Atelierul de Sprâncene Pitești",
            "url": SITE_URL,
            "image": f"{SITE_URL}{STUDIO_CARD}",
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


LESSON_SLUGS = tuple(post["slug"] for post in BLOG_POSTS if post.get("chapters"))
GEL_SLUG = "gel-de-sprancene-fara-urme-albe"
GAP_SLUG = "goluri-in-sprancene-dupa-vopsire"
GRADIENT_SLUG = "inceput-prea-patrat-sprancene"
KIT_SLUG = "prima-trusa-brow-artist"
DRAWING_SLUG = "curs-sprancene-fara-talent-la-desen"
OXIDANT_SLUG = "cum-aleg-oxidantul-pentru-vopseaua-de-sprancene"
HOME_CARE_SLUG = "pensat-acasa-intre-programari"
CLIENT_SLUG = "prima-clienta-dupa-cursul-de-sprancene"
TEXTURE_SLUG = "vopsea-lichida-sau-crema-pentru-sprancene"
ARC_SLUG = "sprancene-cu-arc-prea-ascutit"
MARKER_SLUG = "cum-desenezi-fire-cu-markerul-de-sprancene"
DIRECTION_SLUG = "directia-firelor-la-laminarea-sprancenelor"
MAPPING_SLUG = "brow-mapping-inainte-de-pensat"
NATURAL_SLUG = "cum-ceri-sprancene-naturale-la-salon"
TWEEZERS_SLUG = "cum-tii-penseta-la-pensat"
TECHNIQUE_SLUG = "greseli-vopsire-sprancene"
WAX_SLUG = "pensat-cu-ceara-sau-cu-ata"
MASCARA_SLUG = "rimel-dupa-laminarea-genelor"
PENSAT_SLUG = "sprancene-prea-subtiri-dupa-pensat"
TINT_SLUG = "cat-tine-vopseaua-pe-sprancene"
CHOICE_SLUG = "laminare-sau-stilizare-sprancene"
BROW_SLUG = "se-tund-sprancenele-dese"
GUIDE_SLUGS = {TINT_SLUG, CHOICE_SLUG, *(post["slug"] for post in BLOG_POSTS if post.get("film"))}
BROW_REQUEST = "Bună, Adela! Am citit ghidul despre sprâncene dese. Cât costă o ședință de stilizare și pensat în Pitești și când ai un loc liber?"

TOPICS = {
    "stilizare": "Stilizare", "vopsire": "Vopsire", "laminare": "Laminare",
    "gene": "Gene", "acasa": "Îngrijire acasă", "cursuri": "Cursuri",
}
PAGE_SIZE = 8
JOURNAL_PATHS = ["blog/" if i == 0 else f"blog/pagina-{i+1}/"
                 for i in range((len(BLOG_POSTS) + PAGE_SIZE - 1) // PAGE_SIZE)]

POST_BY_SLUG = {item["slug"]: item for item in BLOG_POSTS}
POST_BY_PATH = {f"blog/{item['slug']}/": item for item in BLOG_POSTS}
POST_DATES = {path: item["date"] for path, item in POST_BY_PATH.items()}
UPDATED = {"", "blog/", "servicii/", "contact/", "galerie/", "cursuri-academie/", "laminare-gene-korean-pitesti/",
           "laminare-sprancene-pitesti/", "blog/corectarea-asimetriei-sprancenelor-tonare-vopsire/",
           "blog/laminare-gene-coreeana-korean-lash-lift-ghid/",
           "blog/vopsit-sprancene-clasic-vs-henna-brows-cum-alegi/",
           "blog/deschidere-chimica-tonare-sprancene-vs-decolorare/",
           "blog/cum-alegi-cursul-de-stilizare-si-laminare-sprancene-1-la-1/",
           "blog/ingrijire-dupa-laminare-sprancene-cat-tine-efectul/"}


# These Flow images are for journal cards only. Article photos stay unchanged.
for cover, w, h in (
    ("gel-periuta", 900, 600),
    ("periere-vopsire", 900, 600),
    ("indepartare-vopsea", 900, 600),
    ("trusa-curs", 900, 600),
    ("masurare-fir", 900, 600),
    ("pensat-acasa", 900, 600),
    ("prima-clienta", 900, 600),
    ("pieptanare", 900, 600),
    ("trasare-simetrie", 900, 600),
    ("aplicare-ceara", 900, 600),
    ("mostre-vopsire", 900, 600),
    ("curs-practica", 900, 600),
    ("consultatie-atelier", 900, 600),
    ("arc-inainte", 768, 1376),
    ("arc-dupa", 768, 1376),
    ("vopsea-portret", 900, 600),
    ("oxidant-paleta", 900, 600),
    ("curs-individual", 896, 1200),
):
    MANIFEST[f"jurnal-{cover}"] = {"1200w": {"file": f"assets/atelier/jurnal-{cover}.webp", "w": w, "h": h}}

# Shared by the homepage and the journal. Percentages mark the subject in
# the source photo, independent of the order or title of the articles.
# (optional cover instead of the hero, vertical focus, width, horizontal centre in percent)
POST_COVERS = {
    GEL_SLUG: ("jurnal-gel-periuta", 47.6, 106, 50),
    GAP_SLUG: ("jurnal-periere-vopsire", 46, 103.5, 50),
    GRADIENT_SLUG: ("jurnal-indepartare-vopsea", 46, 103.5, 50),
    KIT_SLUG: ("jurnal-trusa-curs", 47.4, 106, 50),
    DRAWING_SLUG: ("jurnal-masurare-fir", 46.3, 104, 50),
    OXIDANT_SLUG: ("jurnal-oxidant-paleta", 46.8, 114, 50),
    HOME_CARE_SLUG: ("jurnal-pensat-acasa", 46.1, 112, 50),
    CLIENT_SLUG: ("jurnal-prima-clienta", 46, 103.5, 50),
    TEXTURE_SLUG: ("jurnal-vopsea-portret", 46, 103.5, 50),
    MARKER_SLUG: (None, 33.4, 63.8, 49.5),
    DIRECTION_SLUG: ("jurnal-pieptanare", 46.4, 109, 53),
    MAPPING_SLUG: ("jurnal-trasare-simetrie", 46, 103.5, 50),
    NATURAL_SLUG: (None, 50, 100, 50),
    TWEEZERS_SLUG: (None, 36.1, 63.6, 47),
    TECHNIQUE_SLUG: ("card-arch-stilizare-tonare-vopsit", 50.2, 101, 50),
    WAX_SLUG: ("jurnal-aplicare-ceara", 46, 103.5, 50),
    MASCARA_SLUG: ("korean-lash-lift-dupa-profil", 56.3, 101, 50),
    PENSAT_SLUG: (None, 49.8, 101, 50),
    "ziua-a-doua-curs-vopsire-sprancene": ("jurnal-mostre-vopsire", 47, 105, 51),
    "prima-zi-curs-sprancene": ("jurnal-curs-practica", 46, 103.5, 50),
    TINT_SLUG: ("tonare-chimica-rezultat-natural", 40, 100, 50),
    CHOICE_SLUG: ("jurnal-consultatie-atelier", 49.5, 121, 50),
    BROW_SLUG: (None, 37.4, 104, 50),
    "fotografia-de-inspiratie-forma-sprancenelor": ("simetrie-sprancene-stilizare-pitesti", 36, 100, 50),
    "cum-alegi-creionul-pentru-sprancene": (None, 38, 125, 50),
    "deschidere-chimica-tonare-sprancene-vs-decolorare": (None, 38, 100, 50),
    "laminare-gene-coreeana-korean-lash-lift-ghid": (None, 60.5, 106, 50),
    "corectarea-asimetriei-sprancenelor-tonare-vopsire": (None, 43, 100, 50),
    "cum-alegi-cursul-de-stilizare-si-laminare-sprancene-1-la-1": ("jurnal-curs-individual", 31.8, 110, 50),
    "vopsit-sprancene-clasic-vs-henna-brows-cum-alegi": ("stilizare-sprancene-blonda-before-after", 37, 100, 50),
    "ingrijire-dupa-laminare-sprancene-cat-tine-efectul": (None, 32, 100, 50),
}


# Eye midpoints on the source pair at 448px wide, scale and level in degrees.
# Keep the masks paired with the original photographs, independent of list order.
JOURNAL_PORTRAITS = {
    "simetrie-sprancene-stilizare-pitesti": ("forma", (117, 197, 1.05, 3), (339, 191, 1.074, -12)),
    "definire-sprancene-bruneta-pitesti": ("creion", (109, 211, 1.08, 4), (338, 209, 1.08, 7)),
    "tonare-mecanica-si-chimica-sprancene": ("tonare", (107, 224, .892, -1.5), (334, 215, .927, 3)),
    "tonare-asimetrie-sprancene-before-after": ("asimetrie", (112, 283, .86, -1), (340, 317, .882, 0)),
    "stilizare-sprancene-blonda-before-after": ("henna", (109, 215, .72, 0), (338, 206, .822, 0)),
}


def journal_portrait(key, title, page, priority, sizes):
    mask, left, right = JOURNAL_PORTRAITS[key]
    source = MANIFEST[key]["760w"]
    height = round(448 * source["h"] / source["w"])
    path = prefix_for(page) + source["file"]
    avif = path.removesuffix(".webp") + ".avif"
    sides = []
    for side, (x, y, scale, angle) in enumerate((left, right)):
        img = render_img(key, title if not side else "", page, priority=priority and not side, sizes=sizes, raw=True)
        focus = f"--x:{x / 448:.5%};--y:{y / height:.5%};--size:{200 * scale:g}%;--angle:{angle:g}deg"
        sides.append(
            f'<span><span class="portrait-source" style="{focus}">'
            f'<picture><source srcset="{avif}" type="image/avif">{img}</picture></span></span>'
        )
    return (
        f'<span class="portrait-pair pair-{mask}" style="--edge:image-set(url({avif}) type(&quot;image/avif&quot;),url({path}?v=6) type(&quot;image/webp&quot;))">'
        + "".join(sides) + "</span>"
    )


def render_post_cover(post, page, priority=False):
    sizes = "(max-width: 740px) 30vw, 360px" if not page else "(max-width: 640px) 35vw, (max-width: 999px) 45vw, 270px"
    if post["slug"] == ARC_SLUG:
        before = render_img("jurnal-arc-inainte", post["title"], page, priority=priority)
        after = render_img("jurnal-arc-dupa", "", page)
        return f'<span class="cover-arc"><span>{before}</span><span>{after}</span></span>'
    if post["slug"] not in POST_COVERS:
        return render_img(post.get("cover_img", post["hero_img"]), post["title"], page, priority=priority, sizes=sizes)
    override, focus, width, center = POST_COVERS[post["slug"]]
    key = override or post["hero_img"]
    if key in JOURNAL_PORTRAITS:
        return journal_portrait(key, post["title"], page, priority, sizes)
    img = render_img(key, post["title"], page, priority=priority, sizes=sizes, raw=True)
    # Reuse the measured right-hand offsets of the original comparison photos.
    if key in PAIR_CROPS:
        offset = PAIR_CROPS[key][0]
        right = render_img(key, "", page, sizes=sizes, raw=True)
        img += f'<span class="cover-right" style="--dy:{offset}%">{right}</span>'
    studio = " cover-studio" if key in {"adela-czitron-pensule-trainer", "adela-czitron-penseta-brow-artist"} else ""
    return f'<span class="cover-focus{studio}" style="--focus:{focus}%;--width:{width}%;--center:{center}%">{img}</span>'


def modified(slug):
    if slug in {
        "",
        "despre-website/",
        "servicii/",
        "laminare-sprancene-pitesti/",
        "cursuri-academie/",
        "despre-adela/",
        "blog/",
        "blog/pagina-2/",
        "blog/pagina-3/",
        "blog/pagina-4/",
        "blog/cum-alegi-cursul-de-stilizare-si-laminare-sprancene-1-la-1/",
        "blog/cum-desenezi-fire-cu-markerul-de-sprancene/",
        "blog/goluri-in-sprancene-dupa-vopsire/",
        "blog/inceput-prea-patrat-sprancene/",
        "blog/prima-trusa-brow-artist/",
        "blog/curs-sprancene-fara-talent-la-desen/",
        "blog/cum-aleg-oxidantul-pentru-vopseaua-de-sprancene/",
        "blog/pensat-acasa-intre-programari/",
        "blog/prima-clienta-dupa-cursul-de-sprancene/",
        "blog/vopsea-lichida-sau-crema-pentru-sprancene/",
        "blog/sprancene-cu-arc-prea-ascutit/",
        "blog/directia-firelor-la-laminarea-sprancenelor/",
        "blog/cum-ceri-sprancene-naturale-la-salon/",
        "blog/cum-tii-penseta-la-pensat/",
        "blog/greseli-vopsire-sprancene/",
        "blog/pensat-cu-ceara-sau-cu-ata/",
        "blog/rimel-dupa-laminarea-genelor/",
        "blog/sprancene-prea-subtiri-dupa-pensat/",
        "blog/ziua-a-doua-curs-vopsire-sprancene/",
        "blog/prima-zi-curs-sprancene/",
        "blog/cat-tine-vopseaua-pe-sprancene/",
        "blog/laminare-sau-stilizare-sprancene/",
        "blog/se-tund-sprancenele-dese/",
        "blog/fotografia-de-inspiratie-forma-sprancenelor/",
        "blog/cum-alegi-creionul-pentru-sprancene/",
        "blog/deschidere-chimica-tonare-sprancene-vs-decolorare/",
        "blog/vopsit-sprancene-clasic-vs-henna-brows-cum-alegi/",
        "blog/ingrijire-dupa-laminare-sprancene-cat-tine-efectul/",
    }:
        return "2027-01-02"
    if slug in JOURNAL_PATHS or slug in {f"blog/{ARC_SLUG}/", "blog/cum-alegi-creionul-pentru-sprancene/"}:
        return "2026-12-30"
    if slug in {"", "cursuri-academie/", f"blog/{TECHNIQUE_SLUG}/", f"blog/{TEXTURE_SLUG}/",
                "blog/ingrijire-dupa-laminare-sprancene-cat-tine-efectul/", "blog/cum-alegi-creionul-pentru-sprancene/",
                f"blog/{TINT_SLUG}/", "blog/vopsit-sprancene-clasic-vs-henna-brows-cum-alegi/",
                "servicii/", f"blog/{PENSAT_SLUG}/", f"blog/{NATURAL_SLUG}/", f"blog/{TWEEZERS_SLUG}/",
                "blog/ziua-a-doua-curs-vopsire-sprancene/", "blog/prima-zi-curs-sprancene/",
                "blog/cum-alegi-cursul-de-stilizare-si-laminare-sprancene-1-la-1/"}:
        return "2026-12-30"
    return "2026-12-29" if slug in UPDATED else POST_DATES.get(slug, BRAND["date_published"])


def rss_date(day):
    local = datetime.fromisoformat(day).replace(hour=10, tzinfo=timezone(timedelta(hours=2)))
    return format_datetime(local)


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
            "datePublished": POST_DATES.get(slug_path, "2026-12-30" if slug_path in JOURNAL_PATHS[1:] else BRAND["date_published"]),
            "dateModified": modified(slug_path),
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
        '<section class="section section-alt faq-section">'
        '<div class="container faq-layout">'
        f'<div class="section-header"><h2>{esc(heading)}</h2></div>'
        f'<div class="details-stack">{"".join(items_html)}</div>'
        "</div></section>"
    )


def treatment_icon(name):
    strokes = {
        "Laminare": "M2 16Q8 8 21 13M5 13l1-4m3 2 2-5m2 5 3-5m1 5 3-4",
        "Tonare": "M12 2C10 6 5 11 5 15a7 7 0 0 0 14 0c0-4-5-9-7-13ZM8.5 15a3.5 3.5 0 0 0 3.5 3.5",
        "Gene": "M2 11Q12 20 22 11M5 13l-2 4m6-2-1 5m7-5 1 5m3-7 3 4M3 8Q12 1 21 8",
    }
    return f'<svg class="treatment-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{strokes[name]}"/></svg>'


def render_ba_stage(before_slug, after_slug, title, current_slug, featured=False):
    sizes = "(max-width: 520px) 92vw, 440px" if featured else "(max-width: 760px) 92vw, 360px"
    img_after = render_img(after_slug, f"După: {title}", current_slug, priority=featured, sizes=sizes)
    img_before = render_img(before_slug, f"Înainte: {title}", current_slug, sizes=sizes)
    return f"""  <div class="ba-stage" data-ba-slider>
    {img_after}
    <div class="ba-before-wrap">{img_before}</div>
    <div class="ba-divider"><span class="ba-knob" aria-hidden="true">↔</span></div>
    <span class="ba-tag ba-tag-before">Înainte</span>
    <span class="ba-tag ba-tag-after">După</span>
    <input type="range" class="ba-range" min="{0 if featured else 5}" max="{100 if featured else 95}" value="50" aria-label="Compară înainte și după pentru {esc(title)}">
  </div>"""


def render_ba_slider(
    before_slug: str,
    after_slug: str,
    title: str,
    caption: str,
    current_slug: str,
    treatment: str = "",
) -> str:
    stage = render_ba_stage(before_slug, after_slug, title, current_slug)
    return f"""<article class="ba-card">
{stage}
  <div class="ba-caption">
    <h3>{treatment_icon(treatment) if treatment else ""}{esc(title)}</h3>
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
    og_image_rel: str = STUDIO_CARD,
    og_image_alt: str = "Adela Czitron, Atelierul de Sprâncene din Pitești",
    og_image_size: tuple = (1200, 630),
) -> str:
    p = prefix_for(slug_path)
    canonical = f"{SITE_URL}{slug_path}"
    robots_val = "noindex,follow" if noindex else "index,follow,max-image-preview:large"
    og_img_abs = f"{SITE_URL}{og_image_rel}"
    og_mime = "image/webp" if og_image_rel.endswith(".webp") else "image/jpeg"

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

    post = POST_BY_PATH.get(slug_path, {})
    course_page = slug_path == "cursuri-academie/" or post.get("offer") == "programa"
    cta = "Înscrieri" if course_page else "Programări"
    message = {
        f"blog/{BROW_SLUG}/": BROW_REQUEST,
        "cursuri-academie/": "Bună, Adela! Mă interesează un curs individual. Ce date sunt disponibile?",
        "laminare-sprancene-pitesti/": "Bună, Adela! Aș dori o programare pentru sprâncene în Pitești.",
        "laminare-gene-korean-pitesti/": "Bună, Adela! Ce locuri ai disponibile pentru Korean Lash Lift?",
    }.get(slug_path, "Bună, Adela! Aș dori o programare sau detalii despre cursuri în Pitești.")
    wa_programare = whatsapp(post.get("request", message))
    guide_css = f'\n  <link rel="stylesheet" href="{p}assets/brow-study.css?v=3">' if post.get("slug") in GUIDE_SLUGS | {BROW_SLUG} else ""

    if post and not guide_css:
        guide_css = f'\n  <link rel="stylesheet" href="{p}assets/journal.css?v=1">'

    if slug_path in JOURNAL_PATHS:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/archive.css?v=1">'
    if (slug_path == "" or slug_path in JOURNAL_PATHS) and not noindex:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/covers.css?v=11">'
    if post.get("slug") in LESSON_SLUGS:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/prima-zi.css?v=2">'
    if post.get("preferences"):
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/natural.css?v=1">'
    if post.get("checklist"):
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/prima-clienta.css?v=1">'
    if post.get("slug") == ARC_SLUG:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/arc.css?v=1">'
    if post.get("slug") == MARKER_SLUG:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/marker.css?v=1">'
    if post.get("slug") == DIRECTION_SLUG:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/directia-firelor.css?v=1">'
    if post.get("slug") == GEL_SLUG:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/gel.css?v=1">'
    if post.get("slug") == GAP_SLUG:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/contrast.css?v=1">'
    if post.get("slug") == GRADIENT_SLUG:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/degrade.css?v=1">'
    if post.get("slug") == DRAWING_SLUG:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/repere.css?v=1">'
    if post.get("slug") == MAPPING_SLUG:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/mapping.css?v=1">'
    if post.get("slug") == MASCARA_SLUG:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/rimel.css?v=1">'
    if post.get("slug") == PENSAT_SLUG:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/pensat.css?v=1">'
    if post.get("slug") == TINT_SLUG:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/durata-vopsire.css?v=1">'
    if post.get("slug") in GUIDE_SLUGS:
        guide_css += f'\n  <link rel="stylesheet" href="{p}assets/laminare-sau-stilizare.css?v=1">'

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
  <meta property="og:type" content="{'article' if post else 'website'}">
  <meta property="og:locale" content="ro_RO">
  <meta property="og:site_name" content="{esc(BRAND['name'])}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta property="og:image" content="{esc(og_img_abs)}">
  <meta property="og:image:type" content="{og_mime}">
  <meta property="og:image:width" content="{og_image_size[0]}">
  <meta property="og:image:height" content="{og_image_size[1]}">
  <meta property="og:image:alt" content="{esc(og_image_alt)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{esc(og_img_abs)}">
  <meta name="twitter:image:alt" content="{esc(og_image_alt)}">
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
  <link rel="stylesheet" href="{p}assets/site.css?v=54">{guide_css}
  <script type="application/ld+json">{json_ld}</script>
</head>
<body id="top">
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
        <a class="btn btn-primary btn-sm header-cta-desktop" data-booking href="{esc(wa_programare)}" target="_blank" rel="noopener noreferrer">{cta} <span aria-hidden="true">↗</span></a>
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
      <nav class="footer-nav" aria-label="Pagini din subsol">{"".join(nav_links)}<a href="#top" aria-label="Înapoi sus">Sus ↑</a></nav>
    <div class="footer-minimal-row">
        <div class="footer-min-col">
          <div class="footer-brand-row">
            <img src="{p}assets/brand/logo-ac-light.webp" width="32" height="32" alt="Logo Adela Czitron" class="footer-brand-logo" loading="lazy">
            <div>
              <a class="footer-title" href="{esc(href_to('', slug_path))}">ADELA CZITRON</a>
              <p class="footer-min-sub">Atelierul de Sprâncene • Pitești</p>
              <p class="footer-reading"><a href="{esc(href_to('despre-adela/', slug_path))}">Despre Adela</a> • <a href="{esc(href_to('blog/', slug_path))}">Blog</a> • <a href="{esc(href_to('recenzii/', slug_path))}">Recenzii</a></p>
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
        <span>© 2026 Atelierul de Sprâncene Adela Czitron • <a href="{esc(href_to('politica-de-confidentialitate/', slug_path))}">Confidențialitate</a> • <a href="{esc(href_to('termeni-si-conditii/', slug_path))}">Termeni</a><span hidden data-cookie-settings> • <button type="button" class="cookie-settings" data-stats-open aria-controls="atelier-stats">Setări cookie-uri</button></span></span>
        <span><a href="https://wsod.cloud/website" target="_blank" rel="noopener">Creare site &amp; SEO · WSOD</a></span>
      </div>
    </div>
  </footer>

  <aside id="atelier-stats" aria-labelledby="stats-title" hidden>
    <div class="stats-copy">
      <h2 id="stats-title">Cookie-uri și statistici</h2>
      <p>Cu acordul dvs., măsurăm vizitele și clicurile pe butoanele de contact. <a href="{esc(href_to('politica-de-confidentialitate/', slug_path))}#statistici">Detalii</a></p>
      <p data-stats-state hidden></p>
    </div>
    <div class="cookie-actions">
      <button type="button" data-stats-deny>Refuz</button>
      <button type="button" data-stats-allow>Accept</button>
    </div>
    <button type="button" class="cookie-settings" data-cookie-open data-stats-map hidden aria-haspopup="dialog">Setări Google Maps și tur 360°</button>
  </aside>

  <dialog class="cookie-panel" aria-labelledby="cookie-title" aria-describedby="cookie-info cookie-save" data-cookie-dialog>
    <button class="cookie-close" type="button" data-cookie-close aria-label="Închide fără modificări">×</button>
    <p class="eyebrow">Setări cookie-uri</p>
    <h2 id="cookie-title">Google Maps și turul 360°</h2>
    <p id="cookie-info">Pentru afișarea hărții și a turului virtual, Google primește adresa IP și informații despre browser și poate utiliza cookie-uri. Refuzul nu afectează accesul la datele de contact sau posibilitatea de a face o programare.</p>
    <p id="cookie-save">Puteți modifica oricând această opțiune din „Setări cookie-uri”, separat de acordul pentru statistici.</p>
    <a class="cookie-policy" href="{esc(href_to('politica-de-confidentialitate/', slug_path))}#harta">Cum folosim datele</a>
    <p class="cookie-status" data-cookie-status></p>
    <div class="cookie-actions">
      <button type="button" data-cookie-deny>Refuz</button>
      <button type="button" data-cookie-allow>Accept</button>
    </div>
  </dialog>
  <div class="cookie-feedback" role="status" aria-live="polite" hidden data-cookie-feedback></div>

  <div class="mobile-sticky-bar" aria-label="Contact rapid pe mobil">
    <a class="btn btn-outline" href="tel:{BRAND['phone_e164']}" aria-label="Sună la {esc(BRAND['phone_display'])}"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M5 3h3l2 5-2 2c1 2.7 3.3 5 6 6l2-2 5 2v3c0 1.1-.9 2-2 2C10 20 4 14 3 5c0-1.1.9-2 2-2Z"/></svg>Sună</a>
    <a class="btn btn-primary" data-booking href="{esc(wa_programare)}" target="_blank" rel="noopener noreferrer">
      <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><path d="M21.5 11.6a9.5 9.5 0 0 1-13.8 8.5L2 22l1.8-5.8a9.5 9.5 0 1 1 17.7-4.6Z"/><path fill="currentColor" stroke="none" d="M8 6.7h1l1.3 3-1 1.4q1.2 2.4 3.9 3.6l1.3-1.6 3.1 1.5q0 2.8-3.1 2.7Q8.2 16 6.7 9.6q-.2-2 1.3-2.9Z"/></svg>WhatsApp</a>
  </div>

{render_lightbox() if 'class="gallery-item"' in body_html else ""}

  <script defer src="{p}assets/site.js?v=22"></script>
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


def whatsapp(message):
    return BRAND["whatsapp_url"] + "?text=" + quote(message)


# The same procedure, timing and contact request appear in both booking paths.
TREATMENTS = [
    ("stilizare", "Stilizare și pensat", "45 min", "3 la 4 săptămâni",
     "procedura-masurare-ata-simetrie", "Vreau să dau formă sprâncenelor",
     "Stabilim forma după trăsăturile tale. Acolo unde firele sunt prea dese, putem face și rarefiere mecanică."),
    ("tonare", "Tonare și vopsire", "45-60 min", "4 la 6 săptămâni",
     "card-arch-stilizare-tonare-vopsit", "Sprâncenele sunt prea închise",
     "Dacă sprâncenele sunt prea închise sau reci față de culoarea părului, alegem o nuanță potrivită prin decolorare chimică (tonare) și vopsire."),
    ("vopsire", "Stilizare cu henna sau vopsea", "60 min", "3 la 5 săptămâni pe fir",
     "procedura-arhitectura-pasta-sprancene", "Am goluri sau vreau mai multă definire",
     "Aleg între henna și vopsea chimică după fir și piele. Efectul natural sau grafic ține de tehnica de aplicare. Acopăr golurile prin vopsire fir cu fir."),
    ("laminare", "Laminare sprâncene", "75-90 min", "5 la 7 săptămâni",
     "card-arch-laminare-sprancene", "Firele cresc în direcții diferite",
     "Așezăm firele rebele sau ondulate în direcția potrivită pentru forma sprâncenelor tale."),
    ("gene", "Korean Lash Lift", "90 min", "până la 7 săptămâni",
     "card-arch-korean-lash-lift", "Vreau gene curbate fără extensii",
     "Laminarea coreeană ridică genele naturale de la bază. Aleg curbura după lungimea și direcția firelor tale."),
]


def treatment_request(name):
    return whatsapp(f"Bună, Adela! Mă interesează procedura «{name}». Îmi poți spune tariful și când ai un loc liber?")


def render_treatment(treatment):
    key, name, duration, effect, photo, goal, description = treatment
    page = "../laminare-gene-korean-pitesti/" if key == "gene" else "../laminare-sprancene-pitesti/"
    if key in ("tonare", "vopsire"):
        page += "#tonare-vopsit"
    detail = esc(description)
    if key == "gene":
        detail += f' <a href="../blog/{MASCARA_SLUG}/">Când poți folosi rimel după laminare?</a>'
    if key == "stilizare":
        detail += f' <a href="../blog/{GEL_SLUG}/#in-atelier">Cum fixez firele cu gel acasă?</a>'
        detail += f'<br><a class="section-side-link" href="../blog/{PENSAT_SLUG}/">Cum păstrăm grosimea la pensat?</a>'
        detail += f'<br><a class="section-side-link" href="../blog/{ARC_SLUG}/#comparatie">Arc prea ascuțit · Înainte și după →</a>'
    if key == "vopsire":
        detail += f' <a href="../blog/{TINT_SLUG}/">Cât ține culoarea pe piele și pe fir?</a>'
        detail += f' <a href="../blog/{GAP_SLUG}/#contrast">De ce se văd uneori mai tare golurile?</a>'
        detail += f'<br><a class="section-side-link" href="../blog/{GRADIENT_SLUG}/#degradeu">Cum arată un început în degradeu? →</a>'
    return f"""<details class="offer treatment" name="proceduri" id="{key}">
      <summary>
        <span class="offer-photo" aria-hidden="true">{render_img(photo, name, "servicii/", sizes="68px")}</span>
        <span class="offer-name">{esc(name)}<small>Efectul ține {effect}</small></span>
        <strong>{duration}</strong>
      </summary>
      <div class="offer-body">
        <p>{detail}</p>
        <div class="offer-links">
          <a class="btn btn-primary" data-request href="{esc(treatment_request(name))}" target="_blank" rel="noopener noreferrer">Cere tariful pe WhatsApp</a>
          <a class="section-side-link" href="{page}">Vezi rezultate →</a>
        </div>
      </div>
    </details>"""


def render_finder_widget():
    # Keep every question usable when JavaScript is unavailable.
    salon = [(t[5], t[1], t[6], treatment_request(t[1])) for t in TREATMENTS]
    salon.insert(1, ("Sprâncenele mele sunt prea dese", "Rarefiere mecanică",
                     "Verificăm unde se suprapun firele și dacă putem reduce densitatea păstrând forma sprâncenelor.",
                     treatment_request("Rarefiere mecanică")))
    academy = [(c["label"], c["name"], f"{c['duration']} • {course_price(c)}. {c['summary']}",
                whatsapp(course_message(c))) for c in COURSES]
    academy.append(("Vreau să aprofundez colorimetria, tonarea sau henna", "Masterclass individual",
                    "Alegem tema în funcție de experiența ta și de situațiile pe care le întâlnești în salon.",
                    whatsapp("Bună, Adela! Mă interesează masterclassul individual de colorimetrie, tonare și vopsire.")))

    def questions(items):
        return "".join(
            f'<details class="offer" name="alegere"><summary>{esc(goal)}</summary>'
            f'<div class="offer-body"><h3>{esc(title)}</h3><p>{esc(desc)}</p>'
            f'<a class="btn btn-primary" data-request href="{esc(url)}" target="_blank" rel="noopener noreferrer">Scrie pe WhatsApp</a></div></details>'
            for goal, title, desc, url in items
        )

    return f"""<section class="section" id="alegere">
      <div class="container faq-layout">
        <div class="section-header"><h2>Cu ce te pot ajuta?</h2>
          <p>Alege ce îți dorești. Poți modifica mesajul pe WhatsApp înainte să-l trimiți.</p>
        </div>
        <div class="advisor">
          <fieldset><legend class="visually-hidden">Ce te interesează?</legend>
            <input id="salon" type="radio" name="scop" checked><label for="salon">Programare</label>
            <input id="curs" type="radio" name="scop"><label for="curs">Curs individual</label>
            <div class="salon-options">{questions(salon)}</div>
            <div class="course-options">{questions(academy)}</div>
          </fieldset>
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
    return f"""<section class="section section-card-bg" id="recenzii">
  <div class="container">
    <div class="section-header section-header-split">
      <div>
        <div class="reviews-eyebrow">5.0 <span class="stars-gold" aria-label="5 din 5 stele">★★★★★</span> • {BRAND['rating_count']} RECENZII GOOGLE</div>
        <h2>Ce spun clientele</h2>
      </div>
      {f'<a class="section-side-link" href="{esc(BRAND["maps_url"])}" target="_blank" rel="noopener noreferrer">Vezi pe Google ↗</a>' if show_more_link else ''}
    </div>
    <div class="reviews-editorial-grid" id="opinii">{"".join(cards)}</div>
    <div class="review-controls" hidden>
      <button type="button" aria-label="Recenzia anterioară" aria-controls="opinii">←</button>
      <span aria-live="polite"></span>
      <button type="button" aria-label="Recenzia următoare" aria-controls="opinii">→</button>
    </div>
  </div>
</section>"""


# ==============================================================================
# 1. HOMEPAGE (/)
# ==============================================================================
# Hand-traced on the final 500 x 480 crop. Each stroke starts at the
# hair root, except the two continuous contours of the tinted brow.
SERVICE_LINES = {
    "laminare": [
        "M433 210 Q438 167 414 130", "M405 203 Q405 162 372 122",
        "M375 197 Q364 148 327 111", "M340 187 Q314 139 270 107",
        "M301 177 Q266 132 213 108", "M258 166 Q215 128 161 124",
        "M214 155 Q166 130 116 147", "M162 151 Q113 146 66 172",
    ],
    "vopsit": [
        "M42 178 Q106 91 182 96 C267 99 340 112 375 140",
        "M42 178 Q123 140 175 151 C258 164 331 198 387 200",
        "M387 200 Q391 166 375 140", "M367 193 Q366 154 346 131",
        "M346 185 Q337 146 312 123", "M323 178 Q307 144 281 122",
    ],
    "korean": [
        "M119 267 Q87 261 78 233", "M139 256 Q102 242 99 207",
        "M161 248 Q129 226 133 190", "M182 242 Q152 208 162 173",
        "M204 239 Q183 204 194 161", "M227 238 Q215 195 232 155",
        "M250 238 Q245 198 262 162", "M274 242 Q278 201 298 170",
        "M296 249 Q302 212 329 188", "M317 260 Q330 232 352 217",
    ],
}


def service_demo(key, alt):
    lines = "".join(
        f'<path pathLength="1" style="--step:{i}" d="{d}"/>'
        for i, d in enumerate(SERVICE_LINES[key])
    )
    return f"""<span class="service-demo" aria-hidden="true">
            <svg viewBox="0 0 500 480" preserveAspectRatio="none" fill="none">{lines}</svg>
            <img class="demo-before" src="assets/images/card-arch-{key}-inainte.webp" width="560" height="658" alt="{esc(alt)}" loading="eager" fetchpriority="low" decoding="async">
            <svg class="demo-blade" viewBox="0 0 500 480" preserveAspectRatio="none">
              <defs><linearGradient id="sweep-{key}">
                <stop stop-color="white" stop-opacity="0"/>
                <stop offset="1" stop-color="white" stop-opacity=".42"/>
              </linearGradient></defs>
              <rect x="454" width="46" height="480" fill="url(#sweep-{key})"/>
              <line x1="498" x2="498" y2="480" stroke="white" stroke-width="4"/>
            </svg>
            <span class="demo-label demo-start">Înainte · simulare</span>
            <span class="demo-label demo-finish">După</span>
          </span>"""


def render_instagram():
    profile = esc(BRAND["instagram_url"])
    icons = {
        "reel": '<path fill="currentColor" d="M7 4.7a1 1 0 0 1 1.5-.9l12 7.3a1 1 0 0 1 0 1.8l-12 7.3a1 1 0 0 1-1.5-.9Z"/>',
        "p": '<rect x="3" y="3" width="14" height="14" rx="3" fill="currentColor"/><path d="M8 21h9a4 4 0 0 0 4-4V8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    }
    tiles = []
    for index, (post, topic, title) in enumerate(INSTAGRAM_POSTS):
        kind, code = post.split("/")
        label = "Reel" if kind == "reel" else "Carusel"
        crop = f' style="object-position: center {COVER_FOCUS[code]}%"' if code in COVER_FOCUS else ""
        hidden = " hidden" if index >= 6 else ""
        tiles.append(f"""<a class="ig-post" data-topic="{topic}" href="{profile}{post}/" target="_blank" rel="noopener noreferrer" aria-label="{label} Instagram · {esc(title)}"{hidden}>
          <img src="assets/instagram/{code}.webp"{crop} width="460" height="{818 if kind == 'reel' else 575}" loading="lazy" decoding="async" alt="{esc(title)}">
          <svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true">{icons[kind]}</svg>
        </a>""")
    return f"""
<section id="instagram" aria-labelledby="ig-title">
  <div class="container">
    <div class="ig-heading">
      <a class="ig-profile" href="{profile}" target="_blank" rel="noopener noreferrer">
        <h2 id="ig-title"><svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="2.5" y="2.5" width="19" height="19" rx="5.6"/><circle cx="12" cy="12" r="4.6"/><circle cx="17.7" cy="6.4" r="1.25" fill="currentColor" stroke="none"/></svg>Instagram</h2>
        <span>{esc(BRAND['instagram_handle'])} ↗</span>
      </a>
      <button type="button" class="ig-toggle" aria-expanded="false" aria-controls="ig-grid ig-topics" hidden>
        <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M4 12h16M12 4v16"/></svg>
        <span>Toate <span class="ig-long">postările </span>({len(tiles)})</span><span>Restrânge</span>
      </button>
    </div>
    <div id="ig-topics" role="group" aria-label="Filtrează postările" hidden>
      <button type="button" data-topic="all" aria-pressed="true">Toate</button>
      <button type="button" data-topic="sprancene" aria-pressed="false">Sprâncene</button>
      <button type="button" data-topic="gene" aria-pressed="false">Gene</button>
      <button type="button" data-topic="cursuri" aria-pressed="false">Cursuri</button>
    </div>
    <div id="ig-grid">{"".join(tiles)}</div>
    <div class="ig-bottom" hidden>
      <a href="{profile}" target="_blank" rel="noopener noreferrer">Vezi profilul pe Instagram ↗</a>
      <button type="button">Restrânge ↑</button>
    </div>
  </div>
</section>"""


def hero_butterfly(mobile=False):
    # Match each photograph's original coordinates. The cutout follows the
    # hairline where the flight crosses behind the portrait.
    if mobile:
        key, size = "phone", "480 600"
        edge = "M148 207Q146 139 185 132L251 92Q283 101 311 189Q353 196 331 250L274 308L149 288Z"
        route = "M47 292C85 268 51 203 103 184S136 211 171 224S267 149 310 170S366 225 395 193S380 136 341 104"
    else:
        key, size = "wide", "1024 576"
        edge = "M644 195Q640 142 666 131L746 85Q792 107 811 183Q842 197 816 250L763 304L650 289Z"
        route = "M546 315C572 282 534 225 573 195S625 211 674 226S761 145 810 166S853 223 889 193S885 120 841 97"
    return f"""<svg class="hero-flight flight-{key}" viewBox="0 0 {size}" aria-hidden="true" focusable="false">
      <defs>
        <clipPath id="behind-{key}"><path clip-rule="evenodd" d="M0 0H1200V700H0Z{edge}"/></clipPath>
        <linearGradient id="silk-{key}" x1="0" y1="1" x2=".8" y2="0">
          <stop stop-color="#f2e3cd"/><stop offset=".54" stop-color="#fffdf8"/><stop offset="1" stop-color="white"/>
        </linearGradient>
        <g id="wing-{key}" fill="url(#silk-{key})" stroke="white" stroke-width=".55">
          <path d="M0 1C-5-7-15-6-14 3C-14 9-10 13-7 11Q-2 10 0 1Z"/>
          <path d="M0 2C-2-6-12-17-19-16C-22-15-18-5-15-2C-11 2-6 3 0 2Z"/>
          <path d="M-1 1Q-9-5-18-14M-2 2L-15-3M-1 2L-11 8" fill="none" stroke="#dac6af" stroke-width=".5" opacity=".66"/>
        </g>
      </defs>
      <g clip-path="url(#behind-{key})">
        <g class="flight-track" style="offset-path:path('{route}')">
          <g class="flight-bank">
            <use class="silk-wing" href="#wing-{key}"/>
            <g transform="scale(-1 1)"><use class="silk-wing" href="#wing-{key}"/></g>
            <path d="M0-4Q-1-8-4-10M0-4Q1-8 4-10" fill="none" stroke="white" stroke-width=".65"/>
            <path d="M0-5C2-5 1 5 0 8C-1 5-2-5 0-5Z" fill="#fffdf6"/>
          </g>
        </g>
      </g>
    </svg>"""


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

    course_rows = "".join(
        f'<a href="cursuri-academie/#{course["id"]}">'
        f'<span>{esc(course["name"])}<small>{esc(course["duration"])}</small></span>'
        f'<strong>{course_price(course)}</strong><span aria-hidden="true">→</span></a>'
        for course in COURSES
    )
    post_cards = []
    for post in BLOG_POSTS[:3]:
        p_slug = f"blog/{post['slug']}/"
        post_cards.append(
            f'<article class="post-card">'
            f'<a href="{esc(href_to(p_slug, slug))}" class="post-card-img">'
            f'{render_post_cover(post, slug)}'
            f"</a>"
            f'<div class="post-card-body">'
            f'<span class="post-tag">{esc(post["tag"])} • {esc(post["read_min"])}</span>'
            f'<h3><a href="{esc(href_to(p_slug, slug))}">{esc(post["title"])}</a></h3>'
            f"</div></article>"
        )

    body = f"""
<section class="hero">
  <picture>
    <source media="(max-width: 740px)" srcset="assets/images/blank.webp">
    <source media="(min-width: 741px)" srcset="assets/images/hero-plaster-desktop-1024w.webp 1024w, assets/images/hero-plaster-desktop-1600w.webp 1600w" sizes="100vw" type="image/webp">
    <img src="assets/images/hero-plaster-desktop-1600w.webp" width="1600" height="900" alt="Adela Czitron, Trainer Brow Artist și fondatoare Atelierul de Sprâncene Pitești, în nișa arhitecturală din travertin" class="hero-bg-img" fetchpriority="high" decoding="sync">
  </picture>
  <div class="hero-scrim" aria-hidden="true">{hero_butterfly()}</div>
  <div class="container hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">TRAINER SPRÂNCENE &amp; LAMINARE • PITEȘTI</p>
      <h1>
        <span class="hero-title-main">ADELA CZITRON</span>
        <span class="hero-title-sub">Atelierul de <span class="hero-signature">Sprâncene<svg viewBox="0 0 180 20" aria-hidden="true" focusable="false"><path d="M1 15Q2 10 7 9.5C38 7 78 1 108 1C133 1 157 8 179 19C152 10 132 5.5 109 5.5C80 5.5 36 15 5 16Q1 16 1 15Z"/></svg></span></span>
      </h1>
      <p class="hero-lead">Stilizare, tonare și laminare de sprâncene, Korean Lash Lift și cursuri individuale.</p>
      <div class="hero-ctas">
        <a class="btn btn-primary" href="servicii/">Vezi serviciile</a>
        <a class="btn btn-outline" href="cursuri-academie/">Cursuri și prețuri <span aria-hidden="true">→</span></a>
      </div>
    </div>
    <div class="hero-mobile-arch">
      <picture>
        <source media="(min-width: 741px)" srcset="assets/images/blank.webp">
        <source media="(max-width: 740px)" srcset="assets/images/hero-plaster-mobile-480w.webp 480w, assets/images/hero-plaster-mobile-760w.webp 760w" sizes="100vw" type="image/webp">
        <img src="assets/images/hero-plaster-mobile-760w.webp" width="760" height="950" alt="Adela Czitron în Atelierul de Sprâncene Pitești" fetchpriority="high" decoding="sync">
      </picture>
      {hero_butterfly(mobile=True)}
    </div>
  </div>
</section>

<div class="atelier-proof-bar" aria-label="Repere Atelierul de Sprâncene Adela Czitron">
  <div class="container atelier-proof-grid">
    <a class="atelier-proof-item" href="despre-adela/"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 21V10a8 8 0 0 1 16 0v11H4Z"/><circle cx="12" cy="10" r="3"/><path d="M6 21a6 6 0 0 1 12 0"/></svg><strong>10+ ani</strong><span>Despre Adela →</span></a>
    <a class="atelier-proof-item" href="#transformari"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="3"/><path d="M12 2v20M8 10l-2 2 2 2m8-4 2 2-2 2"/></svg><strong>Rezultate</strong><span>Înainte și după →</span></a>
    <a class="atelier-proof-item" href="recenzii/"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 2 3.1 6.4 7 1-5.1 5 1.2 7-6.2-3.3-6.2 3.3 1.2-7-5.1-5 7-1Z"/></svg><strong>5,0</strong><span>Recenzii Google →</span></a>
    <a class="atelier-proof-item" href="cum-ajung/"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 10c0 5-8 12-8 12S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg><strong>Pitești</strong><span>Str. Ana Ipătescu 2 →</span></a>
  </div>
</div>

<section class="section section-servicii" id="servicii">
  <div class="container">
    <div class="section-header section-header-split">
      <h2>În atelier</h2>
      <a class="section-side-link" href="servicii/">Toate serviciile →</a>
    </div>
    <div class="arch-cards-grid">
      <a class="arch-card arch-card-unified arch-card-before" href="laminare-sprancene-pitesti/">
        <div class="arch-card-photo">
          {render_img("card-arch-laminare-sprancene", "Laminare și arhitectură sprâncene naturale în Pitești", slug, sizes="(max-width: 760px) 46vw, 265px")}
          {service_demo("laminare", "Simulare, sprâncene înainte de laminare")}
        </div>
        <div class="arch-card-body">
          <h3 class="arch-card-title">Laminare sprâncene</h3>
          <span class="arch-card-link" aria-hidden="true">↗</span>
        </div>
      </a>

      <a class="arch-card arch-card-unified arch-card-before" href="laminare-sprancene-pitesti/#tonare-vopsit">
        <div class="arch-card-photo">
          {render_img("card-arch-stilizare-tonare-vopsit", "Stilizare, tonare chimică și vopsire sprâncene în armonie cu părul", slug, sizes="(max-width: 760px) 46vw, 265px")}
          {service_demo("vopsit", "Simulare, sprâncene înainte de stilizare și vopsit")}
        </div>
        <div class="arch-card-body">
          <h3 class="arch-card-title">Stilizare și vopsit</h3>
          <span class="arch-card-link" aria-hidden="true">↗</span>
        </div>
      </a>

      <a class="arch-card arch-card-unified arch-card-before" href="laminare-gene-korean-pitesti/">
        <div class="arch-card-photo">
          {render_img("card-arch-korean-lash-lift", "Laminare gene tehnica coreeană Korean Lash Lift în Pitești, detaliu macro", slug, sizes="(max-width: 760px) 46vw, 265px")}
          {service_demo("korean", "Simulare, gene înainte de Korean Lash Lift")}
        </div>
        <div class="arch-card-body">
          <h3 class="arch-card-title">Korean Lash Lift</h3>
          <span class="arch-card-link" aria-hidden="true">↗</span>
        </div>
      </a>

      <a class="arch-card arch-card-unified arch-card-video" href="cursuri-academie/" data-hover-video-card>
        <div class="arch-card-photo">
          {render_img("card-arch-cursuri-1-on-1", "Cursuri fizice individuale 1-la-1 stilizare și laminare sprâncene cu Adela Czitron în Pitești", slug, sizes="(max-width: 760px) 46vw, 265px")}
          <video class="arch-hover-video" data-src="assets/video/cursuri-1-la-1-hover.mp4?v=2" muted loop playsinline preload="none" aria-hidden="true"></video>
          <span class="arch-hover-pill" aria-hidden="true">ÎN ATELIER 1-LA-1</span>
        </div>
        <div class="arch-card-body">
          <h3 class="arch-card-title">Cursuri 1&#8209;la&#8209;1</h3>
          <span class="arch-card-link" aria-hidden="true">↗</span>
        </div>
      </a>
    </div>
  </div>
</section>

<section class="section section-alt" id="transformari">
  <div class="container">
    <div class="section-header section-header-split">
      <div>
        <h2>Înainte și după</h2>
        <p>Glisează linia de pe fotografie ca să compari rezultatul.</p>
      </div>
      <a class="section-side-link" href="galerie/">Toată galeria →</a>
    </div>
    <div class="result-picker" role="group" aria-label="Alege procedura" hidden>
      <button type="button" aria-pressed="true">{treatment_icon("Laminare")}Laminare</button>
      <button type="button" aria-pressed="false">{treatment_icon("Tonare")}Tonare</button>
      <button type="button" aria-pressed="false">{treatment_icon("Gene")}Gene</button>
    </div>
    <div class="ba-sliders-grid">
      {render_ba_slider("laminare-sprancene-inainte-blonda", "laminare-sprancene-dupa-blonda", "Laminare și nuanțare", "Așezarea ordonată a firelor și definirea caldă a formei pe păr blond.", slug, "Laminare")}
      {render_ba_slider("tonare-vopsire-sprancene-inainte", "tonare-vopsire-sprancene-dupa", "Tonare și vopsire", "Corectarea asimetriei și aducerea sprâncenelor în ton cu șuvițele părului.", slug, "Tonare")}
      {render_ba_slider("korean-lash-lift-inainte-profil", "korean-lash-lift-dupa-profil", "Korean Lash Lift", "Ridicare vizibilă direct de la baza genelor drepte, fără extensii.", slug, "Gene")}
    </div>
  </div>
</section>

<section class="section section-espresso" id="academie">
  <div class="container">
    <div class="training-feature">
      <div class="training-film">
        <video id="training-video" width="720" height="900" src="assets/video/curs-individual.mp4?v=1" poster="{MANIFEST['curs-individual-demonstratie-adela']['760w']['file']}?v=6" muted playsinline loop controls preload="none" aria-label="Adela demonstrează tehnica pe model la cursul individual"></video>
        <button type="button" aria-controls="training-video" aria-label="Redă demonstrația" hidden>
          <svg width="20" height="20" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
            <path class="play-icon" d="M7 4v16l13-8Z"/>
          </svg>
        </button>
      </div>
      <div>
        <span class="eyebrow">Academie • Pitești</span>
        <h2>Cursuri individuale</h2>
        <p>Lucrăm 1-la-1, pe modele reale. Alegem împreună data cursului.</p>
        <div class="training-list">{course_rows}</div>
        <a class="section-side-link section-side-link-light" href="cursuri-academie/">Programă și înscrieri →</a>
      </div>
    </div>
    <div class="academy-espresso-foot">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" width="15" height="15" aria-hidden="true"><circle cx="12" cy="8" r="5"/><path d="M8.5 13.5 7 22l5-2.5L17 22l-1.5-8.5"/></svg>
      <span>Ambasador Oficial <strong>@beautyandart.ro</strong> • Cod 10% reducere: <strong>ADELA10</strong></span>
    </div>
  </div>
</section>

{render_reviews_block(slug, show_more_link=True)}

<section class="section">
  <div class="container">
    <div class="section-header section-header-split">
      <div>
        <h2>Sfaturi de la Adela</h2>
      </div>
      <a class="section-side-link" href="blog/">Toate articolele →</a>
    </div>
    <div class="cards-3-grid journal-preview">
      {"".join(post_cards)}
    </div>
  </div>
</section>

{render_faqs_html(faqs, "Întrebări frecvente")}
{render_instagram()}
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
<section class="page-hero catalogue">
  <div class="container catalogue-grid">
    <div class="catalogue-photo">
      {render_img("adela-czitron-penseta-brow-artist", "Adela Czitron în atelierul din Pitești", slug, sizes="420px")}
    </div>
    <div>
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> Servicii</nav>
      <h1>Sprâncene și gene în Pitești</h1>
      <p>Alege o procedură pentru detalii și programări. Îți confirm tariful pe WhatsApp.</p>
      <div class="offer-list" id="lista-servicii">{"".join(render_treatment(t) for t in TREATMENTS)}</div>
      <a class="section-side-link" href="../contact/#alegere">Nu știi ce să alegi? →</a>
    </div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="cards-2-grid">
      <article class="post-card">
        <a class="post-card-img" href="../laminare-sprancene-pitesti/">
          {render_img("tonare-asimetrie-sprancene-before-after", "Stilizare, laminare și tonare sprâncene în Pitești", slug, sizes="(max-width: 760px) 92vw, 520px")}
        </a>
        <div class="post-card-body">
          <span class="post-tag">SPRÂNCENE • PITEȘTI</span>
          <h3><a href="../laminare-sprancene-pitesti/">Stilizare, rarefiere, tonare și laminare sprâncene</a></h3>
          <p>Vezi cum aleg între henna și vopsea chimică și cum obțin un efect natural sau grafic prin tehnica de aplicare.</p>
          <a class="post-link" href="../laminare-sprancene-pitesti/">Vezi lucrările pe sprâncene →</a>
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
          <a class="post-link" href="../laminare-gene-korean-pitesti/">Vezi rezultatele pe gene →</a>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section section-card-bg">
  <div class="container">
    <div class="section-header">
      <span class="eyebrow">DETALII PRACTICE</span>
      <h2>Vizita în atelier și îngrijirea de acasă</h2>
      <p><a class="section-side-link" href="../blog/{CHOICE_SLUG}/">Laminare sau stilizare? →</a></p>
      <p>Ai o poză salvată? Vezi <a href="../blog/fotografia-de-inspiratie-forma-sprancenelor/">ce putem adapta la forma ta</a>. Dacă îți completezi coada acasă, vezi <a href="../blog/cum-alegi-creionul-pentru-sprancene/">cum alegi nuanța creionului</a> sau <a href="../blog/{MARKER_SLUG}/#fisa">cum trasezi fire fine cu markerul</a>.</p>
    </div>
    <div class="details-stack">
      <details class="clean-acc" open>
        <summary>1. Analiza fizionomiei cu ochii deschiși înainte de orice pensat</summary>
        <div class="acc-body">
          <p>Nu începem niciodată direct pe patul cosmetic fără să vedem cum se mișcă sprâncenele tale când vorbești și privești înainte. Așa identificăm asimetriile de mimică. Dacă îți dorești un aspect natural, <a href="../blog/{NATURAL_SLUG}/">uite ce mă ajută să știu înainte de pensat</a>.</p>
          <p><a class="section-side-link" href="../blog/{WAX_SLUG}/">Pensat cu ceară sau cu ață? →</a></p>
          <p><a class="section-side-link" href="../blog/{HOME_CARE_SLUG}/">Ce fire pot lua acasă între programări? →</a></p>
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
          <p>După laminare, evită în prima zi apa fierbinte, aburul, solarul, sauna și demachiantele pe bază de ulei, urmând indicațiile primite la ședință. Pentru Korean Lash Lift, așteaptă 24 de ore înainte de rimel. După prima zi, pieptănarea ușoară dimineața și un ser hidratant ajută firele să își păstreze forma.</p>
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
            "Când îmi ajunge o stilizare simplă?",
            "Dacă îți place cum stau firele după ce le piepteni și vrei doar un contur curat, putem începe cu stilizarea. Discutăm despre laminare dacă firele își schimbă direcția imediat și îți este greu să le așezi.",
        ),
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
            f'<div class="gallery-meta"><strong>{esc(cap)}</strong></div>'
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
        <a class="btn btn-primary" href="{BRAND['whatsapp_url']}?text=Bun%C4%83%2C%20Adela!%20Vreau%20o%20programare%20pentru%20stilizare%20%2F%20laminare%20spr%C3%A2ncene%20%C3%AEn%20Pite%C8%99ti." target="_blank" rel="noopener noreferrer">Programare pe WhatsApp</a>
        <a class="btn btn-outline" href="../cursuri-academie/">Cursuri 1-la-1 →</a>
      </div>
    </div>
    <div class="hero-arch-wrap">
      <div class="hero-arch-frame" style="max-width:330px">
        <div class="hero-arch-inner">
          {render_img("card-arch-laminare-sprancene", "Rezultat real laminare și stilizare sprâncene Pitești", slug, sizes="(max-width: 760px) 80vw, 330px")}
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
      <h2>Stilizare, tonare și vopsire</h2>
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
      <h2>Cum alegem tehnica pentru sprâncenele tale</h2>
    </div>
    <div class="details-stack">
      <details class="clean-acc">
        <summary>Stilizare fără să subțiem sprâncenele</summary>
        <div class="acc-body">
          <p>Înainte să iau penseta, îți arăt ce fire susțin linia de jos și coada. Stabilim împreună cât păstrăm din grosime.</p>
          <p><a class="section-side-link" href="../blog/{PENSAT_SLUG}/">Ce facem dacă ultima dată au rămas prea subțiri? →</a></p>
          <p><a class="section-side-link" href="../blog/{WAX_SLUG}/">Cum curăț puful cu ceară sau cu ață →</a></p>
        </div>
      </details>
      <details class="clean-acc" open>
        <summary>Laminarea sprâncenelor: ordine și volum fără aspect rigid</summary>
        <div class="acc-body">
          <p>La început pieptăn sprâncenele și mă uit la direcția firelor. Dacă sunt rebele sau ondulate, verific dacă le putem așeza prin laminare. Pentru această programare rezervă între 75 și 90 de minute.</p>
          <p><a class="section-side-link" href="../blog/{CHOICE_SLUG}/">Laminare sau stilizare? Vezi cum am ales pentru o clientă →</a></p>
        </div>
      </details>
      <details class="clean-acc">
        <summary>Decolorare mecanică (rarefiere) pentru sprâncene dese</summary>
        <div class="acc-body">
          <p>Uneori, sprânceana pare mai închisă doar în locurile în care se suprapun multe fire. Prin rarefiere mecanică reduc densitatea exact acolo și păstrez conturul sprâncenei. Predau această tehnică și la <a href="../cursuri-academie/#curs-baza">cursul individual de bază</a>.</p>
          <p><a class="section-side-link" href="../blog/{BROW_SLUG}/">Se tund sprâncenele dese? Vezi două cazuri din atelier →</a></p>
        </div>
      </details>
      <details class="clean-acc">
        <summary>Decolorare chimică (tonare) pentru sprâncene prea închise</summary>
        <div class="acc-body">
          <p>Atunci când îți deschizi părul la coafor dar sprâncenele rămân negre sau cenușiu închis, simpla aplicare a unei vopsele maro nu poate deschide un fir deja întunecat. Prin tonare coborâm blând treapta de culoare cu 1 sau 2 tonuri, fără decolorare agresivă, apoi nuanțăm exact pe subtonul părului tău.</p>
          <p>Am explicat această procedură și în <a href="../blog/deschidere-chimica-tonare-sprancene-vs-decolorare/" style="color:var(--terracotta);font-weight:600">articolul dedicat tonării sprâncenelor de pe blog</a>.</p>
        </div>
      </details>
      <details class="clean-acc">
        <summary>Vopsire cu henna sau vopsea chimică</summary>
        <div class="acc-body">
          <p>Aleg produsul după nevoile firului și ale pielii tale. Și cu henna pot obține un rezultat foarte natural. În ambele cazuri, efectul natural sau grafic ține de felul în care aplic culoarea. Unde sunt goluri, folosesc tehnica de vopsire fir cu fir.</p>
          <p><a class="section-side-link" href="../blog/{TINT_SLUG}/">Cât ține culoarea pe piele și pe fir? →</a></p>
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
            "Când pot aplica rimel după Korean Lash Lift?",
            "Lasă să treacă 24 de ore și ține cont de recomandările primite la programare. Dacă ai un eveniment, spune-mi înainte de ședință când vrei să te machiezi.",
        ),
        (
            "Cum alegi curbura pentru genele mele?",
            "Mă uit la lungimea și direcția firelor. Dacă genele sunt scurte, îți explic unde poate începe curbura și cât din lungimea naturală se va vedea.",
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
            f'<div class="gallery-meta"><strong>{esc(cap)}</strong></div>'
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
      <h1>Laminare de gene în Pitești</h1>
      <div class="quick-answer-box">
        <strong>Korean Lash Lift</strong> ridică genele de la rădăcină, inclusiv pe cele scurte sau drepte. Efectul poate dura până la 7 săptămâni.
      </div>
      <div class="hero-ctas">
        <a class="btn btn-primary" href="{BRAND['whatsapp_url']}?text=Bun%C4%83%2C%20Adela!%20A%C8%99%20dori%20o%20programare%20pentru%20Laminare%20Gene%20Korean%20Lash%20Lift%20%C3%AEn%20Pite%C8%99ti." target="_blank" rel="noopener noreferrer">Programare pe WhatsApp</a>
        <a class="btn btn-outline" href="../cursuri-academie/">Cursuri 1-la-1 →</a>
      </div>
    </div>
    <div class="hero-arch-wrap">
      <div class="hero-arch-frame" style="max-width:330px">
        <div class="hero-arch-inner">
          {render_img("korean-lash-lift-macro-curbura-radacina", "Gene ridicate de la rădăcină după Korean Lash Lift în atelierul din Pitești", slug, sizes="(max-width: 760px) 80vw, 330px")}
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
      <h2>Laminare coreeană, clasică sau extensii?</h2>
      <p>La laminare lucrăm cu genele pe care le ai. Dacă vrei să se vadă mai bine când privești drept înainte, contează de unde începe curbura. Pentru lungime adăugată vorbim despre extensii.</p>
    </div>
    <div class="table-wrap">
      <table class="clean-table lash-table">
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
            <td>Depinde de lungimea și direcția firelor</td>
            <td>Adesea moderat pe fir rigid</td>
            <td>Se adaugă lungime prin extensii</td>
          </tr>
          <tr>
            <td><strong>Durată de menținere</strong></td>
            <td>Până la 7 săptămâni</td>
            <td>4 la 5 săptămâni</td>
            <td>Întreținere în funcție de ritmul de creștere</td>
          </tr>
          <tr>
            <td><strong>Confort zilnic</strong></td>
            <td>În prima zi evită rimelul și frecarea ochilor</td>
            <td>Urmează indicațiile primite la ședință</td>
            <td>Atenție permanentă la frecare, uleiuri și căderea firelor</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="article-shell article-prose" id="rimel-dupa-laminare">
      <h2>Pot folosi rimel după laminarea genelor?</h2>
      <p>În primele 24 de ore după ședință îți recomand să lași genele fără rimel. Ai deja o programare la machiaj? <a href="../blog/{MASCARA_SLUG}/#ora-machiajului">Calculează când ar trebui să terminăm laminarea</a>.</p>
      <p>După prima zi, urmează indicațiile primite la ședință. Dacă folosești un rimel rezistent la apă care se demachiază greu, întreabă-mă cum îl poți îndepărta fără să tragi de fire.</p>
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
    if course["id"] == POST_BY_SLUG[DIRECTION_SLUG]["course_id"]:
        topics += f'<p><a href="../blog/{DIRECTION_SLUG}/#directii"><u>Exercițiu pe fotografie · Cum așezi firele la laminare?</u></a></p>'
    if course["id"] == "curs-baza":
        topics += f'<p><a href="../blog/{KIT_SLUG}/#fisa"><u>Ce pun în prima trusă de Brow Artist?</u></a></p>'
    wa = f"{BRAND['whatsapp_url']}?text={quote(course_message(course))}"
    return f"""
      <details class="offer course" id="{course['id']}" name="cursuri">
        <summary>
          <span class="offer-name">{esc(course['name'])}
            <small>{course['duration']} · {course['hours']}</small>
          </span>
          <strong>{course_price(course)}</strong>
        </summary>
        <div class="offer-body">
          <span class="post-tag">{esc(course['type'])}</span>
          <p>{esc(course['summary'])}</p>
          <a class="btn btn-primary" data-request href="{esc(wa)}" target="_blank" rel="noopener noreferrer"
             aria-label="Întreabă pe WhatsApp despre datele pentru {esc(course['name'])}">Verifică datele pe WhatsApp</a>
          <h3>Programa cursului</h3>
          {topics}
        </div>
      </details>"""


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
<section class="page-hero catalogue">
  <div class="container catalogue-grid">
    <div class="catalogue-photo">
      {render_img("adela-czitron-trainer-costum-alb", "Adela Czitron, trainer pentru cursurile individuale din Pitești", slug, sizes="420px")}
    </div>
    <div>
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> Cursuri</nav>
      <h1>Cursuri de stilizare și laminare în Pitești</h1>
      <p>Lucrăm 1-la-1, pe modele reale. Alege cursul ca să vezi programa și să întrebi de datele disponibile.</p>
      <div class="offer-list" id="programa">
{"".join(render_course(course) for course in COURSES)}
      </div>
      <p class="course-includes">Stabilim împreună data. Primești suport tipărit și îmi poți scrie pe WhatsApp și după curs. Avem zilnic o pauză de masă de 30 de minute.</p>
    </div>
  </div>
</section>

<section class="section masterclass" id="masterclass-perfectionare">
  <div class="container">
    <div><h2>Masterclass de perfecționare</h2>
      <p>Dacă lucrezi deja în salon, putem aprofunda corectarea asimetriilor, colorimetria, tonarea chimică sau vopsirea cu henna. Alegem tema împreună.</p>
      <p><a class="section-side-link" href="../blog/{TECHNIQUE_SLUG}/#exercitiu">Încearcă exercițiul de vopsire a cozii sprâncenei →</a></p>
      <p><a class="section-side-link" href="../blog/{OXIDANT_SLUG}/">Cum aleg oxidantul pentru sprâncene →</a></p>
    </div>
    <a class="btn btn-primary" href="{whatsapp('Bună, Adela! Vreau detalii despre masterclassul de perfecționare.')}" target="_blank" rel="noopener noreferrer">Discută tema pe WhatsApp</a>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-header">
      <h2>Cum lucrăm la curs</h2>
      <p>La cursul de bază ai două zile de practică. Dacă ai emoții la desen, <a href="../blog/{DRAWING_SLUG}/#repere"><u>încearcă exercițiul cu două sprâncene</u></a>. În prima zi <a href="../blog/{MAPPING_SLUG}/#exercitiu"><u>exersăm măsurătorile pe desen</u></a>, apoi lucrezi pe două modele. A doua zi alegi culoarea și exersezi aplicarea pe alte două modele.</p>
      <p><a class="section-side-link" href="../blog/prima-zi-curs-sprancene/">Ziua 1 · Ce fire păstrăm →</a></p>
      <p><a class="section-side-link" href="../blog/{TWEEZERS_SLUG}/">Practică · Cum ții penseta →</a></p>
      <p><a class="section-side-link" href="../blog/ziua-a-doua-curs-vopsire-sprancene/">Ziua 2 · Cum alegem vopseaua →</a></p>
      <p><a class="section-side-link" href="../blog/{TEXTURE_SLUG}/#exercitiu">Exercițiu · Ce alegi pentru ten mixt? →</a></p>
      <details class="offer">
        <summary>Ce exersezi înainte să vină prima ta clientă</summary>
        <p>Încearcă să explici de ce ai păstrat un anumit fir. Dacă răspunsul e doar „așa era pe fișă”, întoarce-te la fotografia de la început și verifică ce se întâmplă cu linia de jos când îl acoperi cu creionul.</p>
        <p>Înainte să alegi culoarea, întreabă clienta cum își poartă sprâncenele într-o zi obișnuită. Una e să completeze puțin coada cu un creion și alta e să traseze tot conturul. La final, arată-i în oglindă ce ai schimbat și ce ai lăsat să crească.</p>
        <p><a class="section-side-link" href="../blog/{CLIENT_SLUG}/#fisa">Fișa pentru prima clientă →</a></p>
        <p><a href="#curs-baza">Vezi prețul și programa cursului de bază</a></p>
      </details>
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
      <a class="gallery-item" aria-haspopup="dialog" href="../{MANIFEST['curs-individual-demonstratie-adela']['1200w']['file']}" data-caption="Demonstrație realizată de Adela Czitron">
        <div class="gallery-thumb">{render_img("curs-individual-demonstratie-adela", "Demonstrație live realizată de trainer Adela Czitron la curs 1-la-1", slug, sizes="(max-width: 760px) 46vw, 265px")}</div>
        <div class="gallery-meta"><strong>3. Demonstrație aproape de tine</strong><span>Vezi clar poziția mâinii și presiunea corectă</span></div>
      </a>
      <a class="gallery-item" aria-haspopup="dialog" href="../{MANIFEST['curs-individual-practica-cursanta-model']['1200w']['file']}" data-caption="Practică reală pe model, asistată îndeaproape">
        <div class="gallery-thumb">{render_img("curs-individual-practica-cursanta-model", "Cursantă lucrând practic pe model real în timpul cursului individual", slug, sizes="(max-width: 760px) 46vw, 265px")}</div>
        <div class="gallery-meta"><strong>4. Lucrezi tu pe model real</strong><span>Corectăm împreună pe loc fiecare detaliu</span></div>
      </a>
    </div>
  </div>
</section>

{render_faqs_html(faqs, "Întrebări despre cursuri")}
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
            f'<div class="gallery-thumb" aria-hidden="true">{render_img(m_slug, item["title"], slug, priority=(idx == 0), sizes="(max-width: 760px) 46vw, 265px")}</div>'
            f'<div class="gallery-meta"><strong>{esc(item["title"])}</strong><span>{esc(item["sub"])}</span></div>'
            f"</a>"
        )

    body = f"""
<section class="page-hero gallery-intro">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Galerie</span></nav>
    <h1>Lucrări din atelier</h1>
    <p>Fotografii înainte și după, fără filtre de înfrumusețare.</p>
    <div class="hero-ctas">
      <a class="btn btn-primary" href="../servicii/">Alege o programare</a>
      <a class="btn btn-outline" href="../cursuri-academie/#programa">Cursuri și prețuri</a>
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
    <span class="visually-hidden" data-gallery-count role="status"></span>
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
<section class="page-hero profile-intro">
  <div class="container page-hero-split">
    <div>
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Despre Adela Czitron</span></nav>
      <h1>Adela Czitron, trainer în Pitești</h1>
      <div class="quick-answer-box">
        Aleg forma și nuanța sprâncenelor în funcție de firul de păr, de subtonul pielii și de mimica feței. La cursurile individuale îți arăt cum fac aceste alegeri pe un model real.
      </div>
      <div class="hero-ctas">
        <a class="btn btn-primary" href="../cursuri-academie/">Cursuri 1-la-1</a>
        <a class="btn btn-outline" href="{BRAND['instagram_url']}" target="_blank" rel="noopener noreferrer">Instagram ↗</a>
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
    <p>De aceea toate cursurile mele fizice din Pitești sunt individuale. Stăm împreună lângă model, analizăm direcția firelor, calculăm timpii de acțiune la laminare sau la Korean Lash Lift, testăm formulele de colorimetrie și tonare, iar la final ai lucrat efectiv pe model și știi de ce ai ales fiecare etapă.</p>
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
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Recenzii</span></nav>
    <h1>Recenziile atelierului din Pitești</h1>
    <div class="quick-answer-box" style="max-width:780px">
      <strong>{BRAND['rating_value']} din 5</strong> pe Google Maps, din {BRAND['rating_count']} evaluări. Atelierul este laureat <strong>Firma de Aur</strong> în Pitești.
    </div>
  </div>
</section>

{render_reviews_block(slug, show_more_link=False)}

<section class="section">
  <div class="container article-shell">
    <div class="academy-card">
      <div>
        <h3>Ai fost la atelier?</h3>
        <p style="margin-top:8px">Poți lăsa o recenzie pe profilul atelierului din Google Maps.</p>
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
# 9. BLOG HUB (/blog/) & BLOG ARTICLES (/blog/<slug>/)
# ==============================================================================
CHOICE_FILM = "assets/video/laminare-sau-stilizare"
TINT_FILM = "assets/video/cat-tine-vopseaua"


def render_zone_controls(markers):
    paths, controls, captions = [], [], []
    for idx, (name, note, path) in enumerate(markers):
        paths.append(f'<path class="mark-{idx}" pathLength="1" d="{path}"/>')
        controls.append(f'<label><input type="radio" name="zona" value="{idx}" aria-describedby="hint-{idx}"{" checked" if not idx else ""}><span>{name}</span></label>')
        captions.append(f'<p id="hint-{idx}">{esc(note)}</p>')
    return paths, controls, captions


def render_pensat_map(post, slug):
    # Left to right, following the photograph rather than the order of the procedure.
    paths, controls, captions = render_zone_controls([
        ("Coada", "Vezi cum se subțiază spre tâmplă? Aici las firele care duc linia până la capăt, chiar dacă par răzlețe.",
         "M49 361 Q94 281 194 277"),
        ("Arcul", "Urmărește linia albă de sub arc. Dacă mai iau un rând de aici, pierdem din grosime chiar la mijloc.",
         "M193 331 C270 326 371 358 453 373"),
        ("Începutul", "Firele de lângă nas cresc în sus. Le pieptăn înainte să decid unde începe sprânceana.",
         "M508 394 Q596 418 680 422"),
    ])
    return f"""<figure class="study-compare pensat-map">
          <div class="study-photo">
            {render_img(post['hero_img'], 'Detaliu de sprânceană, cu coada spre stânga și începutul spre dreapta', slug, priority=True, sizes='(max-width: 860px) 94vw, 540px')}
            <svg viewBox="0 84 760 590" fill="none" stroke="white" stroke-width="4" stroke-linecap="round" aria-hidden="true">{"".join(paths)}</svg>
          </div>
          <figcaption>
            <fieldset aria-label="Alege zona pe care vrei să o păstrezi">{"".join(controls)}</fieldset>
            <div class="study-notes" aria-live="polite">{"".join(captions)}</div>
          </figcaption>
        </figure>"""


def render_lash_clock():
    return """<div class="lash-clock" id="ora-machiajului" hidden>
      <fieldset>
        <legend>Calculează cele 24 de ore</legend>
        <div class="lash-modes">
          <label><input type="radio" name="reper" value="makeup" checked><span>Am un eveniment</span></label>
          <label><input type="radio" name="reper" value="done"><span>Am făcut laminarea</span></label>
        </div>
        <div class="lash-fields">
          <label>Data <input type="date" id="lash-day" required></label>
          <label><span id="lash-label">Ora machiajului</span><input type="time" id="lash-time" required></label>
        </div>
        <output for="lash-day lash-time" aria-live="polite"></output>
        <small>Ora României · Calcul orientativ, fără rezervare.</small>
      </fieldset>
    </div><script src="../../assets/rimel.js?v=1" defer></script>"""


def render_arc_pair(post, slug):
    return f"""<figure class="arc-pair" id="comparatie">
      <fieldset>
        <legend>Compară forma sprâncenelor înainte și după stilizare</legend>
        <input type="radio" name="cadru" id="arc-portret" checked><label for="arc-portret">Chipul întreg</label><input type="radio" name="cadru" id="arc-zoom"><label for="arc-zoom">Sprâncenele</label>
        <div class="arc-stills">
          <figure>
            <div>{render_img(post['hero_img'], post['hero_alt'], slug, priority=True)}</div>
            <figcaption>Înainte</figcaption>
          </figure>
          <figure>
            <div><img src="../../assets/video/arc-sprancene-dupa.jpg" width="360" height="640" alt="Aceeași clientă după stilizare, cu trecerea de la arc spre coadă mai lină" decoding="async"></div>
            <figcaption>După</figcaption>
          </figure>
        </div>
      </fieldset>
      <figcaption>Lumina diferă între cele două cadre. Urmărește linia de sus, din mijlocul sprâncenei până la coadă.</figcaption>
    </figure>"""


def render_direction_exercise(post, slug):
    detail = render_img(post["hero_img"], "Detaliu al sprâncenei, cu începutul în dreapta și coada în stânga", slug, sizes="1200px")
    return f"""
    <section class="direction-exercise" id="directii" aria-labelledby="zone-title">
      <div>
        <span class="eyebrow">Exercițiu pe fotografie</span>
        <h2 id="zone-title">În ce direcție merg firele?</h2>
        <p>În fotografia asta, nasul e în dreapta ta. Pornește de acolo și urmărește vârfurile până în stânga, spre tâmplă.</p>
      </div>
      <fieldset>
        <legend>Alege zona pe care vrei să o vezi</legend>
        <input type="radio" name="zona" id="zona-inceput" checked><label for="zona-inceput">Început</label>
        <input type="radio" name="zona" id="zona-arc"><label for="zona-arc">Arc</label>
        <input type="radio" name="zona" id="zona-coada"><label for="zona-coada">Coadă</label>
        <div class="direction-detail">
          {detail}
          <svg viewBox="320 376 212 117" fill="none" stroke="white" stroke-width="1.45" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <g class="dir-front"><path d="M500 440Q498 429 491 422 M491 428V422L497 423"/><path d="M491 436Q488 427 481 420 M481 426V420L487 421"/></g>
            <g class="dir-arch"><path d="M464 424Q452 417 438 415 M442 420L438 415L443 411"/><path d="M461 413Q448 406 434 405 M438 410L434 405L439 401"/></g>
            <g class="dir-tail"><path d="M407 428Q391 429 377 436 M383 438L377 436L380 430"/><path d="M394 439Q379 441 365 449 M371 451L365 449L368 443"/></g>
          </svg>
        </div>
        <div class="direction-note" aria-live="polite">
          <span class="dir-front">Lângă nas ridic ușor primele fire. Vezi cum vârfurile se înclină deja spre stânga?</span>
          <span class="dir-arch">Chiar în dreapta periuței, firele stau mai culcate. Aici întorc mâna ca să urmez linia de sus.</span>
          <span class="dir-tail">În stânga periuței, vârfurile coboară ușor spre tâmplă. Urmărește cum se îngustează coada.</span>
        </div>
      </fieldset>
    </section>"""


def render_choice_study(post, slug, film):
    booking = ""
    if post["slug"] == GEL_SLUG:
        booking = '<span class="eyebrow">Aplicarea gelului · 20 sec · Fără sunet</span>'
    elif post["slug"] == GAP_SLUG:
        booking = '<span class="eyebrow">Rarefiere · 17 sec · Fără sunet</span>'
    elif post["slug"] == GRADIENT_SLUG:
        booking = '<span class="eyebrow">Demonstrație · 14 sec · Fără sunet</span>'
    elif post["slug"] == KIT_SLUG:
        booking = '<span class="eyebrow">Turul trusei · 25 sec · Fără sunet</span>'
    if post["slug"] == CHOICE_SLUG:
        booking = '<p class="study-booking"><a href="../../servicii/#stilizare">Vezi programarea pentru stilizare</a> · <a href="../../servicii/#laminare">Vezi programarea pentru laminare</a></p>\n        '
    case, signs, message = post["sections"]
    def paragraphs(section):
        return "".join(f"<p>{esc(text)}</p>" for text in section[1])

    treatments = {key: (name, duration, f"../../servicii/#{key}") for key, name, duration, *_ in TREATMENTS}
    lesson = post["slug"] in LESSON_SLUGS
    video_width, video_height = post.get("video_size", (720, 1280))
    chapters = price_link = exercise = jump = preferences = draft = ""
    if post.get("preferences"):
        jump = '<a class="preference-jump" href="#mesaj-programare" hidden>Pregătește mesajul pentru programare ↓</a>'
        fields = []
        for label, answers in post["preferences"]:
            options = "".join(f'<option value="{esc(value)}">{esc(text)}</option>' for text, value in answers)
            fields.append(f'<label>{esc(label)}<select><option value="">Discutăm la atelier</option>{options}</select></label>')
        preferences = f"""<fieldset id="mesaj-programare" hidden>
          <legend>Alege ce ți se potrivește</legend>
          {"".join(fields)}
          <button type="button">Șterge alegerile</button>
        </fieldset>"""
        opening, question = post["request"].rsplit(". ", 1)
        draft = f"""<div class="preference-preview" hidden>
          <output aria-live="polite" data-intro="{esc(opening)}." data-question="{esc(question)}">{esc(post['request'])}</output>
          <small>Poți modifica mesajul în WhatsApp înainte să îl trimiți.</small>
        </div><script src="../../assets/natural.js?v=1" defer></script>"""
    zone_demo = ""
    if post["slug"] == MARKER_SLUG:
        jump = '<a class="marker-jump" href="#fisa">Exersează pe fișa de desen ↓</a>'
        zone_demo = Path(__file__).with_name("marker.html.inc").read_text(encoding="utf-8")
    elif post["slug"] == DIRECTION_SLUG:
        jump = '<a class="direction-jump" href="#directii">Vezi direcția firelor pe fotografie ↓</a>'
        zone_demo = render_direction_exercise(post, slug)
    elif post["slug"] == GEL_SLUG:
        jump = '<a class="gel-jump" href="#in-atelier">Vezi cum aplic gelul ↓</a>'
    elif post["slug"] == GAP_SLUG:
        jump = '<a class="gap-jump" href="#contrast">Încearcă pe desen ↓</a>'
        exercise = Path(__file__).with_name("contrast.html.inc").read_text(encoding="utf-8")
    elif post["slug"] == GRADIENT_SLUG:
        jump = '<a class="degrade-jump" href="#degradeu">Compară cele două variante ↓</a>'
        exercise = Path(__file__).with_name("degrade.html.inc").read_text(encoding="utf-8")
    elif post["slug"] == DRAWING_SLUG:
        jump = '<a class="points-jump" href="#repere">Compară cele două sprâncene ↓</a>'
        exercise = Path(__file__).with_name("repere.html.inc").read_text(encoding="utf-8")
    elif post["slug"] == MAPPING_SLUG:
        jump = '<a class="mapping-jump" href="#exercitiu">Încearcă pe desen ↓</a>'
        exercise = Path(__file__).with_name("mapping.html.inc").read_text(encoding="utf-8")
    elif post.get("checklist"):
        label = post.get("checklist_jump", "Deschide fișa pentru prima clientă")
        legend = post.get("checklist_title", "Fișa mea înainte de pensat")
        jump = f'<a class="client-jump" href="#fisa">{esc(label)} ↓</a>'
        checks = "".join(
            f'<label><input type="checkbox"><span>{esc(item)}</span></label>'
            for item in post["checklist"]
        )
        exercise = f"""<form id="fisa" class="client-sheet" autocomplete="off">
          <fieldset>
            <legend>{esc(legend)}</legend>
            {checks}
          </fieldset>
          <button type="reset">Șterge bifele</button>
        </form>"""
    elif post.get("practice"):
        prompt, options = post["practice"]
        answers = "".join(
            f'<details class="clean-acc" name="practice"><summary>{esc(option)}</summary>'
            f'<div class="acc-body"><p>{esc(feedback)}</p></div></details>'
            for option, feedback in options
        )
        exercise = f"""<aside class="lesson-exercise" id="exercitiu">
          <span class="eyebrow">Exercițiu · Alege un răspuns</span>
          <h3>{esc(prompt)}</h3>
          <div class="details-stack">{answers}</div>
        </aside>"""
    elif post.get("exercise"):
        prompt, label, solution = post["exercise"]
        exercise = f"""<aside class="lesson-exercise">
          <span class="eyebrow">Exercițiu</span>
          <h3>{esc(prompt)}</h3>
          <details class="clean-acc"><summary>{esc(label)}</summary>
            <div class="acc-body"><p>{esc(solution)}</p></div>
          </details>
        </aside>"""
    if lesson:
        if post["slug"] == ARC_SLUG:
            intro = render_arc_pair(post, slug)
        else:
            caption = post.get("hero_caption", "Practică individuală în atelier · Pitești")
            intro = f"""<figure class="choice-photo lesson-photo">
          {render_img(post["hero_img"], post["hero_alt"], slug, priority=True, sizes="(max-width: 480px) 90vw, 440px")}
          <figcaption>{esc(caption)}</figcaption>
        </figure>"""
        if post.get("offer") == "masterclass-perfectionare":
            price_link = '<a class="lesson-price" href="../../cursuri-academie/#masterclass-perfectionare">Masterclass de perfecționare ↗<small>Individual · Pitești</small></a>'
        elif post.get("course_id"):
            course = next(c for c in COURSES if c["id"] == post["course_id"])
            price_link = f"""<a class="lesson-price" href="../../cursuri-academie/#{course['id']}">Programa cursului de laminare ↗
          <small>{course_price(course)} · {esc(course['duration'])} · {esc(course['hours'])}</small></a>"""
        elif post.get("service"):
            name, duration, href = treatments[post["service"]]
            price_link = f'<a class="lesson-price" href="{esc(href)}">{esc(name)} ↗<small>{esc(duration)}</small></a>'
        else:
            course = next(c for c in COURSES if c["id"] == "curs-baza")
            price_link = f"""<a class="lesson-price" href="../../cursuri-academie/#{course['id']}">Programa cursului de bază ↗
          <small>{course_price(course)} pentru ambele zile · {esc(course['hours'])}</small></a>"""
        buttons = []
        for second, label in post["chapters"]:
            clock = f"{second // 60:02}:{second % 60:02}"
            buttons.append(f"""<button type="button" data-second="{second}" aria-controls="lectie">
              <time datetime="PT{second}S">{clock}</time><span>{esc(label)}</span>
              <svg aria-hidden="true" viewBox="0 0 16 16"><path d="M4 2L14 8 4 14Z"/></svg>
            </button>""")
        if post.get("slow_replay"):
            second, label = post["slow_replay"]
            buttons.append(f"""<button type="button" data-replay="{second}" aria-controls="lectie">
              <strong>0,5×</strong><span>{esc(label)}</span>
              <svg aria-hidden="true" viewBox="0 0 16 16" fill="none"><path fill="none" stroke="currentColor" stroke-width="1.5" d="M2 7a6 6 0 1 1 1 5M2 2v5h5"/></svg>
            </button>""")
        chapters = f"""<div class="lesson-chapters" role="group" aria-label="Redă de la capitolul ales" hidden>
          {"".join(buttons)}
        </div><script src="../../assets/prima-zi.js?v=1" defer></script>"""
        if post.get("slow_replay"):
            chapters += '<script src="../../assets/penseta.js?v=1" defer></script>'
        links = [None] * len(signs[1])
    elif post["slug"] == MASCARA_SLUG:
        intro = f"""<figure class="choice-photo lash-photo">
          {render_img(post["hero_img"], "Gene naturale după laminare coreeană în atelierul din Pitești", slug, priority=True, sizes="(max-width: 480px) 90vw, 440px")}
          <figcaption>Gene naturale după Korean Lash Lift · Pitești</figcaption>
        </figure>"""
        jump = '<a class="lash-jump" href="#ora-machiajului" hidden>Calculează ora potrivită ↓</a>'
        chapters = render_lash_clock()
        links = [("Vezi curbura din profil", "", "../laminare-gene-coreeana-korean-lash-lift-ghid/"),
                 ("Îngrijirea după laminare", "", "../../laminare-gene-korean-pitesti/#rimel-dupa-laminare"),
                 treatments["gene"]]
    elif post["slug"] == PENSAT_SLUG:
        intro = render_pensat_map(post, slug)
        links = [("Cum completezi coada", "", "../cum-alegi-creionul-pentru-sprancene/"),
                 ("Ce fac cu firele lungi", "", "../se-tund-sprancenele-dese/"),
                 treatments["stilizare"]]
    elif post["slug"] == TINT_SLUG:
        intro = f"""<figure class="choice-photo tint-photo">
          {render_img(post["hero_img"], "Aplicarea culorii cu pensula la coada sprâncenei", slug, priority=True, sizes="(max-width: 460px) 90vw, 410px")}
          <figcaption>
            <div class="tint-scale tint-skin"><strong>Pe piele</strong><span>Cam 1 sau 2 săptămâni</span></div>
            <div class="tint-scale tint-hair"><strong>Pe fir</strong><span>3 până la 5 săptămâni, uneori 6</span></div>
          </figcaption>
        </figure>"""
        links = [("Cum aleg creionul", "", "../cum-alegi-creionul-pentru-sprancene/"),
                 ("Henna sau vopsea?", "", "../vopsit-sprancene-clasic-vs-henna-brows-cum-alegi/"),
                 treatments["vopsire"]]
    else:
        comparison = render_ba_stage(
            "tonare-vopsire-sprancene-inainte", "tonare-vopsire-sprancene-dupa",
            "Corecția formei, rarefiere și tonare fără laminare", slug, featured=True)
        intro = f"""<figure class="choice-photo">
          {comparison}
          <figcaption>Mută linia ca să compari forma și culoarea înainte și după stilizare.</figcaption>
        </figure>"""
        links = [treatments[key] for key in ("laminare", "stilizare", "tonare")]
    title, _, last_word = post["title"].rpartition(" ")
    published = datetime.fromisoformat(post["date"])
    months = "ianuarie februarie martie aprilie mai iunie iulie august septembrie octombrie noiembrie decembrie".split()
    byline = f"{published.day} {months[published.month - 1]} {published.year}"
    choices = []
    sources = post.get("references", [None] * len(links))
    for destination, text, source in zip(links, signs[1], sources, strict=True):
        observation, advice = text.split(". ", 1)
        if destination is None:
            citation = ""
            if source:
                source_title, url = source
                citation = f'<p><small>American Academy of Dermatology · <a href="{esc(url)}" rel="noreferrer">{esc(source_title)} ↗</a></small></p>'
            choices.append(f"<li><h3>{esc(observation)}</h3><p>{esc(advice)}</p>{citation}</li>")
            continue
        name, duration, link = destination
        timing = f"<small>{esc(duration)}</small>" if duration else ""
        choices.append(f"""<li>
          <div><h3>„{esc(observation)}”</h3><p>{esc(advice)}</p></div>
          <a href="{esc(link)}">{esc(name)} <span aria-hidden="true">↗</span>{timing}</a>
        </li>""")
    reading = "".join(
        f'<a href="../{key}/"><span>{esc(POST_BY_SLUG[key]["title"])}</span><span aria-hidden="true">→</span></a>'
        for key in post["related"]
    )
    return f"""
<article class="brow-study choice-study{' lesson-page' if lesson else ''}">
  <header class="study-intro">
    <div class="container">
      <nav class="breadcrumbs" aria-label="Navigare"><a href="../../">Acasă</a> <span>/</span> <a href="../">Blog</a> <span>/</span> <span>{esc(post["tag"])}</span></nav>
      <div class="study-grid">
        <div class="study-lead">
          <span class="eyebrow">Din atelier · Pitești</span>
          <h1>{esc(title)} <em>{esc(last_word)}</em></h1>
          <p class="quick-answer-box">{esc(post['quick_answer'])}</p>
          <div class="study-author">
            <a href="../../despre-adela/">{render_img('adela-czitron-penseta-brow-artist', 'Adela Czitron', slug, sizes='52px')}</a>
            <div><a href="../../despre-adela/">Adela Czitron</a>
              <small><time datetime="{post['date']}">{byline}</time> · {post['read_min']}</small>
            </div>
          </div>{jump}
        </div>
        {intro}
      </div>
    </div>
  </header>
  <div class="container">
    <section class="study-brush" id="in-atelier">
      <video{' id="lectie"' if lesson else ''} width="{video_width}" height="{video_height}" controls playsinline preload="none"
             poster="../../{film}.jpg" src="../../{film}.mp4" aria-label="{esc(case[0])}">
        <track kind="captions" srclang="ro" label="Română" src="../../{film}.ro.vtt">
        <a href="../../{film}.mp4">{esc(case[0])}</a>
      </video>
      <div>
        {booking}<h2>{esc(case[0])}</h2>
        {paragraphs(case)}{chapters}
      </div>
    </section>{zone_demo}
    <section class="choice-options">
      <h2>{esc(signs[0])}</h2>
      <ul>{"".join(choices)}</ul>{exercise}
    </section>
  </div>
  <section class="choice-message">
    <div class="container">
      <div>
        <h2>{esc(message[0])}</h2>
        <a href="../../cum-ajung/">Str. Ana Ipătescu nr. 2, Pitești ↗</a>{price_link}{preferences}
      </div>
      <div>
        {paragraphs(message)}{draft}
        <a class="btn btn-primary" data-booking href="{esc(whatsapp(post['request']))}" target="_blank" rel="noopener noreferrer">Scrie-mi pe WhatsApp ↗</a>
      </div>
    </div>
  </section>
  {render_faqs_html(post["faqs"])}
  <section class="container choice-reading">
    <h2>Citește și</h2>
    <div class="reading-list">{reading}</div>
  </section>
</article>"""


BROW_FILM = "assets/video/tuns-sprancene-adela"
BROW_FILM_TITLE = "De ce nu tund de obicei sprâncenele dese"


def build_brow_guide(post, slug):
    if post["slug"] in GUIDE_SLUGS:
        if post.get("film"):
            film, duration, uploaded, film_desc = post["film"]
            film_title = post["title"]
        elif post["slug"] == TINT_SLUG:
            film, duration, uploaded = TINT_FILM, "PT26S", "2026-12-02"
            film_title = "De ce se estompează conturul sprâncenelor după vopsire?"
            film_desc = "Îți arăt de ce pielea se vede din nou între fire chiar dacă sprâncenele sunt încă vopsite."
        else:
            film, duration, uploaded = CHOICE_FILM, "PT28S", "2026-10-28"
            film_title = post["sections"][0][0]
            film_desc = "Cum am corectat arcul sprâncenelor și am încălzit nuanța firelor prin rarefiere, tonare și vopsire."
        film_id = "in-atelier"
        body = render_choice_study(post, slug, film)
    else:
        body = render_brow_study(post, slug)
        film, film_id, duration, uploaded = BROW_FILM, "forfecuta", "PT46S", "2025-06-18"
        film_title = BROW_FILM_TITLE
        film_desc = "Îți explic de ce păstrez lungimea firelor și când aleg să scurtez doar câteva dintre ele."
    image = MANIFEST[post["hero_img"]]["1200w"]
    article = {
        "@type": "BlogPosting", "@id": f"{SITE_URL}{slug}#article",
        "articleSection": TOPICS[post["topics"][0]], "headline": post["title"], "description": post["meta_desc"],
        "image": f"{SITE_URL}{image['file']}", "inLanguage": "ro",
        "datePublished": post["date"], "dateModified": modified(slug),
        "author": {"@id": f"{SITE_URL}#adela-czitron"},
        "publisher": {"@id": f"{SITE_URL}#salon"},
        "video": {
            "@type": "VideoObject", "@id": f"{SITE_URL}{slug}#{film_id}",
            "name": film_title, "inLanguage": "ro",
            "description": film_desc,
            "thumbnailUrl": f"{SITE_URL}{film}.jpg",
            "contentUrl": f"{SITE_URL}{film}.mp4",
            "duration": duration, "uploadDate": uploaded,
            "creator": {"@id": f"{SITE_URL}#adela-czitron"},
        },
        "mainEntityOfPage": f"{SITE_URL}{slug}",
    }
    graph = build_json_ld(slug, post["meta_title"], post["meta_desc"],
                          [("Acasă", ""), ("Blog", "blog/"), (post["tag"], slug)],
                          faqs=post["faqs"], extra_nodes=[article])
    write_page(slug, render_shell(
        slug, post["meta_title"], post["meta_desc"], body, graph,
        active_nav="blog/", og_image_rel=image["file"], og_image_alt=post["title"],
        og_image_size=(image["w"], image["h"]),
    ))


def render_brow_study(post, slug):
    """The photographed comparison is separate from the two linked Instagram cases."""
    photos = {key: esc(BRAND["instagram_url"] + path) for key, path in post["photos"].items()}
    intro, options, case_one, case_two = post["sections"]
    intro_paragraphs = "".join(f"<p>{esc(text)}</p>" for text in intro[1])
    choices = []
    for text in options[1]:
        lead, explanation = text.split(". ", 1)
        choices.append(f"<li><strong>{esc(lead)}.</strong> {esc(explanation)}</li>")
    cases = []
    for number, (case, key) in enumerate([(case_one, "density"), (case_two, "correction")], 1):
        cases.append(f"""<div class="study-case">
          <span class="eyebrow">Cazul 0{number}</span>
          <h3>{esc(case[0])}</h3>
          <p>{esc(case[1][0])}</p>
          <a href="{photos[key]}" target="_blank" rel="noopener noreferrer">Vezi înainte și după ↗</a>
        </div>""")

    # Coordinates on the 760 × 1026 original. Show rows 146 through 596 without stretching.
    markers = [
        ("Începutul", "Privește firele de lângă nas. În dreapta, vârfurile se așază oblic, spre arc.",
         "M43 135 Q76 106 120 122 M438 115 Q476 93 516 110"),
        ("Arcul", "Uită-te la linia albă. Vezi unde e punctul cel mai înalt al sprâncenei?",
         "M150 123 Q230 91 281 124 M532 105 Q609 79 663 119"),
        ("Coada", "Vezi cum se îngustează sprânceana spre tâmplă? Aici păstrez firele lungi care dau forma cozii.",
         "M273 125 Q320 137 346 182 M655 112 Q704 127 721 165"),
    ]
    paths, controls, captions = render_zone_controls(markers)
    return f"""
<article class="brow-study">
  <header class="study-intro">
    <div class="container">
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../../">Acasă</a> <span>/</span> <a href="../">Blog</a> <span>/</span> <span>Stilizare</span></nav>
      <div class="study-grid">
        <div class="study-lead">
          <span class="eyebrow">Din atelier · Pitești</span>
          <h1>Se tund sprâncenele <em>dese?</em></h1>
          <p class="quick-answer-box">{esc(post['quick_answer'])}</p>
          <div class="study-author">
            <a href="../../despre-adela/">{render_img('adela-czitron-penseta-brow-artist', 'Adela Czitron', slug, sizes='52px')}</a>
            <div><a href="../../despre-adela/">Adela Czitron</a>
              <small><time datetime="{post['date']}">29 decembrie 2026</time> · {post['read_min']}</small>
            </div>
          </div>
        </div>
        <figure class="study-compare">
          <div class="study-photo">
            {render_img(post['hero_img'], 'Aceeași sprânceană înainte și după stilizare, văzută de aproape', slug, priority=True, sizes='(max-width: 860px) 94vw, 600px')}
            <svg viewBox="0 0 760 450" fill="none" stroke="white" stroke-width="3" stroke-linecap="round" aria-hidden="true">{"".join(paths)}</svg>
            <div aria-hidden="true"><span>Înainte</span><span>După stilizare</span></div>
          </div>
          <figcaption>
            <fieldset aria-label="Alege zona pe care vrei să o compari">{"".join(controls)}</fieldset>
            <div class="study-notes">{"".join(captions)}</div>
          </figcaption>
        </figure>
      </div>
    </div>
  </header>

  <div class="container">
    <section class="study-brush">
      <video id="forfecuta" width="720" height="1280" controls playsinline preload="none"
             poster="../../{BROW_FILM}.jpg" src="../../{BROW_FILM}.mp4" aria-label="{esc(BROW_FILM_TITLE)}">
        <track kind="captions" srclang="ro" label="Română" src="../../{BROW_FILM}.ro.vtt">
        <a href="../../{BROW_FILM}.mp4">{esc(BROW_FILM_TITLE)}</a>
      </video>
      <div>
        <h2>{esc(intro[0])}</h2>
        {intro_paragraphs}
      </div>
    </section>
    <section class="study-options">
      <div>
        <h2>{esc(options[0])}</h2>
      </div>
      <ul>{"".join(choices)}</ul>
    </section>
  </div>

  <section class="study-examples">
    <div class="container">
      <h2>Două cazuri din atelier</h2>
      <div class="study-cases">{"".join(cases)}</div>
    </div>
  </section>
  {render_faqs_html(post['faqs'], 'Înainte de programare')}
  <section class="container study-book">
    <div>
      <h2>Stilizare și pensat în Pitești</h2>
      <p>{TREATMENTS[0][2]} · <a href="../../cum-ajung/">Str. Ana Ipătescu nr. 2, scara A ↗</a></p>
    </div>
    <a class="btn btn-primary" data-booking href="{esc(whatsapp(BROW_REQUEST))}" target="_blank" rel="noopener noreferrer">Scrie-mi pe WhatsApp ↗</a>
    <div class="reading-list">
      <a href="../../servicii/#stilizare"><span>Ce include ședința de stilizare</span><span aria-hidden="true">→</span></a>
      <a href="../deschidere-chimica-tonare-sprancene-vs-decolorare/"><span>Când culoarea firelor e prea închisă</span><span aria-hidden="true">→</span></a>
    </div>
  </section>
</article>"""


def journal_nav(page, slug):
    def link(n, text, label):
        current = ' aria-current="page"' if page == n else ""
        if not 1 <= n <= len(JOURNAL_PATHS):
            return f'<span aria-hidden="true">{text}</span>'
        return f'<a href="{href_to(JOURNAL_PATHS[n-1], slug)}" aria-label="{label}"{current}>{text}</a>'
    pages = [link(page-1, "←", "Pagina anterioară")]
    pages.extend(link(n, n, f"Pagina {n}") for n in range(1, len(JOURNAL_PATHS)+1))
    pages.append(link(page+1, "→", "Pagina următoare"))
    return "".join(pages)


def build_journal_page(page, slug):
    start = (page-1) * PAGE_SIZE
    posts = BLOG_POSTS[start:start+PAGE_SIZE]
    title = "Jurnalul atelierului | Sprâncene și gene cu Adela Czitron"
    desc = "Îți arăt cum aleg forma și culoarea sprâncenelor, ce poți face acasă după laminare și cum lucrăm împreună la cursurile individuale din Pitești."
    crumbs = [("Acasă", ""), ("Blog", "blog/")]
    if page > 1:
        title = f"Jurnalul atelierului · Pagina {page} | Adela Czitron"
        desc = f"Pagina {page} din jurnalul meu. " + " ".join(p["title"] for p in posts[:2])
        if len(desc) > 160:
            desc = f"Pagina {page} din jurnalul meu. {posts[0]['title']}"
        crumbs.append((f"Pagina {page}", slug))

    def card(index, post):
        path = href_to(f"blog/{post['slug']}/", slug)
        topics = post["topics"]
        category = TOPICS[topics[0]]
        keywords = " ".join((post["tag"], post["slug"], post["excerpt"], *(TOPICS[t] for t in topics)))
        return (
            f'<article class="post-card" data-order="{index}" data-topics="{" ".join(topics)}" data-terms="{esc(keywords)}">'
            f'<a class="journal-story" href="{path}" aria-labelledby="titlu-{index}">'
            f'<span class="post-card-img">{render_post_cover(post, slug, priority=index == start)}</span>'
            f'<div class="journal-copy"><span class="post-tag">{category} <span>· {esc(post["read_min"])}</span></span>'
            f'<h2 class="journal-title" id="titlu-{index}">{esc(post["title"])}</h2></div></a></article>'
        )

    cards, reserve = [], []
    for index, post in enumerate(BLOG_POSTS):
        (cards if start <= index < start+len(posts) else reserve).append(card(index, post))
    filters = "".join(f'<button type="button" data-topic="{key}" aria-pressed="false">{label}</button>'
                      for key, label in TOPICS.items())
    body = f"""
<section class="journal container" data-size="{PAGE_SIZE}" data-page="{page}">
  <nav class="breadcrumbs" aria-label="Navigare"><a href="{prefix_for(slug)}">Acasă</a> <span>/</span> <a href="{href_to('blog/',slug)}">Blog</a></nav>
  <div class="journal-heading">
    <h1>Jurnalul atelierului</h1>
    <label class="journal-search" hidden>
      <svg viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/></svg>
      <input type="search" aria-label="Caută în toate articolele" placeholder="Caută în jurnal" maxlength="80" autocomplete="off">
    </label>
  </div>
  <div class="journal-tools">
    <div class="journal-topics" role="group" aria-label="Filtrează după subiect" hidden>
      <button type="button" data-topic="" aria-pressed="true">Toate</button>{filters}
    </div>
    <span class="journal-count" role="status" aria-atomic="true">{start+1}-{start+len(posts)} din {len(BLOG_POSTS)}</span>
  </div>
  <div class="journal-list" tabindex="-1">{"".join(cards)}</div>
  <div class="journal-empty" hidden>
    <p>N-am găsit articole pentru această căutare.</p>
    <button type="button">Vezi toate articolele</button>
  </div>
  <nav class="journal-pages" aria-label="Paginile jurnalului">{journal_nav(page, slug)}</nav>
  <template id="journal-archive">{"".join(reserve)}</template>
</section>
<script src="{prefix_for(slug)}assets/journal.js?v=1" defer></script>
"""
    listing = {
        "@type": "ItemList", "@id": f"{SITE_URL}{slug}#articole",
        "name": title, "numberOfItems": len(posts),
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": p["title"], "url": f"{SITE_URL}blog/{p['slug']}/"}
            for i, p in enumerate(posts, 1)
        ],
    }
    jld = build_json_ld(slug, title, desc, crumbs, extra_nodes=[listing])
    write_page(slug, render_shell(
        slug, title, desc, body, jld, active_nav="blog/",
        og_image_rel=JOURNAL_CARD,
        og_image_alt="Adela Czitron, Jurnalul atelierului. Sprâncene, gene și cursuri.",
    ))


def build_blog():
    for page, slug in enumerate(JOURNAL_PATHS, 1):
        build_journal_page(page, slug)

    # Individual Blog Posts
    for post in BLOG_POSTS:
        a_slug = f"blog/{post['slug']}/"
        if post["slug"] in GUIDE_SLUGS | {BROW_SLUG}:
            build_brow_guide(post, a_slug)
            continue
        sections_html = []
        figs = post["figures"]

        for idx, (sec_h2, paras) in enumerate(post["sections"]):
            p_html = "".join(f"<p>{esc(pr)}</p>" for pr in paras)
            fig_block = ""
            pair = figs[2 * idx:2 * idx + 2]
            if pair:
                compare = idx == 0 and post.get("comparison")
                group = "article-figure-grid comparison" if compare else "article-figure-grid"
                figures = "".join(
                    f'<figure class="article-figure">{render_img(name, caption, a_slug, sizes="(max-width: 760px) 92vw, 370px")}'
                    f'<figcaption>{esc(caption)}</figcaption></figure>'
                    for name, caption in pair
                )
                fig_block = f'<div class="{group}">{figures}</div>'
            sections_html.append(f"<h2>{esc(sec_h2)}</h2>{p_html}{fig_block}")

        other_links = [
            f'<a href="../{esc(key)}/"><span>{esc(POST_BY_SLUG[key]["title"])}</span><span aria-hidden="true">→</span></a>'
            for key in post["related"]
        ]
        offer = post["offer"]
        if offer == "programa":
            target, label = "cursuri-academie/#programa", "Programă și prețuri"
            question = "Ce ai vrea să înveți la curs?"
            rows = "".join(
                f'<a href="../../cursuri-academie/#{course["id"]}">'
                f'<span>{esc(course["name"])}<br><small>{esc(course["duration"])}</small></span>'
                f'<span>{course_price(course).replace(" ", "&nbsp;")}&nbsp;↗</span></a>'
                for course in COURSES
            )
            sections_html.append(
                '<h2>Cât costă cursurile individuale în Pitești?</h2>'
                f'<div class="reading-list">{rows}</div>'
            )
        else:
            target = f"servicii/#{offer}"
            label = next(t[1] for t in TREATMENTS if t[0] == offer)
            question = "Ai o întrebare pentru mine?"
        published = datetime.fromisoformat(post["date"]).strftime("%d.%m.%Y")
        updated = modified(a_slug)
        date_text = f'<time datetime="{post["date"]}">{published}</time>'
        if updated != post["date"]:
            date_text += f' · Actualizat <time datetime="{updated}">{datetime.fromisoformat(updated):%d.%m.%Y}</time>'

        extra = [
            {
                "@type": "BlogPosting",
                "@id": f"{SITE_URL}{a_slug}#article",
                "articleSection": TOPICS[post["topics"][0]], "headline": post["title"],
                "description": post["meta_desc"],
                "image": f"{SITE_URL}{MANIFEST[post['hero_img']]['1200w']['file']}",
                "datePublished": post["date"],
                "dateModified": modified(a_slug),
                "inLanguage": "ro",
                "author": {"@id": f"{SITE_URL}#adela-czitron"},
                "publisher": {"@id": f"{SITE_URL}#salon"},
                "mainEntityOfPage": f"{SITE_URL}{a_slug}",
            }
        ]

        a_body = f"""
<section class="page-hero article-intro">
  <div class="container page-hero-split">
    <div>
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../../">Acasă</a> <span>/</span> <a href="../">Blog</a> <span>/</span> <span>{esc(post['tag'])}</span></nav>
      <span class="eyebrow"><a href="../../despre-adela/">Adela Czitron</a> · {esc(post['read_min'])}</span>
      <h1>{esc(post['title'])}</h1>
      <div class="quick-answer-box">
        {esc(post['quick_answer'])}
      </div>
      <div class="journal-dates">{date_text}</div>
    </div>
    <div class="hero-arch-wrap">
      <div class="hero-arch-frame" style="max-width:330px">
        <div class="hero-arch-inner{' flat-cover' if post.get('full_portrait') else ''}">
          {render_img(post['hero_img'], post['title'], a_slug, priority=True, cls="lesson-cover" if post["hero_img"] == "curs-individual-demonstratie-adela" else "", sizes="(max-width: 760px) 80vw, 330px")}
        </div>
      </div>
    </div>
  </div>
</section>

<article class="section">
  <div class="container article-shell article-prose">
    {"".join(sections_html)}

    <div class="article-contact">
      <h3>{question}</h3>
      <div class="hero-ctas" style="margin-bottom:0">
        <a class="btn btn-primary" data-booking href="{esc(whatsapp(post['request']))}" target="_blank" rel="noopener noreferrer">Scrie-mi pe WhatsApp</a>
        <a class="btn btn-outline" href="../../{esc(target)}">{esc(label)}</a>
      </div>
    </div>

    <div style="margin-top:36px">
      <h3>Citește și</h3>
      <div class="reading-list">
        {"".join(other_links)}
      </div>
    </div>
  </div>
</article>

{render_faqs_html(post["faqs"], "Întrebări frecvente")}
"""
        a_jld = build_json_ld(
            a_slug,
            post["meta_title"],
            post["meta_desc"],
            [("Acasă", ""), ("Blog", "blog/"), (post["tag"], a_slug)],
            faqs=post["faqs"],
            extra_nodes=extra,
        )
        article_image = MANIFEST[post["hero_img"]]["1200w"]
        write_page(
            a_slug,
            render_shell(
                a_slug,
                post["meta_title"],
                post["meta_desc"],
                a_body,
                a_jld,
                active_nav="blog/",
                og_image_rel=article_image["file"],
                og_image_alt=post["title"],
                og_image_size=(article_image["w"], article_image["h"]),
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
        ("Intrarea", "Atelierul e la nr. 2. Street View afișează numărul din dreptul camerei.",
         "https://www.google.com/maps/embed?pb=!4v1798480634042!6m8!1m7!1srjmhEEwM48zQUJIfA5Zawg!2m2!1d44.86015800582737!2d24.86971018582343!3f124.78384686985643!4f0!5f0.7820865974627469",
         "https://www.google.com/maps/@?api=1&map_action=pano&pano=rjmhEEwM48zQUJIfA5Zawg&heading=124.78&pitch=0"),
        ("Hartă", "Strada Ana Ipătescu nr. 2, Pitești",
         "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d2828.117809294447!2d24.8694595!3d44.8598964!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x40b2bdec6aff1837%3A0x4691771318e128db!2sAtelierul%20de%20Spr%C3%A2ncene%20Adela%20Czitron!5e0!3m2!1sro!2sro!4v1798480508865!5m2!1sro!2sro",
         BRAND['maps_url']),
    ]
    icons = {
        "Intrarea": "M3 21h18M5 21V4a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v17M9 21V7h6v14m-2.5-7h.25",
        "Hartă": "m2 5 7-3 6 3 7-3v17l-7 3-6-3-7 3zM9 2v17M15 5v17",
    }
    links = "".join(
        f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer" data-scene="{esc(embed)}" data-hint="{esc(hint)}">'
        f'<svg aria-hidden="true" width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="{icons[label]}"/></svg>{label}</a>'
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
        <a class="inside-link" href="{esc(interior_photo)}" target="_blank" rel="noopener noreferrer">Fotografie din atelier ↗</a>
      </div>
      <div class="arrival-tour" id="tur-360" data-tour>
        <div class="tour-views" role="group" aria-label="Vederi din Google Maps">{links}</div>
        <div class="tour-stage">
          <a class="tour-start" href="{esc(scenes[0][3])}" target="_blank" rel="noopener noreferrer">
            <span class="eyebrow">Google Street View</span>
            <span class="btn btn-primary">Pornește turul 360°</span>
          </a>
        </div>
        <p class="tour-hint" aria-live="polite">Harta și turul 360° se încarcă doar cu acordul tău.</p>
        <button class="cookie-settings tour-settings" type="button" hidden data-cookie-open aria-haspopup="dialog">Setări cookie-uri</button>
        <a class="tour-external" hidden href="{esc(scenes[0][3])}" target="_blank" rel="noopener noreferrer">Deschide în Google Maps ↗</a>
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
<section class="page-hero contact-intro">
  <div class="container page-hero-split">
    <div>
      <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Contact</span></nav>
      <h1>Programări în Pitești</h1>
      <p>Lucrez de luni până sâmbătă, cu programare. Scrie-mi ce procedură vrei și când poți veni. Pentru cursuri, scrie „CURS” și spune-mi ce experiență ai.</p>
      <div class="hero-ctas">
        <a class="btn btn-primary" href="{BRAND['whatsapp_url']}?text=Bun%C4%83%2C%20Adela!%20A%C8%99%20dori%20o%20programare%20%C3%AEn%20atelierul%20din%20Pite%C8%99ti." target="_blank" rel="noopener noreferrer">Scrie pe WhatsApp</a>
        <a class="btn btn-outline" href="tel:{BRAND['phone_e164']}">{esc(BRAND['phone_display'])}</a>
      </div>
      <div class="studio-address">
        <h2>Atelierul de Sprâncene</h2>
        <p>{esc(BRAND['street'])}<br>{esc(BRAND['postal_code'])} Pitești, Argeș</p>
        <p>Ca reper, caută copertina albă „Illusion” de lângă scara A.</p>
        <div class="studio-links">
          <a href="../cum-ajung/#tur-360">Vezi intrarea 360°</a>
          <a href="{esc(BRAND['directions_url'])}" target="_blank" rel="noopener noreferrer">Traseu ↗</a>
          <a href="{esc(BRAND['instagram_url'])}" target="_blank" rel="noopener noreferrer">Instagram ↗</a>
        </div>
      </div>
    </div>
    <div class="hero-arch-wrap">
      <div class="hero-arch-frame">
        <div class="hero-arch-inner">
          {render_img("adela-czitron-zambet-atelier", "Adela Czitron, Atelierul de Sprâncene din Pitești", slug)}
        </div>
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
    p_desc = "Cum folosim datele pentru programări și cursuri la Adela Czitron în Pitești. Setări pentru statistici și Google Maps."
    p_body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="../">Acasă</a> <span>/</span> <span>Politică de Confidențialitate</span></nav>
    <h1>Politică de Confidențialitate și Cookie-uri</h1>
  </div>
</section>
<section class="section">
  <div class="container article-shell article-prose">
    <h2>Date de contact</h2>
    <p>Adela Czitron, Atelierul de Sprâncene, {esc(BRAND['full_address'])}. Pentru întrebări privind prelucrarea datelor personale, ne puteți contacta telefonic sau prin WhatsApp la <a href="tel:{BRAND['phone_e164']}">{esc(BRAND['phone_display'])}</a>.</p>
    <h2>Accesarea site-ului</h2>
    <p>Site-ul folosește GitHub Pages pentru găzduire și Cloudflare pentru distribuție și protecție. Pentru livrarea paginilor și prevenirea abuzurilor, acești furnizori pot prelucra date tehnice precum adresa IP, ora cererii, pagina solicitată și tipul browserului. Interesul legitim urmărit este funcționarea în siguranță a site-ului.</p>
    <p>Nu folosim reclame personalizate și nu înregistrăm ecranul. Fotografiile și videoclipurile din pagini sunt găzduite pe site. Linkurile spre WhatsApp, Instagram, Facebook și Google Maps deschid servicii externe care aplică propriile reguli de confidențialitate.</p>
    <h2 id="statistici">Statistici de vizitare</h2>
    <p>Cu acordul dumneavoastră, atelierul utilizează serviciul de analiză a traficului WSOD Marketing Hub pentru a evalua interesul pentru paginile site-ului și utilizarea opțiunilor de contact. Serviciul înregistrează pagina vizitată, domeniul de proveniență, durata vizitei, procentul de pagină parcurs și clicurile pe butoanele de apel și WhatsApp. Aceste statistici nu includ conținutul mesajelor, numărul dumneavoastră de telefon sau parametrii din adresa paginii.</p>
    <p>Serverul folosește detalii despre browser, dispozitiv, limbă și, când sunt disponibile, țară și oraș. Din adresa IP și informații despre browser calculează un cod care se schimbă zilnic, ca să estimeze numărul de vizitatori. Istoricul statistic păstrează evenimentele și codul scurt, fără adresa IP în clar. Rapoartele zilnice acoperă ultimele 45 de zile cu activitate. Serviciul de statistici șterge automat fiecare înregistrare individuală la 30 de zile de la eveniment. Statisticile anonime se păstrează separat. Ștergerea datelor site-ului din browser nu șterge statisticile deja înregistrate pe server.</p>
    <p>Statisticile sunt opționale. Opțiunea se salvează în memoria locală a browserului pentru cel mult 6 luni. Dacă ștergeți datele site-ului mai devreme, opțiunea se pierde și vi se va solicita din nou acordul. Puteți refuza sau retrage acordul oricând din „Setări cookie-uri”. Retragerea oprește imediat colectarea statisticilor. Accesul la site și la programări rămâne disponibil indiferent de opțiunea aleasă.</p>
    <p hidden data-cookie-settings><button type="button" class="cookie-settings" data-stats-open aria-controls="atelier-stats">Setări cookie-uri</button></p>
    <h2 id="harta">Google Maps și Street View</h2>
    <p>În pagina <a href="../cum-ajung/">Cum ajung</a> puteți consulta adresa și indicațiile de orientare fără a activa Google Maps. Harta și imaginile stradale furnizate de Google se încarcă numai cu acordul dumneavoastră. Google primește date tehnice, inclusiv adresa IP și detalii despre browser, și poate citi sau salva cookie-uri pentru afișarea serviciului, securitate și preferințe.</p>
    <p>Opțiunea pentru hartă se salvează separat în browser, pentru cel mult 6 luni sau până la ștergerea datelor site-ului, dacă aceasta are loc mai devreme. Dacă browserul blochează stocarea, alegerea poate fi păstrată doar pe pagina deschisă.</p>
    <p>Puteți retrage acordul din „Setări cookie-uri” în partea de jos a oricărei pagini. Retragerea oprește afișarea hărții integrate. Nu afectează prelucrarea anterioară și nu șterge datele deja primite de Google. Din setările de confidențialitate ale browserului puteți șterge datele site-urilor și bloca modulele cookie ale terților.</p>
    <p hidden data-cookie-settings><button type="button" class="cookie-settings" data-cookie-open aria-haspopup="dialog">Setări Google Maps</button></p>
    <h2>Programări și cursuri</h2>
    <p>Atunci când ne contactați pentru o programare sau un curs, folosim numele, datele de contact și detaliile pe care ni le comunicați pentru a răspunde cererii, a stabili programarea și a presta serviciul solicitat. Temeiul este pregătirea sau executarea contractului la cererea dumneavoastră. Fără o modalitate de contact nu putem confirma rezervarea.</p>
    <p>Durata păstrării depinde de timpul necesar soluționării cererii și gestionării programării sau cursului, precum și de eventualele obligații legale de păstrare a documentelor aferente. Site-ul nu are un formular care să stocheze mesajele.</p>
    <h2>Furnizori externi</h2>
    <p>Unii furnizori pot prelucra date în afara Spațiului Economic European. Detaliile despre păstrarea datelor, transferuri și garanțiile aplicate se găsesc în politicile <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noreferrer">GitHub</a>, <a href="https://www.cloudflare.com/privacypolicy/" rel="noreferrer">Cloudflare</a>, <a href="https://policies.google.com/privacy?hl=ro" rel="noreferrer">Google</a>, <a href="https://www.whatsapp.com/legal/privacy-policy-eea" rel="noreferrer">WhatsApp</a> și <a href="https://www.facebook.com/privacy/policy/" rel="noreferrer">Meta</a>.</p>
    <h2>Drepturile dumneavoastră</h2>
    <p>Puteți solicita accesul la date, rectificarea, ștergerea, restricționarea prelucrării sau portabilitatea, în condițiile GDPR. Vă puteți opune prelucrării bazate pe interes legitim și vă puteți retrage consimțământul oricând. Ne puteți contacta la numărul de mai sus sau puteți depune o plângere la <a href="https://www.dataprotection.ro/" rel="noreferrer">Autoritatea Națională de Supraveghere a Prelucrării Datelor cu Caracter Personal</a>.</p>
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
    <p>Site-ul prezintă serviciile, lucrările și cursurile oferite de Atelierul de Sprâncene Adela Czitron, la adresa {esc(BRAND['full_address'])}. Articolele și ghidurile au rol informativ.</p>
    <h2 id="drepturi-de-autor">2. Drepturi de autor și utilizarea materialelor</h2>
    <p>Textele originale scrise de Adela Czitron, inclusiv articolele, ghidurile și materialele de curs create de aceasta, sunt protejate prin drepturi de autor. Fotografiile lucrărilor, imaginile comparative și materialele video sunt protejate în aceeași măsură. Drepturile asupra materialelor realizate de alți autori aparțin titularilor respectivi.</p>
    <p>Cu excepția utilizărilor permise de lege, este interzisă copierea, adaptarea, traducerea, distribuirea sau republicarea integrală ori parțială a materialelor fără acordul prealabil scris al titularului drepturilor. Interdicția se aplică inclusiv publicării pe alte site-uri, pe rețele sociale, în reclame și în suporturi de curs, indiferent dacă utilizarea are sau nu scop comercial.</p>
    <p>Puteți distribui un link către pagina originală. Menționarea sursei nu înlocuiește acordul atunci când acesta este necesar. Rămân permise citatele scurte în condițiile prevăzute de Legea nr. 8/1996 privind dreptul de autor și drepturile conexe.</p>
    <p>Pentru a solicita permisiunea de utilizare, <a href="../contact/">contactați atelierul</a> și precizați materialul, scopul și locul publicării.</p>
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
      <a class="btn btn-outline" href="cursuri-academie/">Cursuri și prețuri <span aria-hidden="true">→</span></a>
      <a class="btn btn-outline" href="contact/">Contact Pitești</a>
    </div>
  </div>
</section>
"""
    e_jld = build_json_ld("404.html", e_title, e_desc, [])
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
        *JOURNAL_PATHS,
        *[f"blog/{p['slug']}/" for p in BLOG_POSTS],
        "cum-ajung/",
        "contact/",
        "despre-website/",  # Standalone page maintained outside render_shell.
    ]

    # sitemap.xml with xhtml:link hreflang
    url_nodes = []
    for s in indexable_slugs:
        loc = f"{SITE_URL}{s}"
        url_nodes.append(
            f"  <url>\n"
            f"    <loc>{esc(loc)}</loc>\n"
            f"    <lastmod>{modified(s)}</lastmod>\n"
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
- [Cum ajung la atelier]({SITE_URL}cum-ajung/): Traseu spre scara A și vederea intrării în Google Street View.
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
            f"      <pubDate>{rss_date(p['date'])}</pubDate>\n"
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
