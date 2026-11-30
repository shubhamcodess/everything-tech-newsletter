"""GitHub: everything trending, from GitHub itself. No LLM.

    python scripts/fetch_github.py            writes data/github.json
    GITHUB_TOKEN=... python scripts/...       optional; raises the API rate limit

What it collects (config/github.json says which projects and topics to watch):
  trending      github.com/trending, today / this week / this month
  developers    github.com/trending/developers, today
  breakouts     repos created in the last 30 days with the most stars (search API)
  topics        new repos rising in each watched topic (search API)
  releases      the latest release of each watched project (public releases.atom feeds)
  advisories    the newest critical and high GitHub security advisories
  curator       the curator's profile and top public repos, with stars, forks,
                contributors, merged PRs, closed issues and a year of weekly commits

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


def developers():
    page = get("https://github.com/trending/developers", params={"since": "daily"}).text
    out = []
    for block in page.split('<article class="Box-row d-flex"')[1:]:
        login = re.search(r'id="pa-([\w-]+)"', block)
        if not login:
            continue
        avatar = re.search(r'<img class="rounded avatar-user" src="([^"]+)"', block)
        name = re.search(r'<h1 class="h3 lh-condensed"\s*>\s*<a[^>]*>(.*?)</a>', block, re.S)
        repo = re.search(r'<h1 class="h4 lh-condensed">\s*<a[^>]*href="/([\w.-]+/[\w.-]+)"', block)
        repo_desc = re.search(r'<div class="f6 color-fg-muted mt-1">(.*?)</div>', block, re.S)
        out.append({"login": login.group(1), "name": text(name.group(1)) if name else login.group(1),
                    "avatar": html.unescape(avatar.group(1)) if avatar else "", "url": f"https://github.com/{login.group(1)}",
                    "repo": repo.group(1) if repo else "", "repo_what": text(repo_desc.group(1)) if repo_desc else ""})
    return out[:12]


def releases(watch):
    out = []
    ns = {"a": "http://www.w3.org/2005/Atom"}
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


def advisories():
    out = []
    for sev in ("critical", "high"):
        for a in api("/advisories", type="reviewed", severity=sev, per_page=12, sort="published", direction="desc").json():
            pkgs = [f"{v['package']['ecosystem']}:{v['package']['name']}" for v in (a.get("vulnerabilities") or []) if v.get("package")]
            out.append({"id": a["ghsa_id"], "cve": a.get("cve_id") or "", "severity": a["severity"], "summary": a["summary"],
                        "published": a["published_at"][:10], "url": a["html_url"], "packages": pkgs[:3],
                        "score": (a.get("cvss") or {}).get("score") or (a.get("cvss_severities", {}).get("cvss_v3") or {}).get("score")})
    out.sort(key=lambda a: a["published"], reverse=True)
    return out[:16]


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
    run("developers", "https://github.com/trending/developers", developers)
    run("breakouts", "https://github.com/search?q=stars%3A%3E200&s=stars", breakouts, today)
    run("topics", "https://github.com/topics", topics, cfg["topics"], today)
    run("releases", "https://github.com", releases, cfg["watch"])
    run("advisories", "https://github.com/advisories", advisories)
    run("curator", f"https://github.com/{cfg['curator']}", curator, cfg["curator"], cfg.get("curator_repos", 6),
        cfg.get("curator_exclude", []), today)

    data["fetched_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    data["sources"] = sources
    json.dump(data, open(OUT, "w"), indent=1, ensure_ascii=False)
    ok = sum(s["ok"] for s in sources)
    print(f"{ok}/{len(sources)} parts ok · {len(data.get('trending_daily') or [])} trending · "
          f"{len(data.get('releases') or [])} releases · {len(data.get('advisories') or [])} advisories → {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
