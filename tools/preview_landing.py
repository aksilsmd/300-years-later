"""Verify the built React site and capture private review frames (Playwright)."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import expect, sync_playwright

DIST = Path(__file__).resolve().parents[1] / "marketing/landing-react/dist"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("build/preview"))
    parser.add_argument("--chromium")
    args = parser.parse_args()
    if not (DIST / "index.html").exists():
        parser.error("Run npm run build in marketing/landing-react first")
    args.out.mkdir(parents=True, exist_ok=True)
    handler = partial(SimpleHTTPRequestHandler, directory=str(DIST))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(executable_path=args.chromium)
        try:
            for lang, width, height in [("fr", 1440, 900), ("en", 390, 844)]:
                page = browser.new_page(viewport=dict(width=width, height=height), reduced_motion="reduce")
                errors = []
                page.on("pageerror", lambda exc: errors.append(str(exc)))
                query = "?lang=en" if lang == "en" else ""
                page.goto(f"http://127.0.0.1:{server.server_port}/{query}")
                expect(page.locator("h1")).to_be_visible()
                expect(page.locator("html")).to_have_attribute("lang", lang)
                expect(page.locator('link[rel="canonical"]')).to_have_attribute(
                    "href", "https://aksilsmd.github.io/300-years-later/" + query)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                page.evaluate("document.fonts.ready")
                page.screenshot(path=args.out / f"afterloom-{lang}.png", animations="disabled")
                other = "en" if lang == "fr" else "fr"
                page.locator(".lang button", has_text=other.upper()).click()
                expect(page.locator("html")).to_have_attribute("lang", other)
                assert ("lang=en" in page.url) == (other == "en")
                page.reload()
                expect(page.locator(".lang button[aria-pressed=true]")).to_have_text(other.upper())
                assert not errors, errors
                page.close()
        finally:
            browser.close()
            server.shutdown()


if __name__ == "__main__":
    main()
