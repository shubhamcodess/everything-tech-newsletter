# EverythingTech v2

The v2 site: every page rendered to static HTML at build time from the same
`editions/` the daily routine writes. v1 (`docs/`, built by `scripts/build_site.py`
and served by GitHub Pages) is untouched, so either version can be built and
deployed at any time.

## Build

```bash
pip install -r scripts/requirements.txt
python scripts/site_v2.py --url https://your-domain/      # writes dist/
python scripts/check_site.py --url https://your-domain/   # links, pages, feeds
```

`--url` is the public address (or set `ET_SITE_URL`). A path in it, like
`https://user.github.io/everything-tech/`, becomes the base of every link.
Upload `dist/` to any static host. `dist/_headers` carries cache and security
headers for Cloudflare Pages or Netlify; `dist/404.html` is the not-found page.

## Going live: switching between v1 and v2

`.github/workflows/site.yml` builds v2 every morning and on every push to main, and
deploys whichever version is switched on. Repository variables (Settings → Secrets
and variables → Actions → Variables):

| Variable | Value |
|---|---|
| `SITE_VERSION` | `v1` (default) or `v2` |
| `PAGES_VIA_ACTIONS` | `true` once Settings → Pages → Source is set to "GitHub Actions" |
| `ET_SITE_URL` | the public address (defaults to the GitHub Pages URL) |

Until `PAGES_VIA_ACTIONS` is `true`, nothing changes: Pages keeps serving `main:/docs`
(v1). If `SITE_VERSION` is `v2` but v2 fails to build or check, v1 is deployed
instead. To go back to v1 at any time, set `SITE_VERSION` to `v1` and re-run the
workflow.

## Work on it

```bash
python scripts/site_v2.py --serve       # http://localhost:8000, rebuilds on save
```

Changes to templates, styles, scripts, config or editions rebuild on their own;
a change to `scripts/site_v2.py` itself needs a restart.

## Where things are

| To change | Edit |
|---|---|
| Header, Live Wire, menu, footer | `templates/macros/shell.html`, `static/css/shell.css`, `static/css/footer.css` |
| Masthead, edition details, paper sections | `templates/macros/news.html`, `static/css/home.css` |
| A story card (every variant) | `templates/macros/story.html`, `static/css/edition.css` |
| The reading panel | `templates/macros/reader.html`, `static/css/reader.css`, `static/js/reader.js` |
| Column balancing, filters, shortcuts | `static/js/edition.js` |
| Colours and fonts | `static/css/tokens.css` |
| Sections in the nav | `config/modules.json` |
| Name, tagline, curator links | `config/site.json` |

Assets are served from `assets/<content hash>/`, so a changed file always gets a
new address and long browser caching is safe.

Models and GitHub build from `data/models.json` and `data/github.json`, written by
`scripts/fetch_models.py` and `scripts/fetch_github.py` (no LLM; the daily workflow
`.github/workflows/site.yml` runs both right before the build). What the GitHub
page watches is in `config/github.json`. Set `enabled: false` for a section in
`config/modules.json` to leave it out of a build.
