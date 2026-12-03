#!/usr/bin/env python3
"""Enrich top researchers with ORCID public records.

Only emails a researcher has chosen to make public in their ORCID record are kept.
Usage: python3 -X utf8 scripts/enrich_orcid.py --in research/contacts/researchers.json --top 150 --out research/contacts/researchers_enriched.json
"""
import argparse, json, re, time, urllib.request, urllib.error
from datetime import date

UA = "research-contact-finder/1.0 (academic literature scan)"

def orcid_id(url):
    m = re.search(r"(\d{4}-\d{4}-\d{4}-\d{3}[\dX])", url or "")
    return m.group(1) if m else None

def record(oid):
    req = urllib.request.Request(f"https://pub.orcid.org/v3.0/{oid}/record", headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8", "replace"))

def public_emails(rec):
    out = set()
    emails = (rec.get("person") or {}).get("emails") or {}
    for e in emails.get("email", []) or []:
        if e.get("email"): out.add(e["email"].lower())
    return sorted(out)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--top", type=int, default=150)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    data = json.load(open(a.inp, encoding="utf-8"))
    targets = [r for r in data["researchers"] if r.get("orcid")][: a.top]
    done, with_email, failed = 0, 0, 0
    for r in targets:
        oid = orcid_id(r["orcid"])
        try:
            rec = record(oid)
            emails = public_emails(rec)
            r["orcid_public_emails"] = emails
            r["email"] = emails[0] if emails else None
            r["email_status"] = "public-on-ORCID" if emails else "not public on ORCID"
            with_email += bool(emails)
        except Exception as e:
            failed += 1
            r["email_status"] = f"ORCID fetch failed: {str(e)[:80]}"
        done += 1
        time.sleep(0.25)
    data["enriched"] = {"generated": date.today().isoformat(), "attempted": done, "with_public_email": with_email, "failed": failed}
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"attempted {done}; public emails {with_email}; failed {failed}")

if __name__ == "__main__":
    main()
