"""Render the three static link cards from the built site's hero with Playwright."""
from pathlib import Path
from shutil import which
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CARD_CSS = """
.hero-grid { height: 630px; padding: 0 64px; grid-template-columns: 570px 1fr; }
.brand { text-decoration: none; font-size: 34px; gap: 16px; }
.brand img { width: 58px; }
.hero h1 { font-size: 63px; margin: 40px 0; }
.eyebrow { font-size: 21px; letter-spacing: .05em; margin: 0; }
.hero-art { width: 518px; }
.home .brand { font-size: 74px; }
.home .brand img { width: 96px; }
.home h1 { font-size: 41px; line-height: 1.3; }
"""

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=which("chromium"))
    page = browser.new_page(viewport={"width": 1200, "height": 630}, color_scheme="dark")
    # Keep rendering offline and independent of the latest release.
    page.route("**/*", lambda route: route.abort())
    page.route("http://localhost/**", lambda route: route.fulfill(
        path=ROOT / urlsplit(route.request.url).path.lstrip("/")
    ))
    for name in ("en", "pl", "home"):
        lang = "pl" if name == "pl" else "en"
        page.goto(f"http://localhost/{lang}/index.html")
        page.add_style_tag(content=CARD_CSS)
        page.evaluate("""async (name) => {
          const hero = document.querySelector('.hero');
          const copy = hero.querySelector('.hero-copy');
          const title = copy.querySelector('h1');
          const label = copy.querySelector('.eyebrow');
          label.replaceChildren(label.textContent);
          copy.replaceChildren(document.querySelector('.brand'), title, label);
          document.body.replaceChildren(hero);
          if (name === 'home') {
            hero.classList.add('home');
            title.innerHTML = 'Android jukebox<br><span>Szafa grająca na Androida</span>';
            label.remove();
          }
          await Promise.all([...document.images].map(img => img.decode()));
          await document.fonts.ready;
        }""", name)
        page.screenshot(path=ROOT / "assets/img" / f"party-queue-{name}.jpg", quality=94)
    browser.close()
