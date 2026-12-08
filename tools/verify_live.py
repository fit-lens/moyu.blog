# -*- coding: utf-8 -*-
"""End-to-end verification against the live GitHub Pages site."""
from pathlib import Path

from playwright.sync_api import sync_playwright

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
BASE = "https://fit-lens.github.io/moyu.blog/"
SHOTS = Path(__file__).resolve().parent.parent / "shots"
SHOTS.mkdir(exist_ok=True)
problems = []
pages_to_check = ["", "posts/code-mountain.html", "posts/whitespace.html", "posts/css-themes.html",
                  "posts/delete-code.html", "posts/garden-design.html", "posts/reading-2026.html"]


def check(cond, msg):
    if not cond:
        problems.append(msg)


with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=EDGE, headless=True, args=["--no-first-run"])
    for width, height, label in [(1440, 1000, "desktop"), (390, 844, "mobile")]:
        for theme in ("tech", "ink", "pure"):
            page = browser.new_page(viewport={"width": width, "height": height})
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("requestfailed", lambda r: errors.append("REQFAIL " + r.url))
            page.goto(BASE + "?theme=" + theme, wait_until="networkidle", timeout=60000)
            page.wait_for_timeout(800)
            data = page.evaluate(
                """() => ({
                    theme: document.documentElement.dataset.theme,
                    overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
                    cards: document.querySelectorAll('.post-card').length,
                    artifacts: [...document.querySelectorAll('.artifact')].filter(el => getComputedStyle(el).display !== 'none').length,
                    title: document.querySelector('.hero-title').innerText.replace(/\\s+/g, ''),
                    cssOk: getComputedStyle(document.body).backgroundColor
                })"""
            )
            check(data["theme"] == theme, f"{label}/{theme}: theme attr {data['theme']}")
            check(data["overflow"] <= 1, f"{label}/{theme}: overflow {data['overflow']}px")
            check(data["cards"] == 6, f"{label}/{theme}: cards {data['cards']}")
            check(data["artifacts"] == 1, f"{label}/{theme}: artifacts {data['artifacts']}")
            check("在代码与" in data["title"], f"{label}/{theme}: hero title {data['title']}")
            check(not errors, f"{label}/{theme}: errors {errors}")
            if label == "desktop":
                page.screenshot(path=str(SHOTS / f"live-home-{theme}.png"))
            page.close()

    # every article loads from the live site
    for rel in pages_to_check:
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("requestfailed", lambda r: errors.append("REQFAIL " + r.url))
        resp = page.goto(BASE + rel, wait_until="networkidle", timeout=60000)
        check(resp.status == 200, f"{rel}: HTTP {resp.status}")
        check(not errors, f"{rel}: errors {errors}")
        if rel:
            check(page.locator("h1.article-title").count() == 1, f"{rel}: missing title")
            check(page.locator(".prose p").count() >= 5, f"{rel}: body too short")
        page.close()

    # interaction smoke test on live site
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(BASE, wait_until="networkidle")
    page.click('[data-set-theme="ink"]')
    page.wait_for_timeout(500)
    check(page.evaluate("document.documentElement.dataset.theme") == "ink", "live: theme switch failed")
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(400)
    check(page.evaluate("document.documentElement.dataset.theme") == "ink", "live: theme not persisted")
    page.fill('#post-search', "留白")
    page.wait_for_timeout(400)
    shown = page.evaluate("document.querySelectorAll('.post-card:not(.is-hidden)').length")
    check(shown == 1, f"live: search results {shown}")
    page.click('[data-set-theme="tech"]')
    page.wait_for_timeout(400)
    page.screenshot(path=str(SHOTS / "live-home-scrolled.png"))
    page.close()

    # article TOC + progress on live
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(BASE + "posts/css-themes.html", wait_until="networkidle")
    page.evaluate("window.scrollTo(0, 1400)")
    page.wait_for_timeout(500)
    scale = page.evaluate("getComputedStyle(document.querySelector('.read-progress')).transform")
    check(scale not in ("none", "matrix(0, 0, 0, 1, 0, 0)"), f"live: progress {scale}")
    page.screenshot(path=str(SHOTS / "live-article.png"))
    page.close()
    browser.close()

if problems:
    print("PROBLEMS:")
    for item in problems:
        print(" -", item)
    raise SystemExit(1)
print("LIVE SITE OK:", BASE)
