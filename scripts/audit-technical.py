"""Check responsive images, decorative crops, script loading and metadata."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]


class Check(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.viewport = self.deferred = self.lang = False
        self.high = []
        self.heroes = set()
        self.consent = set()
        self.canonicals = 0
        self.noindex = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        # Third-party frames must be created only after the visitor opts in.
        assert tag not in {"iframe", "embed", "object"}, (self.path, tag)
        self.consent.update(name for name in a if name.startswith(("data-cookie-", "data-stats-")))
        resource = tag in {"script", "img", "video", "audio", "source", "track"}
        resource |= tag == "link" and a.get("rel") not in {"canonical", "alternate"}
        if resource:
            for field in ("href", "src", "srcset", "poster"):
                assert "//" not in a.get(field, ""), (self.path, tag, field)

        if tag == 'html':
            self.lang = a.get('lang') == 'ro'
        if tag == 'meta' and a.get('name') == 'viewport':
            self.viewport = 'width=device-width' in a['content']
        if tag == "meta" and a.get("name") == "robots" and "noindex" in a.get("content", ""):
            self.noindex = True
        if tag == 'link' and a.get('rel') == 'canonical':
            self.canonicals += 1
        if tag == 'script' and a.get('src', '').split('?')[0].endswith('assets/site.js'):
            self.deferred = 'defer' in a
        if tag == 'img' and a.get('aria-hidden') == 'true':
            assert a.get('alt') == '' and a.get('fetchpriority') != 'high', self.path
        if tag == 'img' and a.get('fetchpriority') == 'high':
            self.high.append(a['src'])
            assert a.get('loading') != 'lazy', self.path
        if tag == 'source' and 'hero-plaster-' in a.get('srcset', ''):
            self.heroes.add(a.get('media'))
        for candidate in a.get('srcset', '').split(','):
            if not candidate.strip():
                continue
            url = urlparse(candidate.split()[0])
            if not url.netloc:
                target = (ROOT if url.path.startswith('/') else self.path.parent) / url.path.lstrip('/')
                assert target.is_file(), (self.path, target)


pages = list(ROOT.rglob('*.html'))
for path in pages:
    check = Check(path)
    check.feed(path.read_text(encoding='utf-8'))
    assert {"data-cookie-dialog", "data-cookie-allow", "data-cookie-deny",
            "data-cookie-settings", "data-cookie-open"} <= check.consent, path
    assert {"data-stats-allow", "data-stats-deny", "data-stats-open", "data-stats-map"} <= check.consent, path
    assert check.viewport and check.lang and check.deferred, path
    if path == ROOT / 'index.html':
        assert check.heroes == {'(max-width: 740px)', '(min-width: 741px)'}, path
        assert len(check.high) == 2 and all('hero-plaster-' in s for s in check.high), path
    else:
        assert len(check.high) <= 1, (path, check.high)
    if not check.noindex:
        assert check.canonicals == 1, path
print(f'PASS technical audit: {len(pages)} pages')
