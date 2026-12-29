#!/usr/bin/env python3
"""Validate HTML structure, single H1/title, image dimensions/alt, and all internal links & assets."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parent.parent
errors = []


class SiteParser(HTMLParser):
    def __init__(self, page: Path):
        super().__init__(convert_charrefs=True)
        self.page = page
        self.h1 = 0
        self.title = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h1":
            self.h1 += 1
        elif tag == "title":
            self.title += 1

        if tag == "img" and "data-lightbox-img" not in a:
            if not a.get("alt", "").strip() and not (a.get("aria-hidden") == "true" and a.get("alt") == ""):
                errors.append(f"{self.page.relative_to(ROOT)}: <img> missing non-empty alt ({a.get('src')})")
            if not a.get("width") or not a.get("height"):
                errors.append(f"{self.page.relative_to(ROOT)}: <img> missing width/height ({a.get('src')})")

        for key in ("href", "src", "srcset", "data-full-src"):
            if key not in a:
                continue
            val = a[key].strip()
            if not val and "data-lightbox-img" in a:
                continue
            urls = [part.strip().split()[0] for part in val.split(",")] if key == "srcset" else [val]
            for url in urls:
                if not url or url.startswith(("#", "//", "mailto:", "tel:", "data:", "javascript:")):
                    continue
                parsed = urlparse(url)
                if parsed.scheme or parsed.netloc:
                    continue
                rel_path = unquote(parsed.path)
                if not rel_path:
                    continue
                target = (ROOT / rel_path.lstrip("/")) if rel_path.startswith("/") else (self.page.parent / rel_path)
                if target.is_dir():
                    target = target / "index.html"
                if not target.exists():
                    errors.append(f"{self.page.relative_to(ROOT)}: broken local reference '{url}' -> {target}")


html_files = [p for p in sorted(ROOT.rglob("*.html")) if ".git" not in p.parts]
for page in html_files:
    parser = SiteParser(page)
    parser.feed(page.read_text(encoding="utf-8"))
    if parser.h1 != 1:
        errors.append(f"{page.relative_to(ROOT)}: expected 1 <h1>, found {parser.h1}")
    if parser.title != 1:
        errors.append(f"{page.relative_to(ROOT)}: expected 1 <title>, found {parser.title}")

webp_files = list((ROOT / "assets" / "images").glob("*.webp"))
if not webp_files:
    errors.append("No WebP images found in assets/images/")
for img in webp_files:
    if img.stat().st_size == 0:
        errors.append(f"Empty image file: {img}")

if errors:
    print("FAILED check-site:\n" + "\n".join(errors))
    raise SystemExit(1)

print(f"PASS check-site: {len(html_files)} HTML pages, {len(webp_files)} WebP files, all internal links, H1s, and image dimensions verified.")
