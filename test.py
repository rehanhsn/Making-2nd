"""Run with Playwright and Chromium installed."""
from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright

with sync_playwright() as runner:
    browser = runner.chromium.launch(executable_path=which("google-chrome") or which("chromium"))
    for width in (360, 1280):
        page = browser.new_page(viewport={"width": width, "height": 800})
        requests = []
        page.on("request", lambda request: requests.append(request.url))
        page.set_content(Path("index.html").read_text(encoding="utf-8"))
        assert page.is_disabled("#copy")
        assert page.is_disabled("#download")
        assert page.inner_text("#count") == "0 characters"
        page.click("#sample")
        assert "Seed Library" in page.inner_text("pre")
        page.fill("#goal", "<img src=x>")
        assert not page.locator("img").count()
        assert "<img src=x>" in page.inner_text("pre")
        page.fill("#next", "Plant 🌱\nएक बीज")
        brief = page.text_content("pre")
        assert brief.endswith("Plant 🌱\nएक बीज")
        assert page.inner_text("#count") == f"{len(brief)} characters"
        with page.expect_download(timeout=5000) as result:
            page.click("#download")
        download = result.value
        assert download.suggested_filename == "handoff.md"
        assert download.path().read_bytes() == brief.encode("utf-8")
        assert page.evaluate("document.body.scrollWidth <= innerWidth")
        page.evaluate("Object.defineProperty(navigator,'clipboard',{value:{writeText:t=>window.copied=t}})")
        page.click("#copy")
        assert page.evaluate("window.copied") == page.inner_text("pre")
        page.once("dialog", lambda dialog: dialog.accept())
        page.click("#clear")
        assert page.is_disabled("#copy")
        assert page.is_disabled("#download")
        assert page.inner_text("#count") == "0 characters"
        assert not requests
        page.close()
        print(width, "passed")
    browser.close()
