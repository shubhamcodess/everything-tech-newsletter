"""GitHub: everything trending, from GitHub itself. No LLM.

    python scripts/fetch_github.py            writes data/github.json
    GITHUB_TOKEN=... python scripts/...       optional; raises the API rate limit

What it collects (config/github.json says which topics and release areas to follow):
  trending      github.com/trending, today / this week / this month
  breakouts     repos created in the last 30 days with the most stars (search API)
  topics        new repos rising in each watched topic (search API)
  releases      releases from the last 7 days of repos chosen daily: the most-starred
                repos active this week in each release area, plus trending and breakouts
  curator       the curator's profile and top public repos, with stars, forks,
                contributors, merged PRs, closed issues and a year of weekly commits

Security advisories live in scripts/fetch_security.py (the Security desk).

A small history file, data/history/github.json, tracks what's new since the last
run (repos new to trending, releases since yesterday) for the `new` / `day N` badges.

A part that fails is logged in `sources` and left out; the page shows the rest.
Run every morning by .github/workflows/data-refresh.yml, which opens a PR with the result.
"""
import html
import json
import os
import re
import sys
import time
from datetime import datetime, timedelta, timezone
from urllib.parse import unquote
from xml.etree import ElementTree

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "github.json")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
WEB = {"User-Agent": "Mozilla/5.0 (EverythingTech GitHub page)"}
API = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "EverythingTech"}
if TOKEN:
    API["Authorization"] = f"Bearer {TOKEN}"
SEARCH_PAUSE = 2.2 if TOKEN else 6.5   # search API: 30/min with a token, 10/min without


def get(url, headers=WEB, tries=3, **kw):
    for attempt in range(tries):
        try:
            r = requests.get(url, headers=headers, timeout=30, **kw)
            if r.status_code == 202 and attempt < tries - 1:   # stats being computed: ask again
                time.sleep(2)
                continue
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt == tries - 1:
                raise
            time.sleep(1.5)


def api(path, **params):
    return get("https://api.github.com" + path, headers=API, params=params)


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def num(s):
    return int(re.sub(r"[^\d]", "", s or "0") or 0)


# ---------- github.com pages ----------

def trending(since):
    page = get("https://github.com/trending", params={"since": since}).text
    out = []
    for block in page.split('<article class="Box-row">')[1:]:
        m = re.search(r'<h2[^>]*>\s*<a[^>]*href="/([\w.-]+/[\w.-]+)"', block)
        if not m:
            continue
        desc = re.search(r'<p class="col-9[^"]*">(.*?)</p>', block, re.S)
        lang = re.search(r'itemprop="programmingLanguage">([^<]+)<', block)
        color = re.search(r'repo-language-color" style="background-color: (#[0-9a-fA-F]+)', block)
        stars = re.search(r'href="/[^"]+/stargazers"[^>]*>.*?</svg>\s*([\d,]+)', block, re.S)
        forks = re.search(r'href="/[^"]+/forks"[^>]*>.*?</svg>\s*([\d,]+)', block, re.S)
        gained = re.search(r"([\d,]+) stars (today|this week|this month)", block)
        repo = m.group(1)
        out.append({"repo": repo, "owner": repo.split("/")[0], "name": repo.split("/")[1], "url": f"https://github.com/{repo}",
                    "what": text(desc.group(1)) if desc else "", "language": lang.group(1).strip() if lang else "",
                    "color": color.group(1) if color else "", "stars": num(stars.group(1)) if stars else 0,
                    "forks": num(forks.group(1)) if forks else 0, "gained": num(gained.group(1)) if gained else 0})
    return out


def release_candidates(areas, extra, today):
    """Repos to check for releases, chosen fresh each day: the most-starred repos in
    each area's topics that were pushed this week, plus today's trending/breakouts."""
    since = (today - timedelta(days=7)).isoformat()
    out, seen = {}, set()
    for area, topics_ in areas.items():
        for t in topics_:
            for r in search(f"topic:{t} stars:>3000 pushed:>{since}", 6):
                if r["repo"] not in seen:
                    seen.add(r["repo"])
                    out.setdefault(area, []).append(r["repo"])
    for r in extra:
        if r["repo"] not in seen:
            seen.add(r["repo"])
            out.setdefault("Trending", []).append(r["repo"])
    return out


def releases(watch, today):
    out = []
    ns = {"a": "http://www.w3.org/2005/Atom"}
    cutoff = (today - timedelta(days=7)).isoformat()
    for category, repos in watch.items():
        for repo in repos:
            try:
                feed = ElementTree.fromstring(get(f"https://github.com/{repo}/releases.atom").content)
            except Exception:
                continue
            entries = feed.findall("a:entry", ns)[:15]
            # the newest real release: skip nightly / canary builds; rc, alpha and beta are kept but flagged
            def label(e):
                link = e.find("a:link", ns)
                return e.findtext("a:title", "", ns) + " " + (link.get("href") if link is not None else "")
            stable = [e for e in entries if not re.search(r"nightly|canary|insiders|snapshot|staging|edge", label(e), re.I)]
            for entry in (stable or entries)[:1]:
                title = entry.findtext("a:title", "", ns).strip()
                updated = entry.findtext("a:updated", "", ns)
                link = entry.find("a:link", ns).get("href") if entry.find("a:link", ns) is not None else f"https://github.com/{repo}/releases"
                body = entry.findtext("a:content", "", ns) or ""
                items = [text(li) for li in re.findall(r"<li[^>]*>(.*?)</li>", body, re.S)]
                items = [re.sub(r"\s*\(\s*#?\d+\s*\)|\s*\(\s*[0-9a-f]{7,}\s*\)|\s*\[\s*[0-9a-f]{7,}\s*\]", "", i).strip(" -:") for i in items]
                highlights = [i[:110] + ("…" if len(i) > 110 else "") for i in items if len(i) > 8][:3]
                notes = text(body)
                pre = bool(re.search(r"\b(rc|alpha|beta|dev|preview)\b|-(rc|alpha|beta|dev)", title + link, re.I))
                out.append({"repo": repo, "category": category, "title": title, "date": updated[:10], "url": link, "pre": pre,
                            "highlights": highlights, "changes": len(items),
                            "tag": unquote(link.rsplit("/", 1)[-1]) if "/tag/" in link else title})
    out = [r for r in out if r["date"] >= cutoff]
    out.sort(key=lambda r: r["date"], reverse=True)
    return out


# ---------- REST API ----------

def search(q, n):
    time.sleep(SEARCH_PAUSE)
    items = api("/search/repositories", q=q, sort="stars", order="desc", per_page=n).json().get("items", [])
    return [{"repo": r["full_name"], "owner": r["owner"]["login"], "name": r["name"], "url": r["html_url"],
             "what": r.get("description") or "", "language": r.get("language") or "", "stars": r["stargazers_count"],
             "forks": r["forks_count"], "created": r["created_at"][:10], "pushed": r["pushed_at"][:10],
             "topics": r.get("topics", [])} for r in items]


def breakouts(today):
    rows = search(f"created:>{(today - timedelta(days=30)).isoformat()} stars:>200", 15)
    for r in rows:
        age = max(1, (today - datetime.fromisoformat(r["created"]).date()).days)
        r["age"], r["per_day"] = age, round(r["stars"] / age)
    return rows


def topics(names, today):
    since = (today - timedelta(days=60)).isoformat()
    seen, out = set(), []
    for t in names:
        rows = [r for r in search(f"topic:{t} created:>{since} stars:>150", 8) if r["repo"] not in seen]
        rows = rows[:4]
        seen.update(r["repo"] for r in rows)
        out.append({"topic": t, "repos": rows})
    return out


def count(path, **params):
    """Number of items behind a paginated endpoint, read from the Link header."""
    r = api(path, per_page=1, **params)
    last = re.search(r'[?&]page=(\d+)>; rel="last"', r.headers.get("Link", ""))
    return int(last.group(1)) if last else len(r.json())


def search_count(q):
    time.sleep(SEARCH_PAUSE)
    return api("/search/issues", q=q, per_page=1).json().get("total_count", 0)


def finished(r, today):
    """How production-ready a repo looks: a live site or release, a description,
    real topics, recent work, and stars. Used to pick the curator's showcase."""
    home = r.get("homepage") or ""
    days = (today - datetime.fromisoformat(r["pushed_at"][:10]).date()).days
    return ((3 if home and "github.com" not in home else 2 if "/releases" in home or "/tags/" in home else 0)
            + (1 if r.get("description") else 0) + (2 if len(r.get("topics") or []) >= 5 else 0)
            + (2 if days <= 45 else 1 if days <= 120 else 0) + r["stargazers_count"] + r["forks_count"])


def curator(login, n, exclude, today):
    user = api(f"/users/{login}").json()
    skip = {x.lower() for x in exclude} | {login.lower(), f"{login.lower()}.github.io"}
    repos = [r for r in api(f"/users/{login}/repos", per_page=100, sort="pushed").json()
             if not r["fork"] and not r["archived"] and r["name"].lower() not in skip]
    repos.sort(key=lambda r: (finished(r, today), r["pushed_at"]), reverse=True)
    cards = []
    for r in repos[:n]:
        full = r["full_name"]
        weeks = []
        try:
            weeks = api(f"/repos/{full}/stats/participation").json().get("all", [])[-26:]
        except Exception:
            pass
        cards.append({
            "repo": full, "name": r["name"], "url": r["html_url"], "what": r.get("description") or "", "language": r.get("language") or "",
            "stars": r["stargazers_count"], "forks": r["forks_count"], "topics": r.get("topics", [])[:5],
            "homepage": r.get("homepage") or "", "pushed": r["pushed_at"][:10], "created": r["created_at"][:10],
            "contributors": count(f"/repos/{full}/contributors", anon=1),
            "prs_merged": search_count(f"repo:{full} is:pr is:merged"),
            "issues_closed": search_count(f"repo:{full} is:issue is:closed"),
            "issues_open": search_count(f"repo:{full} is:issue is:open"),
            "weeks": weeks,
        })
    return {"login": login, "name": user.get("name") or login, "avatar": user.get("avatar_url", ""), "url": user.get("html_url", ""),
            "bio": user.get("bio") or "", "followers": user.get("followers", 0), "public_repos": user.get("public_repos", 0),
            "since": (user.get("created_at") or "")[:4], "blog": user.get("blog") or "", "repos": cards}


HISTORY = os.path.join(ROOT, "data", "history", "github.json")


def update_history(trending_daily, releases, today):
    """What's new since the last run: repos new to daily trending (and how many
    days running, for the 'day N' badge) and releases published since yesterday.
    Keeps a small history file of yesterday's state for next time."""
    prev = {}
    if os.path.exists(HISTORY):
        try:
            prev = json.load(open(HISTORY))
        except (ValueError, OSError):
            prev = {}
    prev_daily = set(prev.get("trending_daily") or [])
    prev_streak = prev.get("trending_streak") or {}
    prev_tags = prev.get("release_tags") or {}
    today_s = today.isoformat()

    streak_today = {}
    new_trending = []
    for r in trending_daily:
        n = prev_streak.get(r["repo"], 0) + 1 if r["repo"] in prev_daily else 1
        streak_today[r["repo"]] = n
        r["day"] = n
        if prev and r["repo"] not in prev_daily:
            new_trending.append(r["repo"])

    new_releases, tags_today = [], {}
    for rel in releases:
        tags_today[rel["repo"]] = rel["tag"]
        if prev and prev_tags.get(rel["repo"]) != rel["tag"]:
            new_releases.append({"repo": rel["repo"], "tag": rel["tag"], "url": rel["url"]})

    json.dump({"trending_daily": [r["repo"] for r in trending_daily], "trending_streak": streak_today,
               "release_tags": tags_today, "updated": today_s}, open(HISTORY, "w"), indent=1)
    band = {"new_trending": new_trending[:20], "new_releases": new_releases[:20], "is_first_run": not bool(prev)}
    # the archive: today's band, saved once, for site_v2.py's /github/<date> pages.
    if prev and (new_trending or new_releases):
        archive_dir = os.path.join(ROOT, "content", "github")
        os.makedirs(archive_dir, exist_ok=True)
        path = os.path.join(archive_dir, f"{today_s}.json")
        if not os.path.exists(path):
            json.dump({"desk": "github", "date": today_s, "band": band}, open(path, "w"), indent=1, ensure_ascii=False)
    return band


def main():
    cfg = json.load(open(os.path.join(ROOT, "config", "github.json")))
    today = datetime.now(timezone.utc).date()
    sources, data = [], {}

    def run(part, url, fn, *a):
        try:
            data[part] = fn(*a)
            sources.append({"name": part, "url": url, "ok": True})
        except Exception as exc:
            data[part] = None
            sources.append({"name": part, "url": url, "ok": False, "error": str(exc)[:160]})
            print(f"  ✗ {part}: {exc}", file=sys.stderr)

    run("trending_daily", "https://github.com/trending", trending, "daily")
    run("trending_weekly", "https://github.com/trending?since=weekly", trending, "weekly")
    run("trending_monthly", "https://github.com/trending?since=monthly", trending, "monthly")
    run("breakouts", "https://github.com/search?q=stars%3A%3E200&s=stars", breakouts, today)
    run("topics", "https://github.com/topics", topics, cfg["topics"], today)
    extra = (data.get("trending_daily") or []) + (data.get("breakouts") or [])
    run("release_candidates", "https://github.com/topics", release_candidates, cfg["release_areas"], extra, today)
    run("releases", "https://github.com", releases, data.get("release_candidates") or {}, today)
    run("curator", f"https://github.com/{cfg['curator']}", curator, cfg["curator"], cfg.get("curator_repos", 6),
        cfg.get("curator_exclude", []), today)

    os.makedirs(os.path.dirname(HISTORY), exist_ok=True)
    data["today"] = update_history(data.get("trending_daily") or [], data.get("releases") or [], today)
    data["fetched_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    data["sources"] = sources
    json.dump(data, open(OUT, "w"), indent=1, ensure_ascii=False)
    ok = sum(s["ok"] for s in sources)
    print(f"{ok}/{len(sources)} parts ok · {len(data.get('trending_daily') or [])} trending · "
          f"{len(data.get('releases') or [])} releases → {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
