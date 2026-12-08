# -*- coding: utf-8 -*-
"""Programmatic QA for the built site (layout, links, interactions)."""
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import sync_playwright

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
ROOT = Path(__file__).resolve().parent.parent
BASE = "http://127.0.0.1:8088/"
problems = []


def check(cond, message):
    if not cond:
        problems.append(message)


with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=EDGE, headless=True, args=["--no-first-run"])

    # --- overflow across breakpoints & themes ---
    for width, height in [(1440, 1000), (1024, 900), (768, 900), (390, 844), (320, 720)]:
        for theme in ("tech", "ink", "pure"):
            page = browser.new_page(viewport={"width": width, "height": height})
            page.goto(BASE + "?theme=" + theme, wait_until="networkidle")
            page.wait_for_timeout(300)
            data = page.evaluate(
                """() => ({
                    scrollW: document.documentElement.scrollWidth,
                    clientW: document.documentElement.clientWidth,
                    visibleArtifact: [...document.querySelectorAll('.artifact')]
                        .filter(el => getComputedStyle(el).display !== 'none').length,
                    title: document.querySelector('.hero-title').getBoundingClientRect().width,
                    cardW: document.querySelector('.post-card').getBoundingClientRect().width
                })"""
            )
            check(data["scrollW"] <= data["clientW"] + 1,
                  f"horizontal overflow at {width}px/{theme}: {data['scrollW']}>{data['clientW']}")
            check(data["visibleArtifact"] == 1,
                  f"artifact count {data['visibleArtifact']} at {width}px/{theme}")
            check(data["cardW"] > 200, f"card too narrow {data['cardW']} at {width}px/{theme}")
            page.close()

    # --- theme switching persists ---
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(BASE, wait_until="networkidle")
    page.click('[data-set-theme="ink"]')
    page.wait_for_timeout(400)
    check(page.evaluate("document.documentElement.dataset.theme") == "ink", "theme did not switch to ink")
    check(page.evaluate("localStorage.getItem('moyu-theme')") == "ink", "theme not persisted")
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(300)
    check(page.evaluate("document.documentElement.dataset.theme") == "ink", "theme not restored after reload")
    page.click('[data-set-theme="pure"]')
    page.wait_for_timeout(900)
    bg = page.evaluate("getComputedStyle(document.body).backgroundColor")
    check(bg.replace(" ", "").startswith("rgb(247,"), f"pure background wrong: {bg}")
    page.close()

    # --- filters & search ---
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(BASE, wait_until="networkidle")
    page.click('[data-filter="tech"]')
    page.wait_for_timeout(300)
    visible = page.evaluate("document.querySelectorAll('.post-card:not(.is-hidden)').length")
    check(visible == 2, f"tech filter shows {visible} cards")
    page.fill('#post-search', "留白")
    page.wait_for_timeout(300)
    visible = page.evaluate("document.querySelectorAll('.post-card:not(.is-hidden)').length")
    check(visible == 0, "search+filter should be empty")
    page.click('[data-filter="all"]')
    page.wait_for_timeout(300)
    visible = page.evaluate("document.querySelectorAll('.post-card:not(.is-hidden)').length")
    check(visible == 1, f"search should match 1 card, got {visible}")
    page.fill('#post-search', "zzzz")
    page.wait_for_timeout(300)
    empty_visible = page.evaluate("!document.getElementById('empty-state').hidden")
    check(empty_visible, "empty state not shown")
    page.close()

    # --- mobile menu ---
    page = browser.new_page(viewport={"width": 390, "height": 844})
    page.goto(BASE, wait_until="networkidle")
    page.click('.menu-btn')
    page.wait_for_timeout(400)
    nav_visible = page.evaluate("getComputedStyle(document.getElementById('site-nav')).visibility")
    check(nav_visible == "visible", f"mobile nav not visible: {nav_visible}")
    page.click('.menu-btn')
    page.wait_for_timeout(400)
    nav_visible = page.evaluate("getComputedStyle(document.getElementById('site-nav')).visibility")
    check(nav_visible == "hidden", "mobile nav did not close")
    page.close()

    # --- article page: TOC, progress, code copy ---
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(BASE + "posts/css-themes.html", wait_until="networkidle")
    page.wait_for_timeout(400)
    toc = page.evaluate("document.querySelectorAll('.toc a').length")
    check(toc >= 4, f"TOC entries {toc}")
    code_buttons = page.evaluate("document.querySelectorAll('.copy-code').length")
    check(code_buttons >= 4, f"copy buttons {code_buttons}")
    page.evaluate("window.scrollTo(0, 1600)")
    page.wait_for_timeout(400)
    scale = page.evaluate("getComputedStyle(document.querySelector('.read-progress')).transform")
    check(scale not in ("none", "matrix(0, 0, 0, 1, 0, 0)"), f"progress not updating: {scale}")
    page.close()

    # --- link crawl ---
    pages = ["index.html"] + [f"posts/{f.name}" for f in sorted((ROOT / "posts").glob("*.html"))]
    seen = set()
    for rel in pages:
        page = browser.new_page(viewport={"width": 1280, "height": 900})
        page.goto(BASE + rel, wait_until="networkidle")
        hrefs = page.evaluate(
            """() => [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href'))"""
        )
        for href in hrefs:
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path = urlparse(href).path
            if not path or path.endswith("/"):
                path = (path or "/") + "index.html"
            if path.startswith("/"):
                full = ROOT / path.lstrip("/")
            else:
                full = (ROOT / rel).parent / path
            key = str(full.resolve())
            if key in seen:
                continue
            seen.add(key)
            check(Path(full).exists(), f"broken link {href} in {rel}")
        page.close()

    browser.close()

print(f"checked {len(seen)} local link targets")
if problems:
    print("PROBLEMS:")
    for item in problems:
        print(" -", item)
    sys.exit(1)
print("ALL CHECKS PASSED")
