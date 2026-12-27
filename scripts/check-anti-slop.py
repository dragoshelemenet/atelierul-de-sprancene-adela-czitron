#!/usr/bin/env python3
"""Audit visible prose & JSON-LD against WSOD Anti-AI-Slop rules (0 em-dash, 0 en-dash, 0 ';', 0 fake reviews, 0 stock AI tells)."""
from html.parser import HTMLParser
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
errors = []

FORBIDDEN_CHARS = [
    ("—", "em-dash (—)"),
    ("–", "en-dash (–)"),
    (";", "semicolon (;)"),
    ("✨", "sparkle emoji (✨)"),
]

FORBIDDEN_PHRASES = [
    "maria t.",
    "elena r.",
    "într-o lume",
    "intr-o lume",
    "călătorie în lumea",
    "soluții personalizate",
    "experiență transformatoare",
    "descoperă magia",
    "profesionalism desăvârșit",
    "sinergie",
]


class ProseExtractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.chunks = []
        self.meta_texts = []
        self.json_lds = []
        self.curr_ld = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta" and a.get("name") == "description":
            self.meta_texts.append(a.get("content", ""))
        if tag == "script":
            if a.get("type") == "application/ld+json":
                self.curr_ld = []
            else:
                self.skip += 1
        elif tag == "style":
            self.skip += 1

    def handle_endtag(self, tag):
        if tag == "script":
            if self.curr_ld is not None:
                self.json_lds.append("".join(self.curr_ld))
                self.curr_ld = None
            elif self.skip > 0:
                self.skip -= 1
        elif tag == "style" and self.skip > 0:
            self.skip -= 1

    def handle_data(self, data):
        if self.curr_ld is not None:
            self.curr_ld.append(data)
        elif self.skip == 0:
            self.chunks.append(data)


def check_text_block(label: str, text: str):
    for ch, name in FORBIDDEN_CHARS:
        if ch in text:
            idx = text.index(ch)
            snippet = text[max(0, idx - 30) : idx + 30].replace("\n", " ")
            errors.append(f"{label}: forbidden {name} near '...{snippet}...'")
    lower = text.casefold()
    for phrase in FORBIDDEN_PHRASES:
        if phrase in lower:
            errors.append(f"{label}: forbidden AI-slop/placeholder phrase '{phrase}'")


for path in sorted(ROOT.rglob("*.html")):
    if ".git" in path.parts:
        continue
    rel = str(path.relative_to(ROOT))
    ex = ProseExtractor()
    ex.feed(path.read_text(encoding="utf-8"))
    check_text_block(f"{rel} (visible DOM)", " ".join(ex.chunks))
    check_text_block(f"{rel} (meta description)", " ".join(ex.meta_texts))
    for ld_raw in ex.json_lds:
        obj = json.loads(ld_raw)
        # Walk all string values inside JSON-LD (excluding URLs)
        def walk_strings(v):
            if isinstance(v, str):
                if not v.startswith("http"):
                    check_text_block(f"{rel} (JSON-LD)", v)
            elif isinstance(v, list):
                for x in v:
                    walk_strings(x)
            elif isinstance(v, dict):
                for x in v.values():
                    walk_strings(x)
        walk_strings(obj)

for md_file in ("llms.txt", "llms-full.txt"):
    txt = (ROOT / md_file).read_text(encoding="utf-8")
    for line in txt.splitlines():
        if "http://" not in line and "https://" not in line:
            check_text_block(md_file, line)

if errors:
    print("FAILED check-anti-slop:\n" + "\n".join(errors))
    raise SystemExit(1)

print("PASS check-anti-slop: 0 em-dashes, 0 en-dashes, 0 semicolons in prose, 0 fake reviews, 0 AI-slop tells across all HTML, JSON-LD, and llms.txt files.")
