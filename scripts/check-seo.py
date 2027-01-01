#!/usr/bin/env python3
"""Verify canonical URLs, unique titles/descriptions, sitemap parity, hreflang, and 1:1 visible JSON-LD FAQ parity."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET
from urllib.parse import urljoin
from content_data import BLOG_POSTS, SITE_URL

ROOT = Path(__file__).resolve().parent.parent
NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
errors = []


def norm(text: str) -> str:
    return " ".join(re.sub(r"[^\w]+", " ", text.casefold()).split())


class SEOPage(HTMLParser):
    def __init__(self, path: Path):
        super().__init__(convert_charrefs=True)
        self.path = path
        self.lang = ""
        self.title_parts = []
        self.in_title = False
        self.description = ""
        self.robots = ""
        self.canonicals = []
        self.alternates = []
        self.scripts = []
        self.body_text = []
        self.journal_links = []
        self.in_template = False
        self.in_body = False
        self.in_style = False
        self.curr_script = None
        self.feed(path.read_text(encoding="utf-8"))

    @property
    def title(self) -> str:
        return "".join(self.title_parts).strip()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "template":
            self.in_template = True
        elif tag == "a" and "journal-story" in a.get("class", "").split() and not self.in_template:
            self.journal_links.append(a["href"])
        elif tag == "html":
            self.lang = a.get("lang", "")
        elif tag == "title":
            self.in_title = True
        elif tag == "body":
            self.in_body = True
        elif tag == "style":
            self.in_style = True
        elif tag == "meta":
            if a.get("name") == "description":
                self.description = a.get("content", "").strip()
            elif a.get("name") == "robots":
                self.robots = a.get("content", "").strip()
        elif tag == "link":
            if a.get("rel") == "canonical":
                self.canonicals.append(a.get("href"))
            elif a.get("rel") == "alternate" and a.get("hreflang"):
                self.alternates.append((a["hreflang"], a.get("href")))
        elif tag == "script":
            self.curr_script = [] if a.get("type") == "application/ld+json" else False

    def handle_endtag(self, tag):
        if tag == "template":
            self.in_template = False
        elif tag == "title":
            self.in_title = False
        elif tag == "body":
            self.in_body = False
        elif tag == "style":
            self.in_style = False
        elif tag == "script":
            if isinstance(self.curr_script, list):
                try:
                    self.scripts.append(json.loads("".join(self.curr_script)))
                except ValueError as exc:
                    errors.append(f"{self.path.relative_to(ROOT)}: invalid JSON-LD ({exc})")
            self.curr_script = None

    def handle_data(self, data):
        if self.in_title:
            self.title_parts.append(data)
        if isinstance(self.curr_script, list):
            self.curr_script.append(data)
        elif self.curr_script is None and self.in_body and not self.in_style:
            self.body_text.append(data)


def walk_graph(data):
    if isinstance(data, list):
        for n in data:
            yield from walk_graph(n)
    elif isinstance(data, dict):
        yield data
        yield from walk_graph(data.get("@graph", []))


pages = {}
titles_seen = {}
descs_seen = {}
faq_schemas = 0
journal_articles = []

for path in sorted(ROOT.rglob("index.html")):
    if ".git" in path.parts:
        continue
    page = SEOPage(path)
    rel = path.relative_to(ROOT)

    if not page.title or len(page.title) > 65:
        errors.append(f"{rel}: title missing or >65 chars ({len(page.title)}): '{page.title}'")
    if not page.description or len(page.description) > 160:
        errors.append(f"{rel}: meta description missing or >160 chars ({len(page.description)})")

    if page.title in titles_seen:
        errors.append(f"{rel}: duplicate title with {titles_seen[page.title]}")
    titles_seen[page.title] = rel

    if page.description in descs_seen:
        errors.append(f"{rel}: duplicate description with {descs_seen[page.description]}")
    descs_seen[page.description] = rel

    if "noindex" in page.robots:
        continue

    expected = SITE_URL if path.parent == ROOT else f"{SITE_URL}{path.parent.relative_to(ROOT).as_posix()}/"
    if page.canonicals != [expected]:
        errors.append(f"{rel}: expected canonical [{expected}], got {page.canonicals}")
        continue
    pages[expected] = page

    if ("ro", expected) not in page.alternates or ("x-default", expected) not in page.alternates:
        errors.append(f"{rel}: missing self/x-default hreflang")

    if page.journal_links:
        visible = [urljoin(expected, link) for link in page.journal_links]
        journal_articles.extend(visible)
        lists = [n for data in page.scripts for n in walk_graph(data) if n.get("@type") == "ItemList"]
        if len(lists) != 1 or [item.get("url") for item in lists[0]["itemListElement"]] != visible:
            errors.append(f"{rel}: archive links differ from ItemList")

    visible_norm = norm(" ".join(page.body_text))
    if not page.scripts:
        errors.append(f"{rel}: missing JSON-LD script")
    for s in page.scripts:
        for node in walk_graph(s):
            if node.get("@type") == "WebPage" and node.get("url") != expected:
                errors.append(f"{rel}: WebPage URL differs from canonical")
            if node.get("@type") == "FAQPage":
                faq_schemas += 1
                for q_obj in node.get("mainEntity", []):
                    q_txt = norm(q_obj.get("name", ""))
                    a_txt = norm(q_obj.get("acceptedAnswer", {}).get("text", ""))
                    if not q_txt or q_txt not in visible_norm:
                        errors.append(f"{rel}: FAQ question not visible in HTML: {q_obj.get('name')}")
                    if not a_txt or a_txt not in visible_norm:
                        errors.append(f"{rel}: FAQ answer not visible in HTML: {q_obj.get('name')}")

# Filter-only cards are inert. Each article must also be reachable once via ordinary pagination.
if Counter(journal_articles) != Counter(f"{SITE_URL}blog/{p['slug']}/" for p in BLOG_POSTS):
    errors.append("The static journal pages must list each article exactly once")

xml = ET.parse(ROOT / "sitemap.xml")
entries = xml.findall("s:url", NS)
sitemap_urls = [e.find("s:loc", NS).text for e in entries]
for entry, url in zip(entries, sitemap_urls):
    alternates = {(link.get("hreflang"), link.get("href")) for link in entry.findall("x:link", NS)
                  if link.get("rel") == "alternate"}
    if not {("ro", url), ("x-default", url)} <= alternates:
        errors.append(f"Sitemap entry missing self/x-default hreflang: {url}")

for u, cnt in Counter(sitemap_urls).items():
    if cnt != 1:
        errors.append(f"Duplicate URL in sitemap.xml: {u}")
    if u not in pages:
        errors.append(f"Sitemap URL not an indexable canonical page: {u}")

for u in set(pages.keys()) - set(sitemap_urls):
    errors.append(f"Indexable page missing from sitemap.xml: {u}")

for fname in ("robots.txt", "llms.txt", "llms-full.txt", "feed.xml", "site.webmanifest"):
    if not (ROOT / fname).exists() or (ROOT / fname).stat().st_size == 0:
        errors.append(f"Missing or empty discovery file: {fname}")

if errors:
    print("FAILED check-seo:\n" + "\n".join(errors))
    raise SystemExit(1)

print(f"PASS check-seo: {len(pages)} indexable canonical pages, 1:1 sitemap.xml, {faq_schemas} verified 1:1 FAQPage JSON-LD schemas.")
