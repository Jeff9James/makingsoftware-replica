#!/usr/bin/env python3
"""Load every route in the replica and report failed requests / console errors."""
import glob, json, os, re, sys
from playwright.sync_api import sync_playwright

CHROME = "/w/hosts/3/u/6aba9c140aa47b8835743970/workspace/.pw-browsers/chromium-1255/chrome-linux64/chrome"
BASE = "http://127.0.0.1:8811"
SHOTS = "/w/hosts/3/u/6aba9c140aa47b8835743970/workspace/makingsoftware-replica/verify"
os.makedirs(SHOTS, exist_ok=True)

routes = json.load(open("/w/hosts/3/u/6aba9c140aa47b8835743970/workspace/makingsoftware-replica/site/_data/routes.json"))
routes = ["/" if r["route"] == "/" else r["route"] + "/" for r in routes]

out = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path=CHROME, headless=True, args=["--no-sandbox"])
    ctx = br.new_context(viewport={"width": 1440, "height": 1000})
    for p in routes:
        page = ctx.new_page()
        bad, errs = [], []
        page.on("response", lambda r: bad.append((r.status, r.url)) if r.status >= 400 else None)
        page.on("console", lambda m: errs.append(m.text[:120]) if m.type == "error" else None)
        page.on("pageerror", lambda e: errs.append("PAGEERROR " + str(e)[:120]))
        try:
            page.goto(BASE + p, wait_until="load", timeout=45000)
            page.wait_for_timeout(1800)
            # content that React renders from the flight payload
            h1 = page.evaluate("()=>{const h=document.querySelector('main h1,h1');return h?h.innerText.slice(0,60):''}")
            words = page.evaluate("()=>document.body.innerText.split(/\\s+/).length")
        except Exception as e:
            errs.append("NAV " + str(e)[:100]); h1, words = "", 0
        name = p.strip("/").replace("/", "_") or "home"
        page.screenshot(path=os.path.join(SHOTS, name + ".png"))
        out[p] = {"h1": h1, "words_rendered": words, "http_errors": len(bad),
                  "console_errors": len(errs), "sample": bad[:3] + errs[:2]}
        page.close()
    br.close()

bad_pages = {k: v for k, v in out.items() if v["http_errors"] or v["console_errors"]}
print("routes checked:", len(out))
print("clean:", len(out) - len(bad_pages), "with issues:", len(bad_pages))
for k, v in bad_pages.items():
    print(" -", k, v["http_errors"], "http", v["console_errors"], "console", v["sample"][:2])
print("--- rendered words per route ---")
for k, v in out.items():
    print(f'{v["words_rendered"]:6d} {k:60s} {v["h1"][:40]}')
json.dump(out, open(os.path.join(SHOTS, "report.json"), "w"), indent=1)
