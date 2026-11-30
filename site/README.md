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

## How it runs every day

1. **~07:00 IST** the Claude routine opens a PR with the day's edition (`claude/…`).
2. **07:40 IST** `data-refresh.yml` fetches Models and GitHub data and opens a PR (`claude/data-<date>`).
3. `CI` checks each PR; `Auto-merge routine PRs` merges it once green.
4. Each merge to main runs `site.yml`: build and deploy.

Which site goes live is the repository variable **`SITE_VERSION`**: `v2` (build v2;
if it fails, v1 is deployed instead) or `v1` (`docs/` as it is). GitHub Pages must
use "GitHub Actions" as its source.

The chain needs the **`BOT_TOKEN`** secret: a fine-grained personal access token for
this repository with Contents and Pull requests read/write. Merges and PRs made with
GitHub's built-in token start no workflows, so without it nothing after step 2 runs
on its own.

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
`scripts/fetch_models.py` and `scripts/fetch_github.py` (no LLM; `.github/workflows/data-refresh.yml` runs both each morning and opens a PR). What the GitHub
page watches is in `config/github.json`. Set `enabled: false` for a section in
`config/modules.json` to leave it out of a build.
