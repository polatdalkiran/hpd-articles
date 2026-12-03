#!/usr/bin/env python3
"""Browse official institutional staff/team pages with Playwright (system Chrome).

- One page load per URL; no crawling beyond the seed list.
- Honors robots.txt for each host (skips disallowed URLs).
- Keeps only e-mail addresses printed on the page or in mailto: links.
- Records the page title and the URL for every address.

Usage: python3 -X utf8 scripts/browse_institutions.py --seeds scripts/institution_seeds.json --out research/contacts/institutions.json
"""
import argparse, json, re, time, urllib.robotparser, urllib.parse, os
from datetime import date
from playwright.sync_api import sync_playwright

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
UA = "Mozilla/5.0 (research-contact-finder; academic literature scan)"
JUNK = ("example.", "sentry", ".png", ".jpg", "@2x")

def allowed(url):
    p = urllib.parse.urlparse(url)
    rp = urllib.robotparser.RobotFileParser()
    rp.set_url(f"{p.scheme}://{p.netloc}/robots.txt")
    try:
        rp.read()
        return rp.can_fetch(UA, url)
    except Exception:
        return True  # no robots.txt reachable: treat as allowed, single page only

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    seeds = json.load(open(a.seeds, encoding="utf-8"))
    results, log = [], []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        ctx = browser.new_context(user_agent=UA, locale="en-US")
        page = ctx.new_page()
        for s in seeds:
            url = s["url"]
            if not allowed(url):
                log.append({"url": url, "status": "disallowed-by-robots"}); continue
            try:
                page.goto(url, wait_until="domcontentloaded", timeout=45000)
                page.wait_for_timeout(1500)
                title = page.title()
                text = page.inner_text("body")
                hrefs = page.eval_on_selector_all("a[href^='mailto:']", "els => els.map(e => e.getAttribute('href'))")
                found = set()
                for m in EMAIL_RE.findall(text + " " + " ".join(hrefs)):
                    if any(j in m.lower() for j in JUNK): continue
                    found.add(m.lower().replace("mailto:", ""))
                log.append({"url": url, "status": "ok", "title": title[:120], "emails_found": len(found)})
                for em in sorted(found):
                    results.append({"email": em, "organization": s["org"], "country": s["country"],
                                    "category": s["category"], "page_title": title[:120],
                                    "source": url, "collected": date.today().isoformat()})
            except Exception as e:
                log.append({"url": url, "status": "error", "error": str(e)[:160]})
            time.sleep(2)
        browser.close()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump({"generated": date.today().isoformat(), "log": log, "contacts": results},
              open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    ok = sum(1 for l in log if l["status"] == "ok")
    print(f"pages ok {ok}/{len(log)}; addresses {len(results)}")

if __name__ == "__main__":
    main()
