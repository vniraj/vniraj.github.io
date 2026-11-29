# Data schema: digests, summaries and reading list

The YAML under `data/` is the source of truth. Hugo renders it, `scripts/render_pdf.py` turns it into PDFs, and `scripts/validate_data.py` enforces the rules below. If the schema changes, update this file, the validator and the templates together, and keep older files rendering.

```
data/digests/<YYYY-MM-DD>.yaml   (catch-ups: <YYYY-MM-DD>-catchup.yaml)
data/digest_index.yaml           (generated; newest first)
data/reading_list.yaml
data/summaries/<arxiv_id>.yaml
static/digests/*.pdf, static/summaries/*.pdf
```

Hugo exposes these as `hugo.Data.digests` (a map keyed by filename; keys contain hyphens, so use `index`), `hugo.Data.digest_index`, `hugo.Data.reading_list` and `hugo.Data.summaries` (`site.Data` is deprecated since Hugo 0.156).

## 1. Conventions that apply everywhere

- **HTML inside strings.** Fields named `html`, `preamble`, `near_misses`, `pivot_ideas`, `title`, `gist` and summary `paragraphs` may contain a small set of inline tags: `<b>`, `<i>`, `<sup>`, `<sub>`, `<a href>`. Render them with `| safeHTML`. There are no block tags; wrap in your own `<p>`.
- **Math is Unicode**, not LaTeX (σ, ∇, χ<sup>2</sup>, L<sup>2</sup>, √, ≲). Don't run KaTeX or MathJax over these strings.
- **Dates** are ISO strings `YYYY-MM-DD`. Use `time.AsTime` when you need a time value.
- **arXiv IDs** are strings (`'2611.18548'`), never numbers. They are the stable join key between digests and the reading list.
- **Scores** are integers 0–10 (relevance to Vinayak). A suggested badge scale: ≥7 green, 5–6 teal, ≤4 grey.
- **Don't rewrite published wording.** Old files are a record; fix only factual or schema errors.

## 2. Schema: `data/digests/<key>.yaml`

```yaml
date: '2026-11-16'            # arXiv mailing (announcement) date
kind: daily                   # daily | catch-up
title: Monday 16 November 2026
subtitle: math.AP · math.PR · submissions 12–13 Nov
pdf: arxiv_digest_2026-11-16.pdf   # file in static/digests/
quote:                        # header quote shown at the top of the digest
  text: ...
  author: Sofia Kovalevskaya
  years: 1850–1891
  source: Memoir of a Childhood
preamble: "<b>...</b> ..."    # HTML; short humorous overview of the day
sections:                     # one per arXiv category, in display order
- category: math.PR           # math.PR | math.AP
  papers:                     # already sorted by score, highest first
  - rank: 1
    arxiv_id: '2611.18548'
    url: https://arxiv.org/abs/2611.18548
    title: ...                # may contain <sup>/<sub>
    authors: [Mengxi Gao, Gareth O. Roberts, Andi Q. Wang]
    score: 10
    abstract:                 # the "personalised abstract", as labelled parts
    - label: Gist             # usually Gist → Result → For you
      html: ...               # (occasionally Method, Key idea or Content)
    - label: Result
      html: ...
    - label: For you
      html: ...
closing:
  near_misses: ...            # HTML or null
  pivot_ideas: ...            # HTML or null
```

Render each `abstract` part as `<p><strong>{{ .label }}.</strong> {{ .html | safeHTML }}</p>`. `label` can in principle be `null`; if so, render the paragraph without a label.

## 3. Schema: `data/digest_index.yaml`

```yaml
- file: '2026-11-26'          # key into site.Data.digests
  date: '2026-11-26'
  kind: daily
  title: Thursday 26 November 2026
  top_paper: '2611.34017'     # arXiv ID of the highest-scoring paper
  n_papers: 6
```

Use it for archive and list pages, so you don't have to load every digest. It is sorted newest first.

## 4. Schema: `data/reading_list.yaml`

```yaml
updated: '2026-11-28'
to_read:                      # three status buckets; each is a list (may be empty)
- arxiv_id: '2611.18548'
  url: https://arxiv.org/abs/2611.18548
  title: ...
  authors: [...]
  score: 10
  priority: high              # high | normal | someday
  added: '2026-11-16'
  source:
    label: digest 2026-11-16  # free text, as written in the source list
    digest: '2026-11-16'      # key into site.Data.digests, or null (manual / from a summary)
  why: ...                    # plain text: why it's on the list
reading: []
read: []                      # entries here also have finished, summary_pdf, takeaway
```

Suggested ordering on the page: `to_read` sorted by priority (high, normal, someday) and then by `added`, oldest first. If `source.digest` is set, link to that digest page and anchor to the paper (`#arxiv-<id>`).

## 5. Schema: `data/summaries/<arxiv_id>.yaml`

```yaml
arxiv_id: '2611.30691'
url: https://arxiv.org/abs/2611.30691
title: ...                    # may contain <sup>/<sub>
authors: [Francis Lörler, Stefan Oberdörster]
venue: null                   # journal or arXiv version, if known
score: 9
date: '2026-11-30'            # date the summary was written
pdf: summary_lorler_2611.30691.pdf   # file in static/summaries/
gist: ...                     # HTML; "At a glance", 3–4 lines
sections:                     # in this order; paragraphs are HTML strings
- heading: Setting and main results
  paragraphs: [..., ...]
- heading: How the proof works
  paragraphs: [...]
- heading: Relevance to my work
  paragraphs: [...]
- heading: Open questions and possible projects
  paragraphs: [...]           # one paragraph per direction
- heading: Worth reading closely
  paragraphs: [...]
keywords_suggested: [...]     # offered for the soft-interests list
```

## 6. Rendering in Hugo

Pages for data-only digests are easiest to make with a **content adapter** (Hugo ≥ 0.126). Check the exact API against the installed Hugo version.

`content/digests/_content.gotmpl`:
```go-html-template
{{ range $key, $d := site.Data.digests }}
  {{ $.AddPage (dict
      "kind" "page"
      "path" $key
      "title" $d.title
      "date" (time.AsTime $d.date)
      "params" (dict "digest_key" $key "kind" $d.kind)
  ) }}
{{ end }}
```

`layouts/digests/single.html` (sketch):
```go-html-template
{{ define "main" }}
{{ $d := index site.Data.digests .Params.digest_key }}
<header>
  <h1>{{ $d.title }}</h1><p>{{ $d.subtitle }}</p>
  <blockquote>“{{ $d.quote.text }}” — {{ $d.quote.author }} ({{ $d.quote.years }}), <cite>{{ $d.quote.source }}</cite></blockquote>
  <a href="{{ printf "/digests/%s" $d.pdf | relURL }}">PDF</a>
</header>
<section class="preamble"><p>{{ $d.preamble | safeHTML }}</p></section>
{{ range $d.sections }}
  <h2>{{ .category }}</h2>
  {{ range .papers }}
  <article id="arxiv-{{ .arxiv_id }}">
    <h3><a href="{{ .url }}">{{ .title | safeHTML }}</a> <span class="score s{{ .score }}">{{ .score }}/10</span></h3>
    <p class="authors">{{ delimit .authors ", " }}</p>
    {{ range .abstract }}<p>{{ with .label }}<strong>{{ . }}.</strong> {{ end }}{{ .html | safeHTML }}</p>{{ end }}
  </article>
  {{ end }}
{{ end }}
{{ with $d.closing }}
  {{ with .near_misses }}<p><strong>Near misses.</strong> {{ . | safeHTML }}</p>{{ end }}
  {{ with .pivot_ideas }}<p><strong>Pivot ideas.</strong> {{ . | safeHTML }}</p>{{ end }}
{{ end }}
{{ end }}
```

**As implemented:** `content/digests/_content.gotmpl` also makes one page per summary (path `summary-<id with . → ->`, layout `summary`); `content/digests/reading-list.md` and `papers.md` (searchable index of every digest paper) use layouts `reading-list` and `papers` in `layouts/digests/`. The hub is `layouts/digests/list.html`.

URLs don't collide: PDFs are served from `/digests/<file>.pdf` (via `static/`), and the pages from `/<prefix>/<key>/`, where `<prefix>` is the unlisted address in `hugo.toml` `[permalinks]`. Link between pages with `site.GetPage "/digests/<key>"` (see `layouts/partials/digests/url.html`), never with hard-coded URLs.


## 7. Validation
`python scripts/validate_data.py` checks:
- required fields, date formats, and `kind`;
- `arxiv_id` is a quoted string and `url` matches it;
- ranks are 1..n and papers are sorted by score;
- HTML uses only the allowed tags, with no ReportLab leftovers;
- reading-list buckets have no duplicate IDs, valid priorities, and `source.digest` points at an existing file.

It then rebuilds `digest_index.yaml`. Use `--check` to validate without writing.
