"""Fill publication metadata in data/publications.yaml from doi.org.

Usage:  python scripts/fetch_dois.py

For each entry that has a `doi`, missing fields (authors, title, venue, year,
pages) are fetched as CSL JSON from doi.org. Fields that are already filled are
never overwritten, so hand corrections are kept. The leading comment block of
the file is preserved. Requires PyYAML.
"""
import json
import pathlib
import sys
import urllib.request

import yaml

DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "publications.yaml"
FIELDS = ("authors", "title", "venue", "year", "pages")


def fetch(doi):
    req = urllib.request.Request(
        "https://doi.org/" + doi,
        headers={
            "Accept": "application/vnd.citationstyles.csl+json",
            "User-Agent": "rsrl-iust-site-doi-fetcher",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def from_csl(c):
    authors = [
        " ".join(p for p in (a.get("given"), a.get("family")) if p) or a.get("literal", "")
        for a in c.get("author", [])
    ]
    date = (c.get("published-print") or c.get("published-online") or c.get("issued") or {})
    parts = date.get("date-parts", [[None]])[0]
    out = {
        "authors": authors,
        "title": c.get("title"),
        "venue": c.get("container-title") or c.get("event"),
        "year": parts[0] if parts else None,
        "pages": (c.get("page") or "").replace("-", "–") or None,
    }
    if len(parts) >= 3:
        out["date"] = "%04d-%02d-%02d" % tuple(parts[:3])
    return {k: v for k, v in out.items() if v}


def main():
    text = DATA.read_text(encoding="utf-8")
    header = []
    for line in text.splitlines():
        if line.startswith("#") or not line.strip():
            header.append(line)
        else:
            break
    entries = yaml.safe_load(text) or []
    changed = 0
    for e in entries:
        doi = e.get("doi")
        if not doi or all(e.get(f) for f in FIELDS):
            continue
        try:
            meta = from_csl(fetch(doi))
        except Exception as exc:  # network or unknown DOI: report and continue
            print(f"{doi}: {exc}", file=sys.stderr)
            continue
        for k, v in meta.items():
            if not e.get(k):
                e[k] = v
                changed += 1
        print(f"{doi}: {e.get('title')}")
    body = yaml.safe_dump(entries, allow_unicode=True, sort_keys=False, width=100)
    DATA.write_text("\n".join(header).rstrip() + "\n" + body, encoding="utf-8")
    print(f"{changed} field(s) filled")


if __name__ == "__main__":
    main()
