"""Security: vulnerabilities worth knowing about today, from first-hand public feeds.

    python scripts/fetch_security.py            writes data/security.json
    GITHUB_TOKEN=... python scripts/...          optional; raises the advisory API rate limit

No API keys needed, no LLM:
  CISA KEV            vulnerabilities known to be actively exploited, with the
                       federal patch-by date
  NVD (NIST) 2.0 API   every new CVE, CVSS score and severity, published in the
                       last few days (critical and high; no key, so gently paced)
  GitHub Advisory API  open-source package advisories: ecosystem, package, and
                       the patched version
  OSV.dev              fills in a patched version an advisory left out
  FIRST EPSS           probability each CVE gets exploited in the next 30 days

A source that fails is logged in `sources` and left out; the page shows the rest.
Run every morning by .github/workflows/data-refresh.yml, which opens a PR with the result.
"""
import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "security.json")
HISTORY = os.path.join(ROOT, "data", "history", "security.json")
UA = {"User-Agent": "EverythingTech/2.0 (security page)"}
GH_TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
GH_API = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": "EverythingTech"}
if GH_TOKEN:
    GH_API["Authorization"] = f"Bearer {GH_TOKEN}"


def get(url, tries=3, **kw):
    timeout = kw.pop("timeout", 40)
    for attempt in range(tries):
        try:
            r = requests.get(url, headers=kw.pop("headers", UA), timeout=timeout, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt == tries - 1:
                raise
            time.sleep(2)


# ---------- CISA Known Exploited Vulnerabilities ----------

def from_kev(since):
    data = get("https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json").json()
    out = []
    for v in data.get("vulnerabilities", []):
        if v.get("dateAdded", "") < since:
            continue
        out.append({"cve": v.get("cveID"), "vendor": v.get("vendorProject"), "product": v.get("product"),
                    "name": v.get("vulnerabilityName"), "desc": v.get("shortDescription"),
                    "date_added": v.get("dateAdded"), "due_date": v.get("dueDate"),
                    "action": v.get("requiredAction"), "ransomware": v.get("knownRansomwareCampaignUse", "Unknown") == "Known",
                    "url": f"https://nvd.nist.gov/vuln/detail/{v.get('cveID')}"})
    out.sort(key=lambda v: v["date_added"], reverse=True)
    return out[:40]


# ---------- NVD 2.0 ----------

def from_nvd(days):
    end = datetime.now(timezone.utc)
    start = end - timedelta(days=days)
    out = {}
    for sev in ("CRITICAL", "HIGH"):
        time.sleep(6)   # no API key: be gentle, ~5 requests per 30s is the public limit
        r = get("https://services.nvd.nist.gov/rest/json/cves/2.0", params={
            "pubStartDate": start.strftime("%Y-%m-%dT%H:%M:%S.000"),
            "pubEndDate": end.strftime("%Y-%m-%dT%H:%M:%S.000"),
            "cvssV3Severity": sev, "resultsPerPage": 100,
        }, headers=UA, timeout=50)
        for item in r.json().get("vulnerabilities", []):
            c = item["cve"]
            desc = next((d["value"] for d in c.get("descriptions", []) if d.get("lang") == "en"), "")
            metrics = c.get("metrics") or {}
            m = (metrics.get("cvssMetricV31") or metrics.get("cvssMetricV30") or metrics.get("cvssMetricV2") or [{}])[0]
            data_ = m.get("cvssData") or {}
            out[c["id"]] = {"id": c["id"], "published": (c.get("published") or "")[:10],
                            "severity": (data_.get("baseSeverity") or m.get("baseSeverity") or sev).lower(),
                            "score": data_.get("baseScore") or m.get("baseScore"),
                            "desc": desc[:280], "url": f"https://nvd.nist.gov/vuln/detail/{c['id']}"}
    return list(out.values())


# ---------- GitHub Advisory Database ----------

def from_github_advisories():
    out = []
    for sev in ("critical", "high"):
        r = get("https://api.github.com/advisories", headers=GH_API,
                params={"type": "reviewed", "severity": sev, "per_page": 20, "sort": "published", "direction": "desc"})
        for a in r.json():
            vulns = a.get("vulnerabilities") or []
            for v in vulns:
                pkg = v.get("package") or {}
                if not pkg.get("name"):
                    continue
                fixed = v.get("first_patched_version") or ""
                if isinstance(fixed, dict):   # the API has returned both shapes over time
                    fixed = fixed.get("identifier") or ""
                out.append({"id": a["ghsa_id"], "cve": a.get("cve_id") or "", "severity": a["severity"],
                            "summary": a["summary"], "published": a["published_at"][:10], "url": a["html_url"],
                            "ecosystem": pkg.get("ecosystem") or "", "package": pkg.get("name") or "",
                            "vulnerable_range": v.get("vulnerable_version_range") or "", "patched": fixed})
    out.sort(key=lambda a: a["published"], reverse=True)
    return out[:60]


def fill_patched_from_osv(advisories, limit=12):
    """OSV.dev fills in a fixed version for advisories GitHub left blank."""
    done = 0
    for a in advisories:
        if a["patched"] or done >= limit:
            continue
        done += 1
        try:
            v = get(f"https://api.osv.dev/v1/vulns/{a['id']}", timeout=20).json()
        except requests.RequestException:
            continue
        for affected in v.get("affected") or []:
            for rng in affected.get("ranges") or []:
                fixed = next((e["fixed"] for e in rng.get("events", []) if "fixed" in e), None)
                if fixed:
                    a["patched"] = fixed
                    break
            if a["patched"]:
                break


# ---------- FIRST EPSS ----------

def from_epss(cve_ids):
    out = {}
    ids = [c for c in dict.fromkeys(cve_ids) if c][:80]
    for i in range(0, len(ids), 40):
        batch = ids[i:i + 40]
        r = get("https://api.first.org/data/v1/epss", params={"cve": ",".join(batch)})
        for row in r.json().get("data", []):
            out[row["cve"]] = {"epss": round(float(row["epss"]) * 100, 1), "percentile": round(float(row["percentile"]) * 100, 1)}
    return out


# ---------- "your stack": advisories touching a watched GitHub repo ----------

def your_stack(advisories, watch):
    repos = [r for repos in watch.values() for r in repos]
    tokens = {}
    for r in repos:
        name = r.split("/")[-1]
        tok = "".join(ch for ch in name.lower() if ch.isalnum())
        tokens[tok] = r
    out = []
    for a in advisories:
        pkg = "".join(ch for ch in a["package"].lower() if ch.isalnum())
        for tok, repo in tokens.items():
            if tok and (tok == pkg or (len(tok) > 3 and (tok in pkg or pkg in tok))):
                out.append(dict(a, repo=repo))
                break
    return out


def main():
    cfg = json.load(open(os.path.join(ROOT, "config", "github.json")))
    today = datetime.now(timezone.utc).date()
    sources = []

    def run(name, url, fn, *a):
        try:
            res = fn(*a)
            sources.append({"name": name, "url": url, "ok": True})
            return res
        except Exception as exc:
            sources.append({"name": name, "url": url, "ok": False, "error": str(exc)[:160]})
            print(f"  ✗ {name}: {exc}", file=sys.stderr)
            return []

    kev = run("CISA KEV", "https://www.cisa.gov/known-exploited-vulnerabilities-catalog",
               from_kev, (today - timedelta(days=30)).isoformat())
    cves = run("NVD", "https://nvd.nist.gov", from_nvd, 3)
    advisories = run("GitHub Advisory Database", "https://github.com/advisories", from_github_advisories)
    try:
        fill_patched_from_osv(advisories)
        sources.append({"name": "OSV.dev", "url": "https://osv.dev", "ok": True})
    except Exception as exc:
        sources.append({"name": "OSV.dev", "url": "https://osv.dev", "ok": False, "error": str(exc)[:160]})

    cve_ids = [c["id"] for c in cves] + [a["cve"] for a in advisories if a["cve"]]
    epss = run("FIRST EPSS", "https://www.first.org/epss", from_epss, cve_ids)
    for c in cves:
        c["epss"] = epss.get(c["id"], {}).get("epss")
    for a in advisories:
        a["epss"] = epss.get(a["cve"], {}).get("epss") if a["cve"] else None

    stack = your_stack(advisories, cfg.get("watch", {}))

    by_day, by_sev = {}, {"critical": 0, "high": 0}
    for group in (cves, advisories):
        for item in group:
            by_day[item["published"]] = by_day.get(item["published"], 0) + 1
            if item["severity"] in by_sev:
                by_sev[item["severity"]] += 1
    counts_by_day = [{"date": d, "n": n} for d, n in sorted(by_day.items())][-14:]

    os.makedirs(os.path.dirname(HISTORY), exist_ok=True)
    had_history, prev_ids = os.path.exists(HISTORY), set()
    if had_history:
        try:
            prev_ids = set(json.load(open(HISTORY)).get("kev_ids") or [])
        except (ValueError, OSError):
            had_history = False
    new_kev = [v["cve"] for v in kev if v["cve"] not in prev_ids] if had_history else []
    json.dump({"kev_ids": [v["cve"] for v in kev], "updated": today.isoformat()}, open(HISTORY, "w"), indent=1)

    band = {"new_kev": new_kev, "is_first_run": not had_history}
    # the archive: today's band, saved once, for site_v2.py's /security/<date> pages.
    if had_history and new_kev:
        archive_dir = os.path.join(ROOT, "content", "security")
        os.makedirs(archive_dir, exist_ok=True)
        path = os.path.join(archive_dir, f"{today.isoformat()}.json")
        if not os.path.exists(path):
            json.dump({"desk": "security", "date": today.isoformat(), "band": band}, open(path, "w"), indent=1, ensure_ascii=False)

    json.dump({"fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "sources": sources,
               "kev": kev, "cves": sorted(cves, key=lambda c: c["published"], reverse=True),
               "advisories": advisories, "your_stack": stack,
               "counts_by_day": counts_by_day, "counts_by_severity": by_sev, "today": band},
              open(OUT, "w"), indent=1, ensure_ascii=False)
    ok = sum(s["ok"] for s in sources)
    print(f"{ok}/{len(sources)} sources ok · {len(kev)} actively exploited · {len(cves)} new CVEs · "
          f"{len(advisories)} advisories · {len(stack)} touch your stack → {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
