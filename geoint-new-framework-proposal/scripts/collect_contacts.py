#!/usr/bin/env python3
"""Collect official contact addresses for promoting the GEOINT article.

Only addresses that appear verbatim on an official/institutional page fetched
by this script are exported. Each record keeps its source URL. Personal
(non-role) addresses are flagged so they are not used for bulk mailing.

Usage:
  python3 -X utf8 scripts/collect_contacts.py --seeds scripts/contact_seeds.json \
      --out research/contacts/contacts.json
"""
import argparse, json, re, sys, time, urllib.request, urllib.error
from datetime import date
from html import unescape

UA = "Mozilla/5.0 (compatible; research-contact-collector/1.0; academic-outreach)"
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
ROLE_PREFIXES = ("info", "contact", "press", "media", "mediarelations", "medialist", "public",
                 "publicaffairs", "publicrelease", "office", "webmaster", "communications",
                 "outreach", "general", "enquiries", "inquiries", "feedback", "help", "support",
                 "pao", "news", "events", "library", "academia", "industryengagement", "foia",
                 "foianga", "ig", "recruitment", "aerohelp", "clearinghouse", "doenews")
JUNK = ("example.", "domain.", "email@", "your@", ".png", ".jpg", "sentry", "@2x")

def fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        ctype = r.headers.get("Content-Type", "")
        raw = r.read(3_000_000)
    return raw.decode("utf-8", "replace"), ctype

def classify(email):
    local, _, domain = email.lower().partition("@")
    base = local.split("+")[0]
    if base in ROLE_PREFIXES or base.split(".")[0] in ROLE_PREFIXES:
        kind = "role"
    else:
        kind = "personal-or-unknown"
    return kind

def tier(domain):
    d = domain.lower()
    if d.endswith(".mil") or d.endswith("nato.int") or d.endswith("nato.intraweb"):
        return "military-or-nato"
    if d.endswith(".gov") or ".gov." in d or d.endswith(".gov.uk") or d.endswith(".gc.ca"):
        return "government"
    if d.endswith(".edu") or ".edu." in d or d.endswith(".ac.uk") or d.endswith(".edu.tr") or d.endswith(".ac.jp") or d.endswith(".edu.cn") or d.endswith(".ac.cn") or d.endswith(".edu.au") or d.endswith(".ac.kr") or d.endswith(".edu.sg"):
        return "academic"
    if d.endswith(".int") or d.endswith(".org"):
        return "intl-or-standards-body"
    return "other"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--delay", type=float, default=1.5)
    args = ap.parse_args()
    with open(args.seeds, encoding="utf-8") as f:
        seeds = json.load(f)

    records, log = {}, []
    for seed in seeds:
        url = seed["url"]
        try:
            text, ctype = fetch(url)
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError) as e:
            log.append({"url": url, "org": seed["org"], "status": "fetch-failed", "error": str(e)[:200]})
            time.sleep(args.delay)
            continue
        text = unescape(text)
        found = set()
        for m in EMAIL_RE.findall(text):
            low = m.lower()
            if any(j in low for j in JUNK):
                continue
            found.add(low)
        log.append({"url": url, "org": seed["org"], "status": "ok", "emails_found": len(found)})
        for em in sorted(found):
            domain = em.split("@", 1)[1]
            key = em
            rec = records.setdefault(key, {
                "email": em,
                "organization": seed["org"],
                "category": seed["category"],
                "country": seed.get("country", ""),
                "tier": tier(domain),
                "kind": classify(em),
                "sources": [],
                "collected": date.today().isoformat(),
            })
            if url not in rec["sources"]:
                rec["sources"].append(url)
        time.sleep(args.delay)

    out = {"generated": date.today().isoformat(), "fetch_log": log,
           "contacts": sorted(records.values(), key=lambda r: (r["category"], r["organization"], r["email"]))}
    import os
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    ok = sum(1 for l in log if l["status"] == "ok")
    print(f"pages ok: {ok}/{len(log)}; unique addresses: {len(records)}")

if __name__ == "__main__":
    sys.exit(main())
