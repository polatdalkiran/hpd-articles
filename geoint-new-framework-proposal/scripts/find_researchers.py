#!/usr/bin/env python3
"""Find researchers whose public work is close to the GEOINT article's context.

Sources (public, structured APIs only): arXiv, Zenodo, OpenAlex.
Output: research/contacts/researchers.json  (name, ORCID, institutions, matched works, relevance)
No e-mail addresses are inferred. An address is only recorded if it is present
on a page the operator fetched and passes --emails-from (optional).

Usage:
  python3 -X utf8 scripts/find_researchers.py --out research/contacts/researchers.json
"""
import argparse, json, re, time, urllib.parse, urllib.request, urllib.error, xml.etree.ElementTree as ET
from collections import defaultdict
from datetime import date

UA = "research-contact-finder/1.0 (academic literature scan)"
QUERIES = [
    "geospatial intelligence", "geointelligence", "GEOINT", "GeoAI",
    "counter-geospatial intelligence", "geospatial ontology vision language model",
    "geospatial-aware vision models", "geographic intelligence spatial intelligence",
    "target intelligence geospatial", "ontology geospatial intelligence",
    "predictive geospatial intelligence", "neuro-symbolic geospatial",
]
# Title/abstract must contain one of these to count as relevant (keeps noise low).
RELEVANT = re.compile(r"geoint|geospatial intelligence|geointelligence|geoai|geospatial.{0,30}(ontolog|intelligence|vision|language model)|counter.?geospatial|geographic intelligence|spatial intelligence|target intelligence|remote sensing.{0,30}(intelligence|language model)", re.I)

def get(url, accept="application/json", timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")

def openalex(q, pages=2):
    works = []
    for page in range(1, pages + 1):
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
            {"search": q, "per-page": 50, "page": page, "select": "id,title,publication_year,doi,authorships,primary_location"})
        try:
            data = json.loads(get(url))
        except Exception as e:
            print("openalex fail", q, e); break
        works += data.get("results", [])
        time.sleep(0.5)
    return works

def arxiv(q, n=50):
    url = "http://export.arxiv.org/api/query?" + urllib.parse.urlencode(
        {"search_query": f'all:"{q}"', "start": 0, "max_results": n, "sortBy": "relevance"})
    try:
        xml = get(url, accept="application/atom+xml")
    except Exception as e:
        print("arxiv fail", q, e); return []
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out = []
    for e in ET.fromstring(xml).findall("a:entry", ns):
        out.append({
            "title": " ".join(e.findtext("a:title", "", ns).split()),
            "summary": e.findtext("a:summary", "", ns),
            "year": (e.findtext("a:published", "", ns) or "")[:4],
            "url": e.findtext("a:id", "", ns),
            "authors": [{"name": a.findtext("a:name", "", ns), "orcid": None, "institutions": []} for a in e.findall("a:author", ns)],
            "source": "arXiv",
        })
        time.sleep(0.2)
    time.sleep(3)  # arXiv asks for a 3-second pause between calls
    return out

def zenodo(q, n=50):
    url = "https://zenodo.org/api/records?" + urllib.parse.urlencode({"q": q, "size": min(n, 25)})
    try:
        data = json.loads(get(url))
    except Exception as e:
        print("zenodo fail", q, e); return []
    out = []
    for h in data.get("hits", {}).get("hits", []):
        md = h.get("metadata", {})
        out.append({
            "title": md.get("title", ""),
            "summary": md.get("description", "") or "",
            "year": (md.get("publication_date") or "")[:4],
            "url": h.get("links", {}).get("self_html", ""),
            "authors": [{"name": c.get("name", ""), "orcid": c.get("orcid"), "institutions": [c["affiliation"]] if c.get("affiliation") else []} for c in md.get("creators", [])],
            "source": "Zenodo",
        })
    time.sleep(1)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    works = []
    for q in QUERIES:
        for w in openalex(q):
            title = w.get("title") or ""
            works.append({
                "title": title, "summary": "", "year": str(w.get("publication_year") or ""),
                "url": (w.get("doi") or w.get("id") or ""),
                "authors": [{"name": (a.get("author") or {}).get("display_name", ""),
                             "orcid": (a.get("author") or {}).get("orcid"),
                             "institutions": [i.get("display_name", "") for i in a.get("institutions", []) if i.get("display_name")]}
                            for a in w.get("authorships", [])],
                "source": "OpenAlex", "query": q})
        for w in arxiv(q):
            w["query"] = q; works.append(w)
        for w in zenodo(q):
            w["query"] = q; works.append(w)

    # keep only works whose title/abstract is clearly on-topic; de-duplicate by title
    seen, relevant = set(), []
    for w in works:
        key = re.sub(r"\W+", " ", w["title"].lower()).strip()
        if not key or key in seen: continue
        seen.add(key)
        if RELEVANT.search(w["title"]) or RELEVANT.search(w.get("summary") or ""):
            relevant.append(w)

    people = defaultdict(lambda: {"name": "", "orcid": None, "institutions": set(), "works": [], "sources": set(), "score": 0})
    for w in relevant:
        for a in w["authors"]:
            name = (a.get("name") or "").strip()
            if not name: continue
            k = (a.get("orcid") or name.lower()).lower()
            p = people[k]
            p["name"] = name
            p["orcid"] = p["orcid"] or a.get("orcid")
            p["institutions"].update(i for i in a.get("institutions", []) if i)
            p["sources"].add(w["source"])
            if w["title"] not in [x["title"] for x in p["works"]]:
                p["works"].append({"title": w["title"], "year": w["year"], "url": w["url"], "source": w["source"]})
            p["score"] = len(p["works"])

    ranked = sorted(people.values(), key=lambda p: (-p["score"], p["name"]))
    out = {
        "generated": date.today().isoformat(),
        "queries": QUERIES,
        "relevant_works": len(relevant),
        "researchers": [{
            "name": p["name"], "orcid": p["orcid"],
            "institutions": sorted(p["institutions"]),
            "relevant_works": p["score"], "sources": sorted(p["sources"]),
            "works": p["works"][:10], "email": None,
            "email_status": "PENDING: check the researcher's official institutional profile",
        } for p in ranked],
    }
    import os
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"relevant works: {len(relevant)}; researchers: {len(ranked)}")

if __name__ == "__main__":
    main()
