#!/usr/bin/env python3
"""Triage helper for the daily arXiv math.AP/math.PR mailing (plain-text email body).

Usage:
  python scripts/parse_arxiv_email.py inbox/email.txt                 # one line per entry
  python scripts/parse_arxiv_email.py inbox/email.txt --grep 'langevin|PDMP|Monmarch'
  python scripts/parse_arxiv_email.py inbox/email.txt --abstract 2611.30691 2611.26851
Prints the submission window first. Replacements are marked [R] (the email has no abstract for them).
"""
import re, sys

SEP = "-" * 78


def entries(text):
    for e in text.split(SEP):
        m = re.search(r"arXiv:(\d{4}\.\d{4,5})", e)
        t = re.search(r"Title: (.*?)\nAuthors?: (.*?)\nCategories: (.*?)\n", e, re.S)
        if not (m and t):
            continue
        head = e.split("Title")[0]
        parts = e.split("\\\\")
        yield {
            "id": m.group(1),
            "replaced": "replaced" in head,
            "title": " ".join(t.group(1).split()),
            "authors": " ".join(t.group(2).split()),
            "cats": t.group(3).strip(),
            "abstract": " ".join(parts[2].split()) if len(parts) > 2 and not parts[2].strip().startswith("(") else "",
        }


def main():
    text = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    w = re.search(r"received from\s+(.*)", text)
    print("window:", w.group(1).strip() if w else "?")
    es = list(entries(text))
    if "--abstract" in sys.argv:
        want = set(sys.argv[sys.argv.index("--abstract") + 1:])
        for e in es:
            if e["id"] in want and not e["replaced"]:
                print(f"\n{e['id']} | {e['title']}\n{e['authors']} | {e['cats']}\n{e['abstract']}")
        return
    pat = re.compile(sys.argv[sys.argv.index("--grep") + 1], re.I) if "--grep" in sys.argv else None
    for e in es:
        line = f"{e['id']}{' [R]' if e['replaced'] else ''} | {e['title']} | {e['authors']} | {e['cats']}"
        if pat is None or pat.search(line):
            print(line)
    print(f"\n{len(es)} entries ({sum(e['replaced'] for e in es)} replacements)")


if __name__ == "__main__":
    main()
