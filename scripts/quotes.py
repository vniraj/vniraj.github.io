#!/usr/bin/env python3
"""Curated quote list for digest headers.

Usage:  python scripts/quotes.py "<digest title>"   # deterministic pick: random.Random(title).choice(QUOTES)
        python scripts/quotes.py --list             # print every quote
Prints the pick as a YAML `quote:` block ready to paste into data/digests/<key>.yaml.
"""
import random, sys

# Curated, well-attested quotes (author, years, quote, source). Deliberately short; extend only with verified sources.
QUOTES = [
 ("David Hilbert", "1862–1943", "We must know. We will know.", "Königsberg address, 1930"),
 ("Henri Poincaré", "1854–1912", "It is by logic that we prove, but by intuition that we discover.", "Science and Method, 1908"),
 ("Henri Poincaré", "1854–1912", "Mathematics is the art of giving the same name to different things.", "Science and Method, 1908"),
 ("Carl Friedrich Gauss", "1777–1855", "Pauca sed matura. (Few, but ripe.)", "Gauss's personal motto"),
 ("Emmy Noether", "1882–1935", "My methods are really methods of working and thinking; this is why they have crept in everywhere anonymously.", "Letter to H. Hasse, 1931"),
 ("George Pólya", "1887–1985", "If you can't solve a problem, then there is an easier problem you can solve: find it.", "How to Solve It, 1945"),
 ("Georg Cantor", "1845–1918", "In mathematics the art of proposing a question must be held of higher value than solving it.", "Doctoral thesis, 1867"),
 ("Sofia Kovalevskaya", "1850–1891", "It is impossible to be a mathematician without being a poet in soul.", "Memoir of a Childhood"),
 ("Niels Henrik Abel", "1802–1829", "By studying the masters and not their pupils.", "On how he progressed so quickly, as reported by O. Ore"),
 ("Hermann Weyl", "1885–1955", "My work always tried to unite the true with the beautiful; but when I had to choose one or the other, I usually chose the beautiful.", "As recalled by F. Dyson, Nature, 1956"),
 ("G. H. Hardy", "1877–1947", "Beauty is the first test: there is no permanent place in the world for ugly mathematics.", "A Mathematician's Apology, 1940"),
]


def as_yaml(q):
    author, years, text, source = q
    esc = lambda s: '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return f"quote:\n  text: {esc(text)}\n  author: {author}\n  years: {years}\n  source: {esc(source)}"


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--list":
        for q in QUOTES:
            print(f"{q[0]} ({q[1]}): {q[2]}  [{q[3]}]")
    else:
        print(as_yaml(random.Random(" ".join(sys.argv[1:])).choice(QUOTES)))
