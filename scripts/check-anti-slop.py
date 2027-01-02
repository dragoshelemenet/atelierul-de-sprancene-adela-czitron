#!/usr/bin/env python3
"""Audit visible prose, JSON-LD, discovery markdown, and docs against WSOD Anti-AI-Slop rules."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re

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
    "nu doar",
    "pas cu pas",
    "în concluzie",
    "in concluzie",
    "descoperă",
    "descopera",
    "ghid complet",
    "de asemenea",
    "crucial",
    "esențial",
    "esential",
    "esențiale",
    "esentiale",
]

FORBIDDEN_PATTERNS = [
    (re.compile(rf"\b{re.escape(phrase)}\b", re.IGNORECASE), phrase)
    for phrase in FORBIDDEN_PHRASES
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
        elif tag in ("style", "template"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag == "script":
            if self.curr_ld is not None:
                self.json_lds.append("".join(self.curr_ld))
                self.curr_ld = None
            elif self.skip > 0:
                self.skip -= 1
        elif tag in ("style", "template") and self.skip > 0:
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
    for pattern, phrase in FORBIDDEN_PATTERNS:
        if pattern.search(text):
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

for md_file in ("llms.txt", "llms-full.txt", "llm-content.md", "llm-sitemap.md", "docs/linkedin-pulse-articole-adela-czitron.md"):
    md_path = ROOT / md_file
    if not md_path.exists():
        continue
    txt = md_path.read_text(encoding="utf-8")
    for line_no, line in enumerate(txt.splitlines(), 1):
        # Skip raw URL-only lines (allow URLs inside prose lines by stripping them before punctuation checks)
        cleaned = re.sub(r"https?://\S+", "", line)
        check_text_block(f"{md_file}:{line_no}", cleaned)

if errors:
    print("FAILED check-anti-slop:\n" + "\n".join(errors))
    raise SystemExit(1)

print("PASS check-anti-slop: 0 em-dashes, 0 en-dashes, 0 semicolons in prose, 0 fake reviews, 0 AI-slop tells across all HTML, JSON-LD, llms/llm markdown, and docs.")
