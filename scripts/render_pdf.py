#!/usr/bin/env python3
"""Render a digest or summary YAML to the house-style PDF.

Usage:  python scripts/render_pdf.py data/digests/2026-11-26.yaml   [--out static/digests/]
        python scripts/render_pdf.py data/summaries/2611.30691.yaml  [--out static/summaries/]
Needs:  pip install reportlab pyyaml ; DejaVu fonts (see digest_template.py / DEJAVU_DIR).
"""
import argparse, os, re, sys
import yaml

sys.path.insert(0, os.path.dirname(__file__))
from digest_template import build_digest, build_summary  # noqa: E402


def to_rl(s):
    """Plain HTML fragment (as stored in YAML) -> ReportLab mini-markup."""
    if not s:
        return s
    s = s.replace("<sup>", "<super>").replace("</sup>", "</super>")
    s = re.sub(r'<a href="([^"]+)">', r"<link href='\1' color='#3d7a8c'>", s).replace("</a>", "</link>")
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("yaml_file")
    ap.add_argument("--out", default="static/digests/")
    a = ap.parse_args()
    d = yaml.safe_load(open(a.yaml_file, encoding="utf-8"))
    if "arxiv_id" in d and "gist" in d:  # single-paper summary
        out_dir = a.out if a.out != "static/digests/" else "static/summaries/"
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, d["pdf"])
        build_summary({"title": to_rl(d["title"]), "authors": ", ".join(d["authors"]), "arxiv": d["arxiv_id"],
                       "ref": f"arXiv:{d['arxiv_id']}", "date": d["date"], "score": d["score"], "gist": to_rl(d["gist"]),
                       "sections": [(s["heading"], [to_rl(x) for x in s["paragraphs"]]) for s in d["sections"]]}, out)
        print(out)
        return
    closing = []
    if d.get("closing", {}).get("near_misses"):
        closing.append("<b>Near misses.</b> " + to_rl(d["closing"]["near_misses"]))
    if d.get("closing", {}).get("pivot_ideas"):
        closing.append("<b>Pivot ideas.</b> " + to_rl(d["closing"]["pivot_ideas"]))
    data = {
        "date_label": d["title"],
        "subtitle": d["subtitle"],
        "quote": d.get("quote"),
        "preamble": to_rl(d["preamble"]),
        "sections": [{
            "name": s["category"],
            "papers": [{
                "title": to_rl(p["title"]),
                "authors": ", ".join(p["authors"]),
                "id": p["arxiv_id"],
                "score": p["score"],
                "abstract": " ".join((f"<b>{x['label']}.</b> " if x.get("label") else "") + to_rl(x["html"])
                                     for x in p["abstract"]),
            } for p in s["papers"]],
        } for s in d["sections"]],
        "closing": " ".join(closing) or None,
    }
    os.makedirs(a.out, exist_ok=True)
    out = os.path.join(a.out, d["pdf"])
    build_digest(data, out)
    print(out)


if __name__ == "__main__":
    main()
