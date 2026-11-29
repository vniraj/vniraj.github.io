# Academic homepage (Hugo + Bear Blog)

Minimal personal academic site built with [Hugo](https://gohugo.io/) and the
[hugo-bearblog](https://github.com/janraasch/hugo-bearblog) theme (git submodule in `themes/`).

## Run locally

```sh
winget install Hugo.Hugo.Extended     # once
git submodule update --init --recursive
hugo server                           # http://localhost:1313
```

## Where to edit

| What | File |
|---|---|
| Name, URL, description, your bolded author name | `hugo.toml` |
| About / bio / news / contact (home page) | `content/_index.md` |
| Publications (shown on About and CV) | `data/publications.yaml` |
| CV | `content/cv.md` |
| Teaching (shown on About and CV) | `data/teaching.yaml` |
| Photo, favicon | `static/images/` (`profile.svg`, `favicon.svg`). For a link-preview image, add `share.png` (1200×630) and set `params.images = ["images/share.png"]` |
| PDFs (CV, papers, slides) | `static/files/` → served at `/files/...` |
| Extra CSS / KaTeX | `layouts/partials/custom_head.html` |

Nav order comes from `weight` in each page's front matter; remove `menu = "main"` to hide a page from the nav.

**Maths:** add `math = true` to a page's front matter (or `params.math = true` site-wide), then use `$...$` and `$$...$$`.

**Publications:** `{{< publications >}}` renders all entries grouped by year;
`{{< publications type="journal" >}}` filters by type.

## Deploy

Push to GitHub; `.github/workflows/hugo.yml` builds and publishes to GitHub Pages
(Settings → Pages → Source: GitHub Actions). Netlify / Cloudflare Pages also work with build command `hugo --minify`.

## Presentations

Slide decks live in `content/presentations/<name>/` (front matter `type = "slides"`) and are served at `/presentations/<name>/`, listed on the Presentations menu page. Add `videos = [{ label = "...", url = "..." }]` to a deck to list recordings next to it.
They use [reveal.js](https://revealjs.com/) with KaTeX, via `layouts/slides/single.html`.

- `index.md` holds front matter plus **raw HTML**: one `<section>` per slide; Markdown is not applied.
- Maths: `$...$` and `$$...$$`, with the Beamer macros (`\cL`, `\Ltr`, `\ud`, `\ip`, …) predefined in the layout. Write `<` as `\lt`.
- Overlays: `class="fragment"` ≈ `\pause`; `fragment fade-in-then-out` inside a `<div class="r-stack">` ≈ `\only<n>`.
- Present: open the page, press **F** for full screen, **S** for the speaker view, **Esc** for the overview.
  Add `?print-pdf` to the URL and print to PDF for a handout.
- Works offline: reveal.js 5.1.0 and KaTeX 0.16.11 are bundled in `static/vendor/` (run `hugo server` and open the deck at localhost).

## Unlisted page

`content/unlisted.md` is reachable only by its address (the `url` in its front matter): it is not in the menu,
lists, RSS or sitemap, and tells search engines not to index it. It is **not private**: the file, and so the address
and content, are visible in the public GitHub repo. Change `url` to retire an address that has spread too far.

## arXiv digests and reading list (unlisted)

Data-driven, unlisted pages at **`/reading-rp0sn0nt3/`** (prefix set in `hugo.toml` → `[permalinks]`):
the hub, one page per digest, the reading list, a searchable index of every paper (`papers/`), and one page per
paper summary. Nothing on the site links there; the pages are kept out of menus, lists, RSS and the sitemap and
marked `noindex`. As with the Notes page, the address and data are public in the repo.

- Data: `data/digests/*.yaml`, `data/digest_index.yaml` (generated), `data/reading_list.yaml`, `data/summaries/*.yaml`
- PDFs: `static/digests/`, `static/summaries/` → `/digests/...pdf`, `/summaries/...pdf`
- Templates: `content/digests/` (adapter + pages), `layouts/digests/`, `layouts/partials/digests/`
- Schema: `docs/data_schema.md`. The Claude Code workflow files (`CLAUDE.md`, `.claude/`) are local only (git-ignored);
  scripts in `scripts/` need `pip install pyyaml reportlab`.
