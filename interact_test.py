#!/usr/bin/env python3
"""Interaction smoke test for the local replica."""
import json
from playwright.sync_api import sync_playwright

CHROME = "/w/hosts/3/u/6aba9c140aa47b8835743970/workspace/.pw-browsers/chromium-1255/chrome-linux64/chrome"
BASE = "http://127.0.0.1:8811"
res = {}

with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path=CHROME, headless=True, args=["--no-sandbox",
                                                                        "--autoplay-policy=no-user-gesture-required"])
    ctx = br.new_context(viewport={"width": 1440, "height": 1000})

    # 1 client-side navigation from the homepage
    p = ctx.new_page()
    p.goto(BASE + "/", wait_until="load")
    p.wait_for_timeout(1500)
    link = p.query_selector('a[href="/chapters/shaders"]') or p.query_selector('a[href^="/chapters/"]')
    href = link.get_attribute("href")
    link.click()
    p.wait_for_timeout(3500)
    res["nav_click"] = {"href": href, "url_after": p.url,
                        "h1": (p.query_selector("h1").inner_text()[:60] if p.query_selector("h1") else None)}
    p.close()

    # 2 sidebar table of contents jumps
    p = ctx.new_page()
    p.goto(BASE + "/chapters/shaders/", wait_until="load")
    p.wait_for_timeout(2000)
    before = p.evaluate("window.scrollY")
    toc = p.query_selector_all("nav a[href^='#'], aside a[href^='#'], a[href^='#']")
    clicked = None
    for a in toc[:6]:
        t = a.inner_text().strip()
        if t and len(t) < 40:
            a.click()
            p.wait_for_timeout(1200)
            clicked = t
            break
    res["toc_jump"] = {"anchor": clicked, "scroll_before": before,
                       "scroll_after": p.evaluate("window.scrollY")}
    p.close()

    # 3 glossary search filters entries
    p = ctx.new_page()
    p.goto(BASE + "/glossary/", wait_until="load")
    p.wait_for_timeout(1500)
    box = p.query_selector("input")
    before_rows = len(p.query_selector_all("li, article, dt, dd, tr"))
    if box:
        box.click()
        box.type("pixel", delay=40)
        p.wait_for_timeout(1200)
    res["glossary"] = {"has_input": bool(box), "rows_before": before_rows,
                       "rows_after": len(p.query_selector_all("li, article, dt, dd, tr")),
                       "visible_text_sample": p.inner_text("body")[:160]}
    p.screenshot(path="/w/hosts/3/u/6aba9c140aa47b8835743970/workspace/makingsoftware-replica/verify/glossary_search.png")
    p.close()

    # 4 course video actually plays locally
    p = ctx.new_page()
    p.goto(BASE + "/course/", wait_until="load")
    p.wait_for_timeout(1500)
    vids = p.query_selector_all("video")
    vinfo = []
    for v in vids[:2]:
        try:
            v.play()
        except Exception:
            pass
        p.wait_for_timeout(1800)
        vinfo.append({"src": v.get_attribute("src"), "readyState": v.evaluate("e=>e.readyState"),
                      "currentTime": v.evaluate("e=>e.currentTime")})
    res["videos"] = {"count": len(vids), "detail": vinfo}
    p.close()

    # 5 mobile layout
    m = ctx.new_page()
    m.set_viewport_size({"width": 390, "height": 844})
    m.goto(BASE + "/chapters/how-a-screen-works/", wait_until="load")
    m.wait_for_timeout(2000)
    m.screenshot(path="/w/hosts/3/u/6aba9c140aa47b8835743970/workspace/makingsoftware-replica/verify/mobile_chapter.png")
    res["mobile_title"] = m.title()
    m.close()
    br.close()

print(json.dumps(res, indent=1))
