# EverythingTech 2.0: production plan

Status: **draft for review**. Nothing gets built until the decisions in section 1 are signed off.
Target: public launch the week of 2026-12-07.

---

## 0. Where we are today (baseline)

| Area | Today | Problem for 2.0 |
|---|---|---|
| Rendering | One 759-line `docs/assets/app.js` builds every page as template strings at runtime | Hard to extend, no components, no types, blank page until JS runs (bad for SEO, link previews, `noscript`) |
| Routing | One page, `?d=<date>` query string | No real URLs per edition or section, nothing for search engines to index |
| Data | Python writes `docs/data/<date>.json` + `index.json` + `site.json`; Pydantic contract (`schema_version: 1`) in `scripts/edition_model.py` | Good foundation. Only knows one kind of content (a daily news edition) |
| Hosting | GitHub Pages from `main:/docs` of a **public** repo (0 forks, 1 star) | Repo is public; build output is committed; GitHub Pages on a private repo needs a paid plan |
| Header | Top bar with Archive, Older, date, Newer, story count, Top, How it works, RSS, Day/Night, `?`; then a masthead with Vol./No., Printed at, a live clock, a huge nameplate, tagline, curator line, an edition line repeating the date and counts | Cluttered, date shown twice, nameplate eats ~20% of the first screen, tools living in the header |
| Footer | Curator, "Take it with you" link list, "How it works" list, "Fork it on GitHub" | Reads like an index, links to the repo |
| Machine room | A box in the front-page sidebar | Interesting to nerds, noise to readers |
| Retention | `build_site.py` **deletes** editions older than `archive_days` (30) | Losing history makes no sense once the archive is a product feature |

What we keep untouched: the colour tokens (night shift / day shift), the three font families (Bricolage Grotesque, Newsreader, JetBrains Mono), the neubrutalist boxes, the topic colours, the story card anatomy (kicker, headline, dek, body, takeaways, sources), the editorial pipeline and its validator, and the Pydantic contract.

---

## 1. Decisions to sign off first

### D1. Frontend stack: **Python + Jinja2 templates, plain CSS, vanilla JS modules. No framework, no Node.**

The requirements: small footprint, nothing new to learn, low maintenance, solid in production. Today's setup has run 60+ days without a rendering complaint, so the rendering *approach* isn't broken. What doesn't scale is one 759-line `app.js` building every page from template strings. So we keep the runtime as simple as it is now and change only where the HTML gets made.

**How it works**
- `scripts/build_site.py` (Python, which the pipeline already uses) loads each issue through the Pydantic models we already have, then renders it with **Jinja2** templates into finished HTML files: `/news/2026-11-29/index.html`, `/archive/2026-11/index.html`, and so on.
- Templates are ordinary HTML with `{{ story.headline }}` placeholders and `{% for %}` loops. You can open one and edit it without learning anything. Jinja **macros** are the components: `story_card(s, variant="wire")`, `edition_header(ed)`, `repo_card(r)`.
- CSS stays hand-written with today's tokens, split into one file per component (`header.css`, `story.css`, ...) and joined in a fixed order at build. No preprocessor.
- JS becomes a handful of small native ES modules (`theme.js`, `filters.js`, `shortcuts.js`, `popover.js`, ...) that only *enhance* HTML that is already on the page. No bundler: browsers load ES modules natively. An optional `esbuild` minify step can come later as a single binary, not a `node_modules` tree.
- New dependency: **one** (`jinja2`, which is maintained by the Flask team and very stable). No `package.json`, no lockfile churn, no framework upgrades.

**Render every page, not just today's.** Your idea of fully rendering today's page and rendering older ones in the browser would mean keeping **two renderers** in sync: Jinja for today and JS for the archive, producing the same markup. Every design change would have to be made twice. Rendering is so cheap (28 editions build in well under a second; a year of all three sections in a few seconds) that the simplest option is also the best one: every page is static HTML, and JS only adds behaviour. Extra benefits: every old edition gets link previews and search indexing, and pages work with JS switched off.

**Rule: every change is made in exactly one place.** There is one renderer (the Jinja build), and today's page, every archived page and every section all go through it. Changing a template changes every page on the next build.

| To change... | Edit only | Applies to |
|---|---|---|
| How a story card looks | `macros/story.html` + `css/story.css` | Today, every past edition, home page rails |
| Header / nav | `macros/shell.html` + `css/header.css` | Every page |
| Footer | `macros/shell.html` + `css/footer.css` | Every page |
| Colours, fonts, spacing | `css/tokens.css` | Everything, both themes |
| Add or rename a section | `config/modules.json` | Nav, footer, archive, feeds, home |
| A behaviour (filters, shortcuts, theme) | its one file in `js/` | Every page that has that element |
| Site name, tagline, curator links | `config/site.json` | Every page, feeds, share images |

No markup is duplicated in JS: the JS files never build HTML, they only add behaviour to what the templates produced.

**Why not the others**

| Option | Verdict |
|---|---|
| Keep today's `app.js` approach, just split into files | Still renders in the browser: blank until JS runs, no link previews, every new section means more string-building JS |
| Astro / Next / SvelteKit | Strong, but a framework with its own syntax, upgrade cycle and Node toolchain to maintain |
| Vite + React SPA | Same browser-rendering limits as today, plus React, a bundler and `node_modules` to keep up to date |
| Eleventy (11ty) | The closest alternative, but it brings in Node and runs beside the Python pipeline instead of inside it |
| **Jinja2 inside the existing Python build** | **One language, one dependency, static HTML, and templates anyone can read** |

Types stay where they already are: the Pydantic models validate every issue before a template sees it, so a bad edition fails the build, not the page. Templates use `StrictUndefined`, so a typo'd field name is a build error, not a silent blank.

### D2. Hosting: **Cloudflare Pages, deployed from GitHub Actions** (recommended)

- Works with a **private** repo on the free plan. GitHub Pages would need GitHub Pro ($4/month) for that.
- Custom apex domain *or* subdomain, free TLS, either works with one DNS record.
- Every PR gets its own preview URL. The routine's daily PRs can be eyeballed before auto-merge, and so can design work.
- `_headers` / `_redirects` files for security headers, caching and redirects (GitHub Pages can't do real redirects).
- Optional cookie-less Cloudflare Web Analytics (keeps the "no trackers" promise honest; off by default).

We build in GitHub Actions and push the finished `dist/` with `wrangler pages deploy`, so the build environment is ours and pinned.

Alternative if you'd rather stay on GitHub: GitHub Pro + `actions/deploy-pages`. Everything else in this plan is the same.

### D3. Launch scope (recommended)

- **Must ship:** new app shell (header, footer, floating actions), Home, News (today + every past edition at a real URL), unified Archive, About + Stats, SEO basics, privacy cleanup, private repo, new hosting, domain.
- **Ship if ready, hidden behind a flag if not:** Repos (every 2 days) and Models (weekly). The module registry (section 4) lets us add them to the nav by flipping `enabled: true`, so they don't block the launch.
- **After launch:** per-story pages + OG images, search, email newsletter, share cards (#15), voice (#54).

### D4. Domain

Keep the site's base URL in one setting (`config/site.json` → `url`), and have every template build links from it (a `url()` helper in the build). Apex (`everythingtechnews.com`) or subdomain (`ett.<yourlab>.com`) then becomes a one-line change plus one DNS record. Nothing in the plan depends on which you pick.

### D5. History

Stop pruning. Every issue of every module is kept forever in `content/` (Markdown, ~150 KB a day for news, so roughly 55 MB a year). The archive groups by month; "retention" becomes only how far back the archive *lists* by default.

### D6. Section names

Working names: **News** (`/news`), **Models** (`/models`), **Repos** (`/repos`), **Archive** (`/archive`), **About** (`/about`). Easy to rename later because they come from the registry.

---

## 2. Going private (do this first, day 1)

The repo is public with 0 forks, so this is clean.

1. **Strip repo links from the product** (also done in the new frontend, but do it now in the old one so nothing leaks before cutover):
   - `docs/assets/app.js`: remove "Fork it on GitHub ↗" (footer colophon), "This edition's raw source ↗" (footer list), and the `[Raw source](...)` line in the Markdown download.
   - `config/site.json`: delete `repo`. Keep `curator.github` (your profile) and `curator.linkedin`.
   - `scripts/validate_editions.py`: drop whatever reads/checks `repo`.
   - Delete `scripts/reset_for_fork.sh`.
   - `README.md`, `SETUP.md`: rewrite as private, internal docs (no "fork this", no setup-your-own copy).
2. **Pick the new hosting and deploy there first** (section 9), confirm it serves, *then* flip the repo private. Flipping first takes the site down, because GitHub Pages stops on the free plan.
3. **Keep the old URL alive.** `shubhamcodess.github.io/everything-tech-newsletter/` dies when the repo goes private. Rename the private repo (e.g. `everythingtech`), then create a new tiny **public** repo named `everything-tech-newsletter` containing only:
   - `index.html` with a meta-refresh + `rel=canonical` to the new domain, preserving `?d=` (a two-line script maps `?d=2026-10-21` → `/news/2026-10-21`).
   - `feed.xml` with one final item: "EverythingTech has moved to <new url>", plus the new feed URL.
4. Confirm the Claude Code routine still has access (it authenticates through the GitHub app, which works on private repos) and that `auto-merge-routine.yml` still runs.
5. Turn on branch protection for `main` (required CI check) if it isn't already, so auto-merge has something to wait for.

---

## 3. URLs

### 3.1 The pattern

**Home is `/`. Each section gets one short top-level folder. Each issue lives inside its own section, at its date.** Browsing across sections happens in `/archive`.

```
/<section>                     latest issue of that section
/<section>/<issue-key>         one past issue, permanent URL
/<section>/archive             that section's own archive
/archive/...                   all sections together, by month and by day
```

Nothing dated sits directly under `/` (no `/2026-11-29`): a day can have a News edition *and* a Repos issue, so a bare date would be ambiguous, and it would clash with future pages.

### 3.2 Full map

```
/                               Home: front page of everything, today
/home                           301 -> /   (one canonical home, no duplicate)

/news                           Today's paper (latest edition)
/news/2026-11-29                One edition, permanent
/news/2026-11-29#s-4            One story in it (per-story pages come after launch)
/news/archive                   News editions only, by month

/repos                          Latest repo picks (every 2 days)
/repos/2026-11-28               One issue
/repos/archive

/models                         This week's releases + the 90-day model tracker
/models/2026-w48                One weekly issue (ISO week, lowercase)
/models/archive

/archive                        Everything, newest month first, filter chips per section
/archive/2026-11                One month, all sections
/archive/2026-11-29             One day: everything published that day, all sections

/about                          How it works, sources, principles, contact
/about/stats                    Stats for nerds
/privacy

/feed.xml                       All sections
/news/feed.xml  /repos/feed.xml  /models/feed.xml
/latest.json                    Latest news edition (kept for existing users)
/sitemap.xml  /robots.txt  /llms.txt  /404
```

A future section follows the same shape with no new rules: `/papers`, `/papers/2026-11-29`, `/papers/archive`, and it shows up in `/archive` and `/feed.xml` automatically, because all of this comes from `config/modules.json`.

### 3.3 Naming rules

- Section paths are one short plural noun, lowercase: `/models`, not `/models-release` or `/model-releases`. Short reads better in the nav, in shared links and on a phone. The page title can still say "Model releases".
- Issue keys: `YYYY-MM-DD` for daily and every-N-days sections, `YYYY-wNN` for weekly ones. A key never changes once published, so links never break.
- No trailing-slash ambiguity: pages are written as `<path>/index.html`, and Cloudflare serves `/news/2026-11-29` and `/news/2026-11-29/` as the same page. All internal links omit the slash.

### 3.4 "Latest" vs permanent pages

- `/news` and `/news/<today>` are built from the same template with the same data, so they look identical.
- `/news` carries `<link rel="canonical" href="/news/<today>">`, so search engines and share cards always point at the permanent URL.
- The "Copy link" and share actions always copy the dated URL, so a link shared today still opens today's paper next month.
- The newer/older arrows on an issue page move within that section. The date picker opens that section's archive month.

### 3.5 Days a section didn't publish

Rule: **any link or URL for a date always lands on that section's issue that was current on that date** (the latest one published on or before it). Never an empty page, never a 404.

- Links the build writes (archive day pages, Home rails, the "Repos" link next to a News edition) already point straight at the right issue, e.g. the 2026-11-29 News page links to `/repos/2026-11-28`.
- URLs someone types or edits by hand, like `/repos/2026-11-29` on a day Repos didn't run: the build writes a `_redirects` line for every gap day (`/repos/2026-11-29 /repos/2026-11-28 302`), so the browser lands on the 28th and the address bar shows the real issue. Weekly sections work the same way: `/models/2026-11-26` goes to `/models/2026-w48`.
- The issue page then says when it was published ("Published Sat 28 Nov · next issue Mon 30 Nov"), so nobody mistakes an older issue for a fresh one.
- Dates before a section launched go to that section's first issue. Dates in the future go to its latest issue.

### 3.6 How it maps to files

Static files on disk, no server logic:

```
dist/index.html
dist/news/index.html                  (latest)
dist/news/2026-11-29/index.html
dist/news/archive/index.html
dist/archive/2026-11/index.html
dist/archive/2026-11-29/index.html
dist/models/2026-w48/index.html
...
```

Redirects (`/home`, legacy URLs) live in one `_redirects` file. Legacy `/?d=2026-10-21` -> `/news/2026-10-21` is handled by a tiny inline script on `/`, because `_redirects` can't match query strings.

---

## 4. Multi-module architecture

The core idea: **a module is a kind of recurring issue** (News daily, Repos every 2 days, Models weekly). Everything that differs between modules lives in a small, named set of places. Everything else (navigation, archive, feeds, sitemap, home cards, stats) is generic and driven by a registry.

### 4.1 Registry: `config/modules.json`

```json
{
  "modules": [
    {
      "id": "news", "title": "News", "path": "/news", "enabled": true,
      "cadence": { "kind": "daily", "time": "08:30" },
      "key": "date",
      "item_noun": ["story", "stories"],
      "description": "The daily paper: the stories that matter, read in full and rewritten in plain words."
    },
    {
      "id": "repos", "title": "Repos", "path": "/repos", "enabled": false,
      "cadence": { "kind": "every_n_days", "n": 2, "time": "09:30", "anchor": "2026-12-01" },
      "key": "date",
      "item_noun": ["repo", "repos"],
      "description": "Open-source repositories gaining real traction, and why."
    },
    {
      "id": "models", "title": "Models", "path": "/models", "enabled": false,
      "cadence": { "kind": "weekly", "weekday": "MON", "time": "10:30" },
      "key": "isoweek",
      "item_noun": ["model", "models"],
      "description": "Every notable model release of the week, frontier and open-weights."
    }
  ]
}
```

Python and the web app both read this file. The header nav, footer sitemap, archive filters, home rails, feeds and "next issue" times are all generated from it.

### 4.2 Content layout (source of truth, committed)

```
content/
  news/2026-11-29/edition.md        # moved from editions/ (git mv, history kept)
  repos/2026-11-28/issue.md
  models/2026-w48/issue.md
state/
  seen.json                         # moved from data/seen.json (news dedupe)
  repos_seen.json                   # repo -> dates featured
  repo_stars/2026-11-28.json        # star snapshots, for velocity + sparklines
  models_seen.json                  # model id -> first seen
```

Markdown stays the durable record (diff-able, readable on GitHub, already parsed and validated by our scripts).

### 4.3 The data contract, v2

Keep `PublishedEdition` (v1) exactly as is so no old edition needs rewriting. Add a thin generic envelope that every module's build output uses:

```python
class IssueEnvelope(BaseModel):
    schema_version: Literal[2] = 2
    module: Literal["news", "repos", "models"]
    key: str                 # "2026-11-29" or "2026-w48"
    number: int              # issue number within the module
    published_at: str        # ISO timestamp
    title: str               # lead headline / "Week 48" etc.
    summary: list[str]       # The Brief for news; 1-3 lines for others
    stats: dict[str, int]    # pipeline funnel numbers (feeds /about/stats)
    items: list[NewsStory] | list[RepoPick] | list[ModelRelease]
```

New item models in `scripts/edition_model.py` (or split into `scripts/models/` once it grows): `RepoPick` and `ModelRelease` (fields in sections 6 and 7).

**One source of truth for types:** the Pydantic models. Templates receive validated model objects, never raw dicts, and Jinja's `StrictUndefined` makes a missing or misspelled field a build error. `scripts/export_schema.py` keeps publishing `schema/*.schema.json` for anyone consuming the JSON feeds.

### 4.4 Build-time data step

`scripts/build_site.py` becomes the whole site build:
- reads `content/<module>/*/` for every enabled module, parses + validates with the existing Markdown parsers and Pydantic models;
- renders every page through `site/templates/` into `dist/` (gitignored);
- copies `site/static/` (CSS, JS modules, icons, fonts) into `dist/assets/`, with a content hash in each file name for caching;
- writes `feed.xml` per section and overall, `sitemap.xml`, `robots.txt`, `llms.txt`, `latest.json`, and a JSON copy of each issue;
- **no longer prunes anything** and **no longer writes into `docs/`**.

`python scripts/build_site.py --serve` builds and serves `dist/` locally on port 8000, rebuilding when a template, style or content file changes (stdlib `http.server` plus a file-mtime poll, no extra dependency).

`docs/` is deleted at cutover. Built output is never committed again.

Layout:

```
site/
  templates/
    base.html                   head, SEO tags, theme boot, app bar, footer
    pages/  home.html  news_edition.html  repos_issue.html  models_issue.html
            archive_month.html  about.html  stats.html  404.html
    macros/ shell.html  story.html  news.html  repos.html  models.html  archive.html  ui.html
  static/
    css/    tokens.css (ported verbatim)  base.css  header.css  footer.css  story.css
            news.css  archive.css  repos.css  models.css  ...
    js/     main.js (imports the rest)  theme.js  filters.js  expand.js  shortcuts.js
            popover.js  ticker.js  masonry.js  progress.js  fab.js  download-md.js
    fonts/  self-hosted woff2 subsets
```

### 4.5 Adding a module later: the checklist

1. Entry in `config/modules.json` (`enabled: false`).
2. Item model in Pydantic + parser for its Markdown format; regenerate schemas.
3. Fetcher(s) in `scripts/<module>/` and a candidates builder.
4. A routine playbook `routines/<module>.md` and a scheduled routine.
5. One macro file `site/templates/macros/<module>.html` (its item card), one page template `site/templates/pages/<module>_issue.html`, and optionally `site/static/css/<module>.css`.
6. Flip `enabled: true`. Nav, archive, feeds, sitemap, home rail and stats pick it up automatically.

---

## 5. Frontend design

### 5.1 Principles

- Same tokens, fonts and box style. The structure changes, the look doesn't.
- The paper is the hero, not the chrome. First screen on desktop should show the lead story's headline and the start of The Brief.
- Every fact appears once. The date lives in one place per page.
- Tools float or tuck away; the header is for identity and navigation only.
- Mobile is designed first, not squeezed.

### 5.2 App shell (every page)

**Sticky app bar**, 56 px desktop / 52 px mobile, `--bg` with a 1 px `--line` bottom rule and a light backdrop blur:

```
Desktop
┌───────────────────────────────────────────────────────────────────────────┐
│ ▣ EverythingTech_      News   Models   Repos   Archive          ☾   ⋯   │
└───────────────────────────────────────────────────────────────────────────┘
  ▔▔▔▔▔▔▔▔ reading progress (2 px, accent) along the bottom edge on article pages

Mobile
┌─────────────────────────────────────────┐
│ ▣ EverythingTech_                ☾   ☰ │
├─────────────────────────────────────────┤
│  News   Models   Repos   Archive        │  ← tab row; slides away on scroll down,
└─────────────────────────────────────────┘    back on scroll up
```

- Logo (chip + small wordmark, ~20 px type): click goes to `/`; on `/` it scrolls to top.
- Primary nav from the registry, active section underlined in `--accent`.
- Right side: theme toggle (icon only, `t`) and an overflow menu `⋯` containing: RSS feeds, Download this edition (.md), Keyboard shortcuts (`?`), About, Stats for nerds.
- Removed from the header entirely: Older/Newer, date, story count, Top, How it works, RSS, Vol./No., Printed at, clock, curator line.

**Floating actions** (bottom-right, 44 px touch targets, appear after 600 px of scroll, hide while scrolling down on mobile):
- Back to top (`↑`).
- On news pages only: a compact "filter" button that opens the topic/signal filter sheet, so filters stay reachable deep in the page.

**Footer** (section 5.7).

### 5.3 Home `/`

```
┌ nameplate (modest: clamp(32px, 5vw, 56px)) ──────────────────────────────┐
│ EverythingTech_     all at once. daily tech worth reading, over coffee     │
│ Sunday 29 November 2026 · News updated 08:31 IST                          │
└───────────────────────────────────────────────────────────────────────────┘
┌ Lead story (from today's News) ─────────────┐ ┌ The Brief ───────────────┐
│ kicker · headline · dek · first paragraph   │ │ 5 bullets                │
│ Read the full edition →                      │ └──────────────────────────┘
└─────────────────────────────────────────────┘ ┌ Models this week ────────┐
┌ More must-reads (3 cards) ──────────────────┐ │ 3 releases, frontier/open│
└─────────────────────────────────────────────┘ ├ Trending repos ──────────┤
                                                 │ top 5, star deltas       │
                                                 └──────────────────────────┘
┌ From every section: one card per enabled module ─────────────────────────┐
│ News No. 058 · today     Repos No. 012 · 2 days ago    Models W48 · Mon   │
│ next: tomorrow 08:30     next: Tue 09:30               next: Mon 10:30    │
└───────────────────────────────────────────────────────────────────────────┘
```

Disabled modules simply don't render their rail. Home is the only page with a nameplate.

### 5.4 News edition page `/news`, `/news/<date>`

**Edition header** replaces masthead + top bar + edition line:

```
NEWS                                                     (section kicker, mono, small)
‹  Sunday, 29 November 2026  ›                           (H1; arrows = older/newer edition,
                                                          the date itself opens the date picker)
No. 058 · 23 stories · 4 must-read · 23 min    ⓘ         (one quiet mono line)
```

- `ⓘ` opens an **Edition details** popover: printed at, next edition countdown, sources up (e.g. 45/47), the fetched → shortlisted → read in full → printed funnel, "~6h of original reading distilled to 23 min", link to `/about/stats`. This is where the Machine room, Printed at, Next edition and Vol./No. details go.
- Date picker popover: a small month calendar with dots on days that have an edition, plus "Today".
- On an archived edition, a slim notice under the header: "Archived edition. Today's paper →".
- **Live Wire** becomes a thin, full-bleed headline strip directly under the edition header (not sticky), 32 px tall, pauses on hover/focus, has a pause button, and is static (a scrollable row) under `prefers-reduced-motion`. It's part of the header area but no longer competes with the nameplate.

Below that, the existing body, unchanged in spirit: lead + The Brief (Machine room removed from the sidebar), filters bar (topics + signals), Must-reads, The Wire (masonry, "more" button), In Brief.

Two changes to how the body behaves (decided after trying a uniform-card layout and rejecting it; the criss-cross masonry stays):
- **Balanced column bottoms.** After the masonry places cards, each shorter column is topped up until its bottom meets the tallest one: first by showing a card's Takeaways where they fit whole, then by revealing more lines of its text (the card already carries every paragraph, clamped). Only what is left under about one line becomes empty space. Works for any number of cards; nothing to tune per edition.
- **Compact lead, no hero.** The lead shows its first two paragraphs and a "Full story" button, so it ends about level with The Brief. The full-width first must-read is gone: all must-reads are equal cards in the 3-column masonry.
- **No in-place Expand.** "Full story" (or `e`, or a `#s-N` link, or a Live Wire headline) opens the full write-up in a reading panel: a drawer from the right on desktop, a full-screen sheet on phones, with prev/next (`j`/`k`), copy link and read-at-source. Cards never change height, so the grid never reflows. Each story's full text ships in the page as a `<template>`, so the panel needs no network.

Mobile: filters collapse into a horizontally scrollable pill row plus the floating filter sheet; masonry falls to one column; lead image goes above the headline.

### 5.5 Archive `/archive`

- Module filter chips (All / News / Models / Repos) from the registry, and a month navigator (‹ November 2026 ›).
- Grouped by month, newest first, each month collapsible; current month open.
- One card component per module type: News card (date, No., lead headline, counts), Repos card (top 3 repo names), Models card (week, headline releases).
- Optional calendar heat-strip per month showing which days had which sections.
- Static pages per month (`/archive/2026-11`) so it stays fast with years of history.
- A day page (`/archive/2026-11-29`) answers "what did EverythingTech look like that day", one block per section:
  - **News:** that day's edition.
  - **Repos / Models:** the issue that was *current* that day, meaning the latest one published on or before that date, labelled "Published Sat 28 Nov" or "Week 48, published Mon 23 Nov". Sections that run less often than daily still show up on every day page, and you're never sent to an empty slot.
  - A section that hadn't launched yet by that date is simply left out.
  - Each block links to the issue's permanent page (`/repos/2026-11-28`, `/models/2026-w48`).
- Clicking a day in the calendar strip opens its day page. The strip marks the days each section actually *published* (dots in the section colour), so you can see the different frequencies at a glance.
- Each section also has its own archive (`/news/archive`, `/repos/archive`, `/models/archive`), built from the same month-group template with the filter fixed to that section.
- The old slide-out drawer goes; the date picker on edition pages covers quick jumps.

### 5.6 About `/about` and Stats `/about/stats`

- **About:** what EverythingTech is, the pipeline in five steps (the current "How it works" dialog, as a page), editorial principles (no copying, every word rewritten, links to sources, no ads, no trackers), the source list (from `config/sources.json`, grouped by type), curator card linking to your GitHub profile and LinkedIn, contact.
- **Stats for nerds:** per-module funnel for the latest issue, a 30-day chart of stories per day and sources up, source health table (last ok / last failure), reading-time distilled per day. Built entirely from the `stats` in each issue, no runtime calls.

### 5.7 Footer

```
┌───────────────────────────────────────────────────────────────────────────┐
│ ▣ EverythingTech_                  Sections     Subscribe       About     │
│ all at once.                       News         RSS: all        How it    │
│ A daily tech paper, read in        Models       RSS: News         works   │
│ full and rewritten in plain words. Repos        RSS: Models     Stats     │
│                                    Archive      RSS: Repos      Privacy   │
│ curated by Shubham Prakash  [gh] [in]           JSON                       │
├───────────────────────────────────────────────────────────────────────────┤
│ © 2026 EverythingTech · Printed daily at 08:30 IST · No ads, no trackers  │
└───────────────────────────────────────────────────────────────────────────┘
```

Collapses to stacked accordions on mobile. Columns come from the registry. No repo links anywhere.

### 5.8 Component inventory (Jinja macros + JS modules)

```
macros/shell.html     app_bar(active), nav_tabs(modules, active), overflow_menu(), footer(modules), skip_link()
macros/ui.html        box(), kicker(), pill(), section_head(), icon(name), time_ago(ts), popover(id), dialog(id)
macros/story.html     story_card(s, n, variant)  variants: lead | hero | feature | wire | brief
                      takeaways(s), sources(s), story_image(s)
macros/news.html      edition_header(ed, prev, next), edition_details(ed), live_wire(stories),
                      brief(ed), filter_bar(ed)
macros/repos.html     repo_card(r), star_sparkline(points)        (inline SVG, drawn at build)
macros/models.html    model_card(m), model_table(models), access_badge(m)
macros/archive.html   month_group(month, issues), issue_card(issue)  (dispatches per module)
macros/home.html      nameplate(site), module_rail(module, issue), section_status(module, issue)

js/ (each enhances markup that is already there; does nothing if its element is absent)
  theme.js  filters.js  expand.js  shortcuts.js  popover.js  ticker.js
  masonry.js  progress.js  fab.js  copy-link.js  download-md.js  toast.js
```

Styles: tokens ported verbatim from `app.css` into `tokens.css`; one CSS file per area, prefixed class names (`.story-*`, `.ed-*`, `.repo-*`) so files don't collide. No CSS framework; the current hand-written CSS is the design system.

Fonts: download the three families once as woff2 subsets into `site/static/fonts/` instead of loading Google Fonts (faster first paint, no third-party request, matches "no trackers").

### 5.9 Interactivity carried over

Theme toggle (system default, remembered), keyboard shortcuts (`j/k`, `o`, `e`, `c`, `[ ]`, `t`, `?`, `esc`, `/` later for search), expand/collapse, copy story link, download edition as Markdown (without raw-source line), filters with URL state (`?topic=Security&signal=must-read`), reading progress, back to top, toast. Each is a small vanilla JS module enhancing static HTML, all keyboard accessible. Without JS the page still reads fully: all text is in the HTML, collapsed cards use `<details>`.

---

## 6. Repos module (every 2 days)

**Goal:** 10-15 repositories gaining real traction, each with a written "what it is / why now / try it if".

**Fetch** (`scripts/repos/fetch.py`, all keyless except an optional `GITHUB_TOKEN` for rate limits):
- GitHub Trending, daily + weekly, overall and for Python, TypeScript, Rust, Go (extend `fetch_github_trending.py`).
- GitHub Search API: `created:>{14 days ago} stars:>100 sort:stars`, and `pushed:>{2 days} stars:>500 sort:stars`.
- GitHub links in the last 2 days of HN / Reddit / Show HN items (reuse `data/raw_latest.json` from the news run).
- For each candidate: stars, forks, language, topics, license, created, last push, open issues, README first ~2,000 chars.
- Star snapshot written to `state/repo_stars/<date>.json`; **stars gained since the last snapshot** is the main ranking signal (trending pages alone are noisy).

**Candidates** (`scripts/repos/build_candidates.py` → `data/repo_candidates.md`): drop forks, awesome-lists, archived repos, repos featured in the last 14 days (unless stars gained > 3× the previous delta, then tag `STILL CLIMBING`), obvious spam.

**Routine playbook** `routines/repos.md`: pick 10-15, rank, write each pick, `python scripts/repos/publish.py`.

**Draft format** (`data/repos_draft.md`):

```markdown
# Summary
- 1-3 bullets on what's trending this round.

# Repos

## owner/name
- category: AI Agents          (from config/repo_categories.json)
- signal: must-try | worth-a-look | notable
> One sentence: what it is, in plain words.

Why it's trending now (1-2 short paragraphs, from the README and the discussion).

**Try it if**
- concrete situations where it's useful
```

**Item model `RepoPick`:** `repo`, `url`, `category`, `signal`, `what` (dek), `why` (body), `try_if`, `language`, `stars`, `stars_gained`, `forks`, `license`, `created_at`, `topics`, `discuss_url` (if from HN), `still_climbing: bool`. Same anti-copy validator as news.

**UI `/repos`:** ranked cards with language dot, stars + "+1.2k in 2 days", 30-day star sparkline (from snapshots), license, category; filter by category and language.

---

## 7. Models module (weekly, Mondays)

**Goal:** every notable model released in the past week, split into **Frontier / proprietary** and **Open-weights**, plus a running **model tracker** table.

**Fetch** (`scripts/models/fetch.py`):
- OpenRouter models API (public JSON, no key): new model ids with `created` timestamps, provider, context length, modalities, price per 1M tokens in/out. Best single signal for "what became available this week".
- Hugging Face Hub API: models created in the last 7 days from a watch-list of orgs (`config/model_orgs.json`: meta-llama, mistralai, Qwen, deepseek-ai, google, microsoft, nvidia, allenai, ...) plus trending models above a likes threshold; read license, parameter count, model card first ~2,000 chars.
- Lab announcement feeds already in `config/sources.json` (OpenAI, Anthropic, Google DeepMind, Meta AI, Mistral, ...).
- The week's News stories with topic `AI` (reuse, so the paper and the module agree).
- Later: benchmark snapshots (LMArena, Artificial Analysis), if a stable source exists.

**Candidates:** group by model family (e.g. one entry for "Qwen4-32B/72B/235B"), drop fine-tunes and quantizations of others unless they're trending hard, drop anything already in `state/models_seen.json`.

**Draft format** (`data/models_draft.md`):

```markdown
# Summary
- 2-4 bullets: the week in models.

# Models

## Model name (family)
- lab: Qwen
- kind: open-weights | frontier
- access: api | weights | both | preview
- signal: headline | notable
> One sentence: what it is and what's new about it.

What changed vs the previous version, what it's good at, notable numbers (1-3 paragraphs).

**Use it for**
- concrete fits
```

Facts that come from APIs (context window, prices, params, license, links) are filled in by the publish script, not written by the LLM, same as links/authors are today.

**Item model `ModelRelease`:** `name`, `family`, `lab`, `kind`, `access`, `signal`, `released_at`, `modalities`, `params`, `context`, `price_in`, `price_out`, `license`, `links` (announcement, model card, HF, OpenRouter), `what`, `body`, `use_for`.

**UI `/models`:** "This week" with Frontier and Open-weights columns of ModelCards; below it the **Model tracker**: a sortable, filterable table of every model from the last 90 days of issues (built at compile time across issues), columns lab, kind, released, context, price, license.

---

## 8. Routines and the pipeline

**One routine per module**, staggered so they never push at the same time, each touching only its own `content/<module>/` and `state/` files (so their PRs never conflict):

| Routine | Schedule (IST) | Playbook |
|---|---|---|
| News | daily 08:00 | `routines/news.md` |
| Repos | every 2nd day 09:30 | `routines/repos.md` |
| Models | Mondays 10:30 | `routines/models.md` |

Each routine is independent: its own schedule, its own playbook, its own fetchers, its own `content/<module>/` and `state/` files, its own commit (`repos: 2026-11-28`, `models: 2026-w48`) and PR. One failing or being skipped never affects the others; the site just keeps showing that section's last issue. Changing a frequency is a change to `config/modules.json` plus the routine's schedule, nothing else.

A shared `scripts/due.py <module>` exits early ("not due today") for the every-2-days routine if the schedule can't express it exactly, so the cadence lives in `config/modules.json`, not in the scheduler.

**CLAUDE.md** becomes short: what the project is, the shared rules (untrusted article text, never write your own scripts, scope, writing standards), and "follow the playbook for your module". Today's steps move into `routines/news.md` almost verbatim, with these changes:
- step 7 `publish_edition.py` validates and writes `content/news/<date>/edition.md` + `state/seen.json`; it **no longer builds the site**;
- step 8 commits `content/` and `state/` only.

The writing guidance is shared (`routines/WRITING.md`) so all three modules hold the same bar.

**Flow:**

```
Routine (Claude) ─► commit content/ + state/ ─► push main or PR (claude/*)
                                                    │
         PR: ci.yml (validate + web build + e2e) ───┤──► Cloudflare preview URL
                                     auto-merge ◄───┘
push to main ─► deploy.yml: build_site.py ─► dist/ ─► wrangler pages deploy ─► live
```

---

## 9. CI/CD

**`ci.yml`** (PRs and pushes):
1. Python: install, validate config JSON, unit tests (existing goldens + new module parsers), `export_schema.py --check`.
2. Fetcher smoke test (keep, but only when `scripts/**` or `config/sources.json` changes, so routine PRs don't depend on 47 external sites being up).
3. `python scripts/build_site.py` → validates every issue of every module and renders `dist/`.
4. HTML check: every page in `dist/` parses, has a title, canonical and no `{{` left over (a small Python test).
5. Playwright smoke (`pytest-playwright`, the Python flavour, so no Node in the repo): Home, latest News, one archived edition, Archive, About at 375 px and 1440 px, light and dark; no console errors; axe accessibility scan (`axe-playwright-python`) with zero serious violations.
6. Link check on the built site for internal links (lychee, offline mode).
7. Upload `dist/` and deploy a Cloudflare preview for the PR; post the URL as a PR comment.

**`deploy.yml`** (push to `main`, paths `content/**`, `site/**`, `config/**`, `scripts/**`): step 3, then `cloudflare/wrangler-action` deploys `dist/`. `concurrency: deploy` so two merges never race.

**`auto-merge-routine.yml`:** unchanged.

Secrets: `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`, optional `GITHUB_TOKEN` scope for repo fetches.

---

## 10. Production quality bar

**SEO and sharing**
- Per-page `<title>`, description, canonical, Open Graph + Twitter tags (edition pages use the lead headline + dek).
- Build-time OG images per issue rendered with Pillow (Python) from a fixed layout: logo, date, lead headline, in the paper's colours.
- JSON-LD: `NewsArticle` per story on edition pages, `ItemList` for repos/models, `WebSite` on home.
- `sitemap.xml`, `robots.txt`, `llms.txt` (closes #47).

**Performance budgets** (enforced by Lighthouse CI on the PR preview): Performance ≥ 95 mobile, LCP < 1.8 s on 4G, CLS < 0.05, JS < 25 KB gzip on news pages, fonts subset + `font-display: swap`, images lazy with explicit dimensions.

**Accessibility:** WCAG 2.2 AA contrast in both themes (tokens already aim for this; verify), visible focus, skip link, all popovers/dialogs keyboard-trapped and `esc`-closable, ticker pausable, `prefers-reduced-motion` respected, 44 px touch targets.

**Security headers** (`site/static/_headers`, copied to `dist/`): strict CSP (self + image hosts), HSTS, `X-Content-Type-Options`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`. Hashed assets `Cache-Control: immutable`; HTML and feeds short cache.

**Images:** story images are hot-linked from publishers. Keep that (re-hosting raises copyright questions), but add `referrerpolicy="no-referrer"`, `loading="lazy"`, `decoding="async"`, fixed aspect boxes, and a styled fallback when an image 404s.

**Legal pages:** Privacy (what's collected: nothing, or cookie-less analytics if enabled), and an editorial note (summaries are original writing, every story links to its sources, takedown contact).

**Operations:** an uptime check on `/` and `/news/feed.xml` (Cloudflare health check or a free UptimeRobot monitor); a "stale content" CI job that fails loudly if News hasn't published in 30 h.

---

## 11. Migration and cutover

1. Build 2.0 on branch `v2` with `site/` alongside the old `docs/`. Old site keeps serving the whole time.
2. `git mv editions content/news`, `git mv data/seen.json state/seen.json`; update scripts and the routine playbook in the same PR so the next morning's run lands in the new place.
3. Parity check: for every existing edition, the new `/news/<date>` page shows the same stories, order, signals and sources (Playwright test iterates the index).
4. Deploy `v2` to Cloudflare under its `*.pages.dev` URL; review on phone and desktop.
5. Point the domain at Cloudflare Pages.
6. Merge `v2` → `main`; delete `docs/`, `build_site.py`'s docs-writing code, and the old template.
7. Set up the redirect repo (section 2.3), then flip the main repo private.
8. Watch the next morning's routine end to end.

---

## 12. Schedule (launch week of 2026-12-07)

| Day | Work | Done when |
|---|---|---|
| **1** (Mon 30 Nov) | Sign off section 1. Privacy cleanup (2.1). Add `jinja2`, scaffold `site/templates` + `site/static`, port tokens + fonts, `base.html`, app bar, footer, `--serve` mode. Registry file. Cloudflare project + `deploy.yml` deploying a hello page. | Preview URL serves the empty shell in both themes |
| **2** | Build step (`build_site.py` renders pages from validated models, envelope). `git mv` to `content/` + `state/`, update routine playbook. News edition page: EditionHeader, StoryCard variants, Brief, Masonry, LiveWire. | `/news/<date>` renders every existing edition, parity test green |
| **3** | Filters, expand, shortcuts, theme, progress, FAB, popovers (Edition details, date picker), Markdown download. Mobile pass. | Feature parity with today's site on 375 px and 1440 px |
| **4** | Home, Archive (month groups + module chips), About, Stats, 404, feeds, sitemap, SEO, OG images, `_headers`, legacy `?d=` redirect. | Lighthouse ≥ 95, axe clean, all pages live on preview |
| **5** | Repos module: fetcher, candidates, playbook, publish, parser, UI. First real issue generated by a routine run. | `/repos` live behind flag with a real issue |
| **6** | Models module, same steps. First real issue. | `/models` live behind flag with a real issue |
| **7** | Domain, cutover (section 11), redirect repo, go private, enable modules that are ready. Buffer day. | Launch |

If days 5-6 slip, launch with News only and the two modules flagged off; they go live the following week without touching the shell.

---

## 13. After launch (backlog, in rough order)

1. Per-story pages `/news/<date>/<slug>` with their own OG image (makes sharing and #15 share cards natural).
2. Static search with Pagefind (`/` shortcut), across all modules.
3. Email edition (Buttondown or Resend), one daily send from the same content.
4. Topic pages `/topics/security` aggregating stories across days.
5. Per-story AI actions (#14), voice briefing (#54), eval suite (#13), plain-API runner (#11), AGENTS.md (#10).

---

## 14. Risks

| Risk | Mitigation |
|---|---|
| A week is tight for shell + 2 new modules | Modules are flagged; News-only launch is a complete product |
| Routine breaks on the `content/` move | Move + playbook update in one PR, dry-run the routine on the `v2` branch before merge |
| Smaller routine model struggles with three playbooks | One playbook per routine, each as short as today's CLAUDE.md steps; shared rules referenced, not repeated |
| External APIs (OpenRouter, HF, GitHub) change or rate-limit | Each fetcher fails soft and logs; module skips its issue rather than publishing thin content |
| Old links/RSS subscribers lost | Redirect repo + final RSS item; `?d=` mapping |
| Hot-linked images break or leak reader IPs | `no-referrer`, fallbacks; revisit image proxy post-launch |

---

## 15. What I need from you

1. **D1** Python + Jinja2 templates, plain CSS, vanilla JS modules, every page rendered at build.
2. **D2** Cloudflare Pages (or GitHub Pro + GitHub Pages).
3. **D3** Launch scope as proposed.
4. Section names (News / Models / Repos) or alternatives.
5. Whether you want a clickable prototype of the new header + edition page first (half a day, on the preview URL) before the full build.
