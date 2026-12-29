"""Optional design task. Regenerate the checked-in cards with Playwright and Chrome."""
from pathlib import Path
from tempfile import TemporaryDirectory
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = (ROOT / 'scripts/social-card.html.in').read_text(encoding='utf-8')
CARDS = {
    'jurnal': ('Jurnalul', 'atelierului', 'Sprâncene, gene și cursuri'),
    'atelier': ('Atelierul de', 'Sprâncene', 'Stilizare și cursuri în Pitești'),
}

def render():
    with TemporaryDirectory() as temp, sync_playwright() as pw:
        browser = pw.chromium.launch(channel='chrome', headless=True, args=['--disable-gpu'])
        page = browser.new_page(viewport={'width': 1200, 'height': 630}, reduced_motion='reduce')
        preview = Path(temp) / 'preview.html'
        for slug, (first, second, subtitle) in CARDS.items():
            html = TEMPLATE.replace('{{first}}', first).replace('{{second}}', second).replace('{{subtitle}}', subtitle)
            preview.write_text(html.replace('<head>', f'<head><base href="{ROOT.as_uri()}/">'), encoding='utf-8')
            page.goto(preview.as_uri(), wait_until='load')
            page.evaluate("document.fonts.ready")
            fonts = page.evaluate("Array.from(document.fonts).filter(f=>f.status==='loaded').map(f=>f.family)")
            assert {'Adela Display', 'Playfair Display', 'Plus Jakarta Sans'}.issubset(fonts), fonts
            assert page.evaluate("""async () => {
                const picture = new Image()
                picture.src = new URL('assets/images/hero-plaster-desktop-1600w.webp', document.baseURI)
                await picture.decode()
                return picture.naturalWidth === 1600
            }""")
            assert page.evaluate("document.images[0].naturalWidth > 0")
            assert page.evaluate("document.querySelector('.headline em').offsetHeight < 130")
            assert page.evaluate("document.querySelector('.headline').offsetHeight < 220")
            print(slug, '1200 x 630')
            page.screenshot(path=str(ROOT / f'assets/brand/adela-{slug}-v2.jpg'), type='jpeg', quality=95)
        browser.close()

if __name__ == '__main__':
    render()
