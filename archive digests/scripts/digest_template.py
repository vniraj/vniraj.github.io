"""Reusable PDF template for personalised arXiv digests.

Usage: build_digest(data, out_path) where data is a dict:
  date_label, subtitle, preamble (str), sections: [{name, papers: [{title, authors, id, score, abstract}]}],
  closing (str or None)
Text fields accept ReportLab mini-markup (<b>, <i>, <super>, <sub>).
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
                                Table, TableStyle, KeepTogether)

import os, glob as _glob
def _find_dejavu():
    cands = [os.environ.get("DEJAVU_DIR", ""), "/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/dejavu",
             "/Library/Fonts", os.path.expanduser("~/Library/Fonts"), "/opt/homebrew/share/fonts",
             "C:/Windows/Fonts"]
    for c in cands:
        if c and os.path.exists(os.path.join(c, "DejaVuSans.ttf")):
            return c.rstrip("/") + "/"
    hits = _glob.glob(os.path.expanduser("~/**/DejaVuSans.ttf"), recursive=True)
    if hits:
        return os.path.dirname(hits[0]) + "/"
    raise SystemExit("DejaVu fonts not found: install them (e.g. `brew install --cask font-dejavu`) or set DEJAVU_DIR.")
FD = _find_dejavu()
for name, f in [("Sans", "DejaVuSans.ttf"), ("Sans-B", "DejaVuSans-Bold.ttf"),
                ("Serif", "DejaVuSerif.ttf"), ("Serif-B", "DejaVuSerif-Bold.ttf"),
                ("Serif-I", "DejaVuSerif-Italic.ttf"), ("Serif-BI", "DejaVuSerif-BoldItalic.ttf")]:
    pdfmetrics.registerFont(TTFont(name, FD + f))
pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="Serif-B", italic="Serif-I", boldItalic="Serif-BI")
pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Sans-B", italic="Sans", boldItalic="Sans-B")

INK = colors.HexColor("#1f2933")
NAVY = colors.HexColor("#23395b")
ACCENT = colors.HexColor("#3d7a8c")
MUTED = colors.HexColor("#6b7680")
CARD = colors.HexColor("#f6f7f9")
RULE = colors.HexColor("#dfe3e8")

def badge_colour(s):
    return colors.HexColor("#2f7d5a") if s >= 7 else colors.HexColor("#3d7a8c") if s >= 5 else colors.HexColor("#8a8f96")

S = {
    "body": ParagraphStyle("body", fontName="Serif", fontSize=9.6, leading=13.6, textColor=INK),
    "pre": ParagraphStyle("pre", fontName="Serif", fontSize=9.8, leading=14, textColor=INK),
    "h2": ParagraphStyle("h2", fontName="Sans-B", fontSize=13, leading=16, textColor=NAVY, spaceBefore=6, spaceAfter=6),
    "ptitle": ParagraphStyle("pt", fontName="Serif-B", fontSize=10.8, leading=14, textColor=NAVY),
    "meta": ParagraphStyle("meta", fontName="Sans", fontSize=8.2, leading=11, textColor=MUTED),
    "badge": ParagraphStyle("badge", fontName="Sans-B", fontSize=8.5, leading=10, textColor=colors.white, alignment=1),
    "label": ParagraphStyle("label", fontName="Sans-B", fontSize=8, leading=10, textColor=ACCENT),
}

def _page(c, doc, data):
    w, h = A4
    if doc.page == 1:
        c.setFillColor(NAVY); c.rect(0, h - 34 * mm, w, 34 * mm, stroke=0, fill=1)
        c.setFillColor(ACCENT); c.rect(0, h - 35.5 * mm, w, 1.5 * mm, stroke=0, fill=1)
        c.setFillColor(colors.white); c.setFont("Sans-B", 20)
        c.drawString(18 * mm, h - 17 * mm, data.get("header", "arXiv digest"))
        c.setFont("Sans", 11); c.drawString(18 * mm, h - 25 * mm, data["date_label"])
        c.setFont("Sans", 8.5); c.setFillColor(colors.HexColor("#c9d4e2"))
        c.drawRightString(w - 18 * mm, h - 17 * mm, "Vinayak Niraj · personalised")
        c.drawRightString(w - 18 * mm, h - 25 * mm, data["subtitle"])
    else:
        c.setStrokeColor(RULE); c.line(18 * mm, h - 12 * mm, w - 18 * mm, h - 12 * mm)
        c.setFont("Sans", 7.5); c.setFillColor(MUTED)
        c.drawString(18 * mm, h - 10 * mm, data.get("header", "arXiv digest") + " · " + data["date_label"])
    c.setFont("Sans", 7.5); c.setFillColor(MUTED)
    c.drawCentredString(w / 2, 10 * mm, str(doc.page))

def _paper(p, width):
    badge = Table([[Paragraph(f"{p['score']}/10", S["badge"])]], colWidths=[16 * mm], rowHeights=[6 * mm])
    badge.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), badge_colour(p["score"])),
                               ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                               ("ROUNDEDCORNERS", [3, 3, 3, 3])]))
    head = Table([[Paragraph(p["title"], S["ptitle"]), badge]], colWidths=[width - 30 * mm, 18 * mm])
    head.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                              ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("ALIGN", (1, 0), (1, 0), "RIGHT")]))
    meta = Paragraph(f"{p['authors']} &nbsp;·&nbsp; <link href='https://arxiv.org/abs/{p['id']}' color='#3d7a8c'>"
                     f"arXiv:{p['id']}</link>", S["meta"])
    inner = [[head], [meta], [Spacer(1, 2)], [Paragraph(p["abstract"], S["body"])]]
    t = Table(inner, colWidths=[width - 10 * mm])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    card = Table([["", t]], colWidths=[1.6 * mm, width - 1.6 * mm])
    card.setStyle(TableStyle([("BACKGROUND", (0, 0), (0, 0), badge_colour(p["score"])),
                              ("BACKGROUND", (1, 0), (1, 0), CARD),
                              ("LEFTPADDING", (1, 0), (1, 0), 5 * mm), ("RIGHTPADDING", (1, 0), (1, 0), 4 * mm),
                              ("TOPPADDING", (1, 0), (1, 0), 3.5 * mm), ("BOTTOMPADDING", (1, 0), (1, 0), 3.5 * mm),
                              ("LEFTPADDING", (0, 0), (0, 0), 0), ("RIGHTPADDING", (0, 0), (0, 0), 0)]))
    return KeepTogether([card, Spacer(1, 4 * mm)])

def _box(label, text, width):
    t = Table([[Paragraph(label, S["label"])], [Paragraph(text, S["pre"])]], colWidths=[width])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, RULE), ("BACKGROUND", (0, 0), (-1, -1), colors.white),
                           ("LEFTPADDING", (0, 0), (-1, -1), 5 * mm), ("RIGHTPADDING", (0, 0), (-1, -1), 5 * mm),
                           ("TOPPADDING", (0, 0), (0, 0), 3.5 * mm), ("BOTTOMPADDING", (0, -1), (-1, -1), 4 * mm),
                           ("LINEABOVE", (0, 0), (-1, 0), 2, ACCENT)]))
    return t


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

def _quote_block(seed, width, quote=None):
    import random
    if quote:
        name, years, q, src = quote["author"], quote["years"], quote["text"], quote["source"]
    else:
        name, years, q, src = random.Random(seed).choice(QUOTES)
    initials = "".join(w[0] for w in name.replace(".", " ").split() if w[0].isupper())[:2]
    mono = Table([[Paragraph(initials, ParagraphStyle("mono", fontName="Sans-B", fontSize=11, leading=13,
                                                       textColor=colors.white, alignment=1))]],
                 colWidths=[13 * mm], rowHeights=[13 * mm])
    mono.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    mono.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), ACCENT), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                              ("ROUNDEDCORNERS", [6.5 * mm] * 4)]))
    qs = ParagraphStyle("q", fontName="Serif-I", fontSize=10.5, leading=14.5, textColor=INK)
    at = ParagraphStyle("qa", fontName="Sans", fontSize=8, leading=11, textColor=MUTED)
    body = [Paragraph("“" + q + "”", qs), Spacer(1, 2), Paragraph(f"— {name} ({years}) · {src}", at)]
    t = Table([[mono, body]], colWidths=[17 * mm, width - 17 * mm])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t


def build_digest(data, out_path):
    w, h = A4
    doc = BaseDocTemplate(out_path, pagesize=A4, title="arXiv digest " + data["date_label"],
                          author="Claude for Vinayak Niraj")
    width = w - 36 * mm
    f1 = Frame(18 * mm, 16 * mm, width, h - 58 * mm, id="f1")
    f2 = Frame(18 * mm, 16 * mm, width, h - 32 * mm, id="f2")
    doc.addPageTemplates([PageTemplate("first", [f1], onPage=lambda c, d: _page(c, d, data), autoNextPageTemplate="rest"),
                          PageTemplate("rest", [f2], onPage=lambda c, d: _page(c, d, data))])
    story = [_quote_block(data["date_label"], width, data.get("quote")), Spacer(1, 5 * mm),
             _box("TODAY'S LISTINGS", data["preamble"], width), Spacer(1, 6 * mm)]
    for sec in data["sections"]:
        story.append(Paragraph(sec["name"], S["h2"]))
        for p in sorted(sec["papers"], key=lambda q: -q["score"]):
            story.append(_paper(p, width))
    if data.get("closing"):
        story += [Spacer(1, 2 * mm), KeepTogether(_box("NEAR MISSES &amp; PIVOT IDEAS", data["closing"], width))]
    doc.build(story)


def build_summary(data, out_path):
    """Single-paper summary in the digest style.
    data: title, authors, ref (arXiv ID or venue), score, gist, sections: [(heading, [paragraph, ...])]"""
    w, h = A4
    hdr = {"header": "Paper summary", "date_label": data.get("ref", ""), "subtitle": data.get("date", "")}
    doc = BaseDocTemplate(out_path, pagesize=A4, title="Summary: " + data["title"], author="Claude for Vinayak Niraj")
    width = w - 36 * mm
    f1 = Frame(18 * mm, 16 * mm, width, h - 58 * mm, id="f1")
    f2 = Frame(18 * mm, 16 * mm, width, h - 32 * mm, id="f2")
    doc.addPageTemplates([PageTemplate("first", [f1], onPage=lambda c, d: _page(c, d, hdr), autoNextPageTemplate="rest"),
                          PageTemplate("rest", [f2], onPage=lambda c, d: _page(c, d, hdr))])
    p = {"title": data["title"], "authors": data["authors"], "id": data.get("arxiv", ""), "score": data["score"],
         "abstract": data["gist"]}
    story = [_paper(p, width) if data.get("arxiv") else _box("AT A GLANCE", data["gist"], width), Spacer(1, 2 * mm)]
    for heading, paras in data["sections"]:
        story.append(Paragraph(heading, S["h2"]))
        for para in paras:
            story += [Paragraph(para, S["body"]), Spacer(1, 2.2 * mm)]
    doc.build(story)
