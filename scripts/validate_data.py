#!/usr/bin/env python3
"""Validate data/ against the schema in docs/data_schema.md and rebuild data/digest_index.yaml.

Usage:  python scripts/validate_data.py            # validate + regenerate index
        python scripts/validate_data.py --check    # validate only (non-zero exit on error)
"""
import glob, os, re, sys
import yaml

ROOT = os.path.join(os.path.dirname(__file__), "..")
DATA = os.path.join(ROOT, "data")
ALLOWED_TAGS = {"b", "i", "sup", "sub", "a"}
ID = re.compile(r"^\d{4}\.\d{4,5}$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
errors = []


def err(where, msg):
    errors.append(f"{where}: {msg}")


def check_html(where, s):
    if s is None:
        return
    if not isinstance(s, str):
        return err(where, "expected string")
    for tag in re.findall(r"</?\s*([a-zA-Z]+)", s):
        if tag.lower() not in ALLOWED_TAGS:
            err(where, f"disallowed tag <{tag}>")
    if re.search(r"\.pdf\b", s, re.I):
        err(where, "no PDF links: digests and summaries are HTML only")


def check_digest(path):
    key = os.path.basename(path)[:-5]
    d = yaml.safe_load(open(path, encoding="utf-8"))
    w = key
    for f in ("date", "kind", "title", "subtitle", "quote", "preamble", "sections", "closing"):
        if f not in d:
            err(w, f"missing '{f}'")
    if not DATE.match(str(d.get("date", ""))):
        err(w, "date must be a 'YYYY-MM-DD' string")
    if d.get("kind") not in ("daily", "catch-up"):
        err(w, "kind must be daily | catch-up")
    if not key.startswith(str(d.get("date"))):
        err(w, "filename must start with the date")
    for f in ("text", "author", "years", "source"):
        if f not in (d.get("quote") or {}):
            err(w, f"quote.{f} missing")
    check_html(f"{w}.preamble", d.get("preamble"))
    seen = set()
    best = None
    n = 0
    for s in d.get("sections", []):
        if s.get("category") not in ("math.PR", "math.AP"):
            err(w, f"unknown category {s.get('category')}")
        last = 11
        for i, p in enumerate(s.get("papers", []), 1):
            pw = f"{w}.{s.get('category')}[{i}]"
            n += 1
            for f in ("rank", "arxiv_id", "url", "title", "authors", "score", "abstract"):
                if f not in p:
                    err(pw, f"missing '{f}'")
            aid = str(p.get("arxiv_id", ""))
            if not isinstance(p.get("arxiv_id"), str) or not ID.match(aid):
                err(pw, "arxiv_id must be a quoted string like '2611.12345'")
            if aid in seen:
                err(pw, f"duplicate arxiv_id {aid}")
            seen.add(aid)
            if p.get("url") != f"https://arxiv.org/abs/{aid}":
                err(pw, "url must be https://arxiv.org/abs/<arxiv_id>")
            if p.get("rank") != i:
                err(pw, f"rank should be {i}")
            sc = p.get("score")
            if not isinstance(sc, int) or not 0 <= sc <= 10:
                err(pw, "score must be an int 0–10")
            elif sc > last:
                err(pw, "papers must be sorted by score, descending")
            else:
                last = sc
                if best is None or sc > best[1]:
                    best = (aid, sc)
            if not isinstance(p.get("authors"), list) or not p.get("authors"):
                err(pw, "authors must be a non-empty list")
            check_html(f"{pw}.title", p.get("title"))
            for a in p.get("abstract") or []:
                check_html(f"{pw}.abstract", a.get("html"))
    cl = d.get("closing") or {}
    check_html(f"{w}.closing.near_misses", cl.get("near_misses"))
    check_html(f"{w}.closing.pivot_ideas", cl.get("pivot_ideas"))
    if "pdf" in d:
        err(w, "'pdf' is no longer used (digests are HTML only); remove it")
    return {"file": key, "date": str(d.get("date")), "kind": d.get("kind"), "title": d.get("title"),
            "top_paper": best[0] if best else None, "n_papers": n}


def check_reading_list(path):
    rl = yaml.safe_load(open(path, encoding="utf-8"))
    ids = {}
    digests = {os.path.basename(p)[:-5] for p in glob.glob(os.path.join(DATA, "digests", "*.yaml"))}
    if not DATE.match(str(rl.get("updated", ""))):
        err("reading_list", "updated must be 'YYYY-MM-DD'")
    for bucket in ("to_read", "reading", "read"):
        for i, e in enumerate(rl.get(bucket) or [], 1):
            w = f"reading_list.{bucket}[{i}]"
            for f in ("arxiv_id", "url", "title", "authors", "score", "priority", "added", "source", "why"):
                if f not in e:
                    err(w, f"missing '{f}'")
            aid = str(e.get("arxiv_id"))
            if not isinstance(e.get("arxiv_id"), str) or not ID.match(aid):
                err(w, "arxiv_id must be a quoted string")
            if aid in ids:
                err(w, f"{aid} also in {ids[aid]}")
            ids[aid] = bucket
            if e.get("priority") not in ("high", "normal", "someday"):
                err(w, "priority must be high | normal | someday")
            dg = (e.get("source") or {}).get("digest")
            if dg and dg not in digests:
                err(w, f"source.digest '{dg}' has no data/digests/{dg}.yaml")
            if "summary_pdf" in e:
                err(w, "'summary_pdf' is no longer used; the summary page is linked automatically")
            if bucket == "read" and "finished" not in e:
                err(w, "read entries need 'finished'")


def main():
    index = [check_digest(p) for p in sorted(glob.glob(os.path.join(DATA, "digests", "*.yaml")))]
    rl = os.path.join(DATA, "reading_list.yaml")
    if os.path.exists(rl):
        check_reading_list(rl)
    for p in sorted(glob.glob(os.path.join(DATA, "summaries", "*.yaml"))):
        s = yaml.safe_load(open(p, encoding="utf-8"))
        for f in ("arxiv_id", "title", "authors", "score", "date", "gist", "sections"):
            if f not in s:
                err(os.path.basename(p), f"missing '{f}'")
        if "pdf" in s:
            err(os.path.basename(p), "'pdf' is no longer used (summaries are HTML only)")
    if errors:
        print("\n".join("ERROR " + e for e in errors))
        sys.exit(1)
    if "--check" not in sys.argv:
        index.sort(key=lambda x: (x["date"], x["file"]), reverse=True)
        with open(os.path.join(DATA, "digest_index.yaml"), "w", encoding="utf-8") as f:
            yaml.safe_dump(index, f, sort_keys=False, allow_unicode=True, width=1000)
    print(f"OK: {len(index)} digests valid" + ("" if "--check" in sys.argv else "; digest_index.yaml rebuilt"))


if __name__ == "__main__":
    main()
