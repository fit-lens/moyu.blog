# -*- coding: utf-8 -*-
"""Local visual QA captures (not part of the published site)."""
from pathlib import Path
from playwright.sync_api import sync_playwright

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
ROOT = Path(__file__).resolve().parent.parent
SHOTS = ROOT / "shots"
SHOTS.mkdir(exist_ok=True)
BASE = "http://127.0.0.1:8088/"

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=EDGE, headless=True, args=["--no-first-run"])
    errors = []

    def new_page(width=1440, height=1000):
        page = browser.new_page(viewport={"width": width, "height": height}, device_scale_factor=1)
        page.on("pageerror", lambda exc: errors.append(f"PAGEERROR: {exc}"))
        page.on("console", lambda msg: errors.append(f"CONSOLE {msg.type}: {msg.text}") if msg.type == "error" else None)
        page.on("requestfailed", lambda req: errors.append(f"REQFAIL: {req.url} {req.failure}"))
        return page

    # desktop hero shots
    for theme in ("tech", "ink", "pure"):
        page = new_page()
        page.goto(BASE + "?theme=" + theme, wait_until="networkidle")
        page.wait_for_timeout(1400)
        page.screenshot(path=str(SHOTS / f"v2-hero-{theme}.png"))
        page.close()

    # section shots
    for theme in ("tech", "ink", "pure"):
        page = new_page()
        page.goto(BASE + "?theme=" + theme, wait_until="networkidle")
        page.wait_for_timeout(800)
        for section in ("writing", "about", "now"):
            loc = page.locator("#" + section)
            loc.scroll_into_view_if_needed()
            page.wait_for_timeout(900)
            loc.screenshot(path=str(SHOTS / f"v2-{section}-{theme}.png"))
        page.close()

    # article shots
    for theme in ("tech", "ink", "pure"):
        page = new_page()
        page.goto(BASE + "posts/css-themes.html?theme=" + theme, wait_until="networkidle")
        page.wait_for_timeout(1000)
        page.screenshot(path=str(SHOTS / f"v2-article-{theme}.png"))
        if theme == "tech":
            page.locator(".prose").screenshot(path=str(SHOTS / "v2-article-prose.png"))
        page.close()

    # mobile shots
    for theme in ("tech", "ink", "pure"):
        page = new_page(390, 844)
        page.goto(BASE + "?theme=" + theme, wait_until="networkidle")
        page.wait_for_timeout(1200)
        page.screenshot(path=str(SHOTS / f"v2-mobile-{theme}.png"), full_page=False)
        if theme == "tech":
            page.screenshot(path=str(SHOTS / "v2-mobile-tech-full.png"), full_page=True)
        page.close()

    browser.close()

    print("errors:", len(errors))
    for item in errors[:40]:
        print(item)
