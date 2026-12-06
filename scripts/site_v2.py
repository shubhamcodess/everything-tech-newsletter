"""EverythingTech v2 site build.

    python scripts/site_v2.py --url https://example.com/      build dist/ for that address
    python scripts/site_v2.py --serve                         build, serve on :8000, rebuild on change
    python scripts/check_site.py                              check dist/ (links, pages, feeds)

v2 is a separate build: it reads the same editions/ the routine writes and renders
every page to static HTML in dist/ through one set of Jinja templates
(site/templates/), styles and scripts (site/static/). It does not touch docs/,
which stays the v1 site built by scripts/build_site.py, so either version can be
built and deployed at any time.

The site's address comes from --url, or ET_SITE_URL, or http://localhost:8000/.
A path in it ("https://x.github.io/everything-tech/") becomes the base of every link.
"""
import argparse
import hashlib
import http.server
import json
import os
import re
import shutil
import sys
import tempfile
import threading
import time
from datetime import date, datetime, timedelta, timezone
from email.utils import format_datetime
from urllib.parse import urlparse
from xml.sax.saxutils import escape as xml
from zoneinfo import ZoneInfo

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup, escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edition_md  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
DIST = os.path.join(ROOT, "dist")
TOPIC_COLORS = ["violet", "cyan", "amber", "lime", "coral", "blue", "pink", "mint"]
WEEKDAYS = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def load(path):
    with open(os.path.join(ROOT, path)) as f:
        return json.load(f)


# ---------- formatting helpers (template filters) ----------

def _as_date(v):
    if isinstance(v, (date, datetime)):
        return v
    return date.fromisoformat(v[:10]) if len(v) <= 10 else datetime.fromisoformat(v)


def longdate(v):
    d = _as_date(v)
    return f"{d:%A}, {d.day} {d:%B %Y}"


def shortdate(v):
    d = _as_date(v)
    return f"{d:%a} {d.day} {d:%b}"


def inline(text):
    """The editor's prose allows **bold** and nothing else."""
    return Markup(re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", str(escape(text))).replace("**", ""))


def words(s):
    return len(re.findall(r"\S+", s or ""))


def compact(n):
    n = int(n)
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def tokens(n):
    """Context window: 1048576 -> 1M, 131072 -> 128K."""
    n = int(n or 0)
    if n >= 1_000_000:
        return f"{n / 1_000_000:.2f}".rstrip("0").rstrip(".") + "M"
    return f"{n // 1000}K" if n % 1000 == 0 else f"{n // 1024}K"


def price(v):
    v = float(v or 0)
    return "free" if v == 0 else "$" + f"{v:.2f}".rstrip("0").rstrip(".")


# ---------- content ----------

class Clock:
    def __init__(self, site):
        self.tz = ZoneInfo(site.get("timezone", "Asia/Kolkata"))
        self.label = site.get("timezone_label", "IST")

    def local(self, iso):
        return datetime.fromisoformat(iso).astimezone(self.tz)

    def time(self, iso):
        return f"{self.local(iso):%H:%M} {self.label}"


def next_issue(module, published):
    """Next scheduled date for a module after `published` (a date)."""
    c = module["cadence"]
    if c["kind"] == "daily":
        return published + timedelta(days=1)
    if c["kind"] == "every_n_days":
        return published + timedelta(days=c["n"])
    if c["kind"] == "weekly":
        target = WEEKDAYS.index(c["weekday"])
        ahead = (target - published.weekday()) % 7 or 7
        return published + timedelta(days=ahead)
    raise ValueError(f"unknown cadence {c['kind']}")


def edition_dates():
    folder = os.path.join(ROOT, "editions")
    return sorted((d for d in os.listdir(folder) if os.path.exists(os.path.join(folder, d, "edition.md"))), reverse=True)


def news_issue(latest, topic_order):
    ed = edition_md.parse(open(os.path.join(ROOT, "editions", latest, "edition.md")).read())
    ed["date"] = latest
    extra = [s["topic"] for s in ed["stories"] if s["topic"] not in topic_order]
    topics = topic_order + sorted(set(extra), key=extra.index)
    for n, s in enumerate(ed["stories"]):
        s["n"] = n + 1
        s["color"] = TOPIC_COLORS[topics.index(s["topic"]) % len(TOPIC_COLORS)]
        for optional in ("image", "author", "read_minutes", "discuss_url", "discuss_via", "points", "comments"):
            s.setdefault(optional, None)
    digest_words = sum(words(s["dek"]) + sum(words(p) for p in s["body"]) for s in ed["stories"])
    stories = ed["stories"]
    rest = stories[1:]
    must = [s for s in rest if s["signal"] == "must-read"]
    count = lambda fn: sum(1 for s in stories if fn(s))
    stats = {k: ed[k] for k in ("sources_ok", "sources_total", "fetched", "candidates", "full_text") if k in ed}
    funnel = [(label, stats[k], c) for label, k, c in
              (("fetched", "fetched", "blue"), ("shortlisted", "candidates", "violet"), ("read in full", "full_text", "cyan"))
              if stats.get(k) is not None]
    if funnel:
        funnel.append(("printed", len(stories), "pink"))
    original = sum(int(s["read_minutes"] or 0) for s in stories)
    return {
        "module": "news",
        "key": latest,
        "number": ed["edition"],
        "published_at": ed["generated_at"],
        "title": stories[0]["headline"] if stories else "",
        "brief": ed["brief"],
        "stories": stories,
        "lead": stories[0],
        "must_reads": must,
        "wire": [s for s in rest if s["signal"] == "recommended"],
        "briefs": [s for s in rest if s["signal"] not in ("must-read", "recommended")],
        "feature_cols": max(1, min(3, len(must))),
        "topic_counts": [{"topic": t, "n": count(lambda s: s["topic"] == t), "color": TOPIC_COLORS[i % len(TOPIC_COLORS)]}
                         for i, t in enumerate(topics) if count(lambda s: s["topic"] == t)],
        "signal_counts": [{"signal": g, "n": count(lambda s: s["signal"] == g)}
                          for g in ("must-read", "recommended", "notable") if count(lambda s: s["signal"] == g)],
        "counts": {
            "stories": len(stories),
            "must_read": count(lambda s: s["signal"] == "must-read"),
            "minutes": max(1, round(digest_words / 230)),
        },
        "stats": stats,
        "funnel": funnel,
        "funnel_max": max((v for _, v, _ in funnel), default=1),
        "original_minutes": (f"{original // 60}h {original % 60:02d}m" if original >= 60 else f"{original} min") if original else "",
    }


def iso_week(d):
    y, w, _ = d.isocalendar()
    return f"{y}-w{w:02d}"


BOARD_GROUPS = [  # tab groups on the Models page, in order
    ("Chat & coding", ["arena-text", "arena-webdev", "arena-vision", "arena-search"]),
    ("Reasoning", ["epoch-gpqa_diamond", "epoch-frontiermath", "epoch-simplebench"]),
    ("Software & agents", ["epoch-swe_bench_verified", "swebench-verified", "epoch-terminalbench", "epoch-metr_time_horizons"]),
    ("Images & video", ["arena-text_to_image", "arena-image_edit", "arena-text_to_video"]),
]


CAPS = {"gpt": "GPT", "glm": "GLM", "ai": "AI", "llm": "LLM", "vl": "VL", "deepseek": "DeepSeek", "minimax": "MiniMax",
        "mimo": "MiMo", "ernie": "ERNIE", "xai": "xAI", "oss": "OSS"}


def pretty(name):
    """'claude-fable-5-2_unknown' -> 'Claude Fable 5.2'; names that are already names stay."""
    if not re.fullmatch(r"[a-z0-9._-]+", name or ""):
        return name
    base = re.sub(r"_[a-z0-9]+$", "", name)
    base = re.sub(r"-20\d\d-\d\d-\d\d$", "", base)
    base = re.sub(r"(?<=\d)-(?=\d\b)", ".", base)           # 5-2 -> 5.2
    words = [CAPS.get(w, w if re.match(r"\d", w) else w.capitalize()) for w in base.split("-")]
    out = " ".join(words)
    return re.sub(r"^GPT (\d)", r"GPT-\1", out)


def models_issue(module):
    """The Models page: recent releases joined to their benchmark placements, the
    leaderboards themselves, who overtook whom, and price against performance.
    Built from site/preview/models.json (scripts/fetch_models.py)."""
    path = os.path.join(ROOT, "data", "models.json")
    if not os.path.exists(path):
        return None
    raw = json.load(open(path))
    fetched = datetime.fromisoformat(raw["fetched_at"]).date()
    boards, releases, prices = raw["boards"], raw["releases"], raw.get("market_prices", {})
    for r in releases:   # models.dev and Hugging Face rows carry different fields
        for f, v in (("description", ""), ("context", None), ("price_in", None), ("price_out", None),
                     ("input", []), ("downloads", None), ("lab", ""), ("source", "")):
            r.setdefault(f, v)
        r["released"] = str(r.get("released") or "")[:10]
    by_key = {r["key"]: r for r in releases}
    recent = (fetched - timedelta(days=45)).isoformat()

    # every board row learns its model's name, release date and whether it's new
    for b in boards.values():
        for r in b["rows"]:
            r["model"] = by_key.get(r["key"], {}).get("name") or pretty(r["model"])
    for bid, b in boards.items():
        top = b["rows"][0]["score"] if b["rows"] else 1
        for i, r in enumerate(b["rows"]):
            rel = str(by_key.get(r["key"], {}).get("released") or r.get("released") or "")[:10]
            r["released"] = rel
            r["new"] = bool(rel) and rel >= recent
            r["pct"] = round(100 * r["score"] / top, 1) if top else 0
            r["open"] = r.get("open") or by_key.get(r["key"], {}).get("open_weights", False)
            # the best-placed model from another lab below it: who it beat
            below = next((x for x in b["rows"][i + 1:] if x.get("org", "").lower() != r.get("org", "").lower()), None)
            r["beats"] = below["model"] if below else ""

    # releases of the last 14 days, each with where it placed
    seen_names, fresh = set(), []
    for r in releases:
        nk = re.sub(r"[^a-z0-9]", "", r["name"].lower())
        if (r["released"] >= (fetched - timedelta(days=14)).isoformat() and nk not in seen_names
                and not re.search(r"healthcare|abliterated|uncensored", r["name"], re.I)):
            seen_names.add(nk)
            fresh.append(r)
    for r in fresh:
        r["placements"] = sorted(({"board": b["title"], "bid": bid, "rank": x["rank"], "score": x["score"], "unit": b["unit"]}
                                  for bid, b in boards.items() for x in b["rows"] if x["key"] == r["key"]), key=lambda p: p["rank"])
        mp = prices.get(r["key"])
        r["market"] = mp
    fresh.sort(key=lambda r: (len(r["placements"]) > 0, r["released"]), reverse=True)

    # who beat whom: new models in a top 10, and what they landed above
    movers, seen_moves = [], set()
    for bid, b in boards.items():
        for x in b["rows"][:10]:
            if x["new"] and x["beats"] and (x["model"], bid) not in seen_moves:
                seen_moves.add((x["model"], bid))
                movers.append({"model": x["model"], "org": x["org"], "board": b["title"], "bid": bid, "rank": x["rank"],
                               "score": x["score"], "unit": b["unit"], "beats": x["beats"], "released": x["released"]})
    movers.sort(key=lambda m: (m["rank"], m["released"]), reverse=False)

    # price against quality: the text arena top 15, priced from list price or market price
    scatter = []
    for x in boards.get("arena-text", {}).get("rows", []):
        info = by_key.get(x["key"], {})
        pin, pout = info.get("price_in"), info.get("price_out")
        if pin is None and x["key"] in prices:
            pin, pout = prices[x["key"]]["in"], prices[x["key"]]["out"]
        if pin:
            scatter.append({"model": x["model"], "elo": x["score"], "price": round((3 * pin + (pout or pin)) / 4, 2), "open": x["open"]})
    plot = None
    if len(scatter) >= 3:
        import math
        scatter.sort(key=lambda p: -p["elo"])
        for n, p in enumerate(scatter, 1):
            p["n"] = n            # markers are numbered by rating; the list beside the chart names them
        prices_ = [p["price"] for p in scatter]
        lo, hi = math.log10(min(prices_) / 1.3), math.log10(max(prices_) * 1.3)
        elo_lo, elo_hi = min(p["elo"] for p in scatter) - 3, max(p["elo"] for p in scatter) + 3
        W, H, L, R, T, B = 720, 440, 52, 20, 20, 48
        px = lambda v: round(L + (math.log10(v) - lo) / ((hi - lo) or 1) * (W - L - R), 1)
        py = lambda e: round(H - B - (e - elo_lo) / ((elo_hi - elo_lo) or 1) * (H - T - B), 1)
        placed = []
        for p in scatter:
            p["x"], p["y"] = px(p["price"]), py(p["elo"])
            # keep markers from sitting on top of each other: step sideways until clear
            for _ in range(8):
                if not any(abs(p["x"] - qx) < 20 and abs(p["y"] - qy) < 20 for qx, qy in placed):
                    break
                p["x"] += 21
            placed.append((p["x"], p["y"]))
        best, frontier = -1, []
        for p in sorted(scatter, key=lambda p: p["price"]):
            p["front"] = p["elo"] > best
            if p["front"]:
                best = p["elo"]
                frontier.append(p)
        ticks_x = [t for t in (0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50, 100) if 10 ** lo <= t <= 10 ** hi]
        step = 10 if elo_hi - elo_lo > 30 else 5
        ticks_y = list(range(int(math.ceil(elo_lo / step) * step), int(elo_hi) + 1, step))
        plot = {"w": W, "h": H, "l": L, "r": R, "t": T, "b": B, "points": scatter,
                "frontier": " ".join(f"{p['x']},{p['y']}" for p in frontier),
                "ticks_x": [(px(t), t) for t in ticks_x], "ticks_y": [(py(t), t) for t in ticks_y]}

        # the wide version for big screens: same data, names written next to the points
        WW, WH = 1240, 480
        wx = lambda v: round(L + (math.log10(v) - lo) / ((hi - lo) or 1) * (WW - L - R), 1)
        wy = lambda e: round(WH - B - (e - elo_lo) / ((elo_hi - elo_lo) or 1) * (WH - T - B), 1)
        wide, boxes = [], []
        for p in sorted(scatter, key=lambda p: p["elo"], reverse=True):
            q = dict(p, x=wx(p["price"]), y=wy(p["elo"]))
            q["end"] = q["x"] > WW * 0.7
            w = 7.4 * len(q["model"]) + 6.4 * len(f"{q['elo']} · {price(q['price'])}") + 12   # name + score line
            for dy in (0, -14, 14, -28, 28, -42, 42, 56):
                ly = q["y"] + 4 + dy
                x0 = q["x"] - 14 - w if q["end"] else q["x"] + 14
                clash = any(abs(ly - by) < 14 and x0 < bx1 and bx0 < x0 + w for bx0, bx1, by in boxes) or \
                        any(abs(ly - 4 - o["y"]) < 12 and x0 - 6 < o["x"] < x0 + w + 6 for o in wide)
                if not clash:
                    break
            boxes.append((x0, x0 + w, ly))
            q["ly"], q["lx"] = ly, (q["x"] - 14 if q["end"] else q["x"] + 14)
            q["leader"] = abs(ly - 4 - q["y"]) > 6   # draw a short line when the label had to move
            wide.append(q)
        plot["wide"] = {"w": WW, "h": WH, "points": wide,
                        "frontier": " ".join(f"{q['x']},{q['y']}" for q in sorted(wide, key=lambda q: q["price"]) if q["front"]),
                        "ticks_x": [(wx(t), t) for t in ticks_x], "ticks_y": [(wy(t), t) for t in ticks_y]}

    groups = [{"title": t, "boards": [dict(boards[b], id=b) for b in ids if b in boards]} for t, ids in BOARD_GROUPS]
    groups = [g for g in groups if g["boards"]]

    today = raw.get("today") or {}
    new_keys = {r["key"] for r in today.get("new_releases") or []}
    for r in fresh:
        r["new_today"] = r["key"] in new_keys

    return {
        "module": "models", "key": "", "number": 1, "preview": False,
        "published_at": raw["fetched_at"], "title": ", ".join(r["name"] for r in fresh[:3]),
        "fresh": fresh, "movers": movers[:12], "groups": groups, "plot": plot,
        "tracker": [dict(r, market=prices.get(r["key"])) for r in releases
                    if not re.search(r"healthcare|abliterated|uncensored", r["name"], re.I)],
        "sources": raw["sources"], "items": fresh,
        "boards_count": len(boards), "open_count": sum(r["open_weights"] for r in fresh),
        "today": today, "possibly_missed": raw.get("possibly_missed") or [],
    }


LANG_COLORS = ["cyan", "violet", "amber", "lime", "coral", "blue", "pink", "mint"]


def sparkline(values, w=160, h=34):
    """SVG path for a small weekly-activity line."""
    if not values:
        return ""
    top = max(values) or 1
    step = w / max(1, len(values) - 1)
    return " ".join(f"{'M' if i == 0 else 'L'}{round(i * step, 1)},{round(h - 2 - (v / top) * (h - 4), 1)}" for i, v in enumerate(values))


def github_issue(module):
    """The GitHub page, from data/github.json (scripts/fetch_github.py)."""
    path = os.path.join(ROOT, "data", "github.json")
    if not os.path.exists(path):
        return None
    raw = json.load(open(path))
    fetched = datetime.fromisoformat(raw["fetched_at"]).date()
    trend = {k: raw.get(f"trending_{k}") or [] for k in ("daily", "weekly", "monthly")}
    for rows in trend.values():
        top = max((r["gained"] for r in rows), default=1) or 1
        for n, r in enumerate(rows, 1):
            r["n"], r["pct"] = n, round(100 * r["gained"] / top, 1)
            r.setdefault("day", 1)
            r.setdefault("new_today", False)
    today = raw.get("today") or {}
    new_today = set(today.get("new_trending") or [])
    for r in trend["daily"]:
        r["new_today"] = r["repo"] in new_today
    trend["newtoday"] = [r for r in trend["daily"] if r["new_today"]]
    langs = {}
    for r in trend["daily"] + trend["weekly"]:
        if r["language"]:
            langs[r["language"]] = langs.get(r["language"], 0) + 1
    lang_mix = sorted(langs.items(), key=lambda x: -x[1])[:10]
    breakouts = raw.get("breakouts") or []
    top_pd = max((r["per_day"] for r in breakouts), default=1) or 1
    for r in breakouts:
        r["pct"] = round(100 * r["per_day"] / top_pd, 1)
    releases = raw.get("releases") or []
    for r in releases:
        r.setdefault("pre", False)
        r.setdefault("highlights", [])
        r.setdefault("changes", 0)
    # release radar: only the last 7 days, newest first; the rest is a reference table
    recent = (fetched - timedelta(days=7)).isoformat()
    radar = sorted((r for r in releases if r["date"] >= recent), key=lambda r: r["date"], reverse=True)
    watched = sorted(releases, key=lambda r: r["date"], reverse=True)
    cats = []
    for r in releases:
        if r["category"] not in cats:
            cats.append(r["category"])
    cur = raw.get("curator")
    if cur:
        cur["repos"] = cur["repos"][:5]   # one row
        for r in cur["repos"]:
            r["spark"] = sparkline(r.get("weeks") or [])
            r["commits"] = sum(r.get("weeks") or [])

    sec_path = os.path.join(ROOT, "data", "security.json")
    sec_teaser = None
    if os.path.exists(sec_path):
        sec = json.load(open(sec_path))
        sec_teaser = {"critical": sum(1 for a in sec.get("advisories", []) if a["severity"] == "critical"),
                      "high": sum(1 for a in sec.get("advisories", []) if a["severity"] == "high"),
                      "kev": len(sec.get("kev") or []), "fetched_at": sec.get("fetched_at")}

    return {
        "module": "github", "key": "", "number": 1, "preview": False, "published_at": raw["fetched_at"],
        "title": ", ".join(r["repo"] for r in trend["daily"][:2]),
        "trend": trend, "lang_mix": [(l, n, LANG_COLORS[i % len(LANG_COLORS)]) for i, (l, n) in enumerate(lang_mix)],
        "lang_max": max((n for _, n in lang_mix), default=1),
        "featured_developers": raw.get("featured_developers") or {"enabled": False, "people": []},
        "breakouts": breakouts, "topics": [t for t in (raw.get("topics") or []) if t["repos"]],
        "releases": releases, "radar": radar, "watched": watched, "release_cats": cats, "curator": cur,
        "sources": raw["sources"], "items": trend["daily"], "today": today, "security_teaser": sec_teaser,
    }


SEV_COLOR = {"critical": "coral", "high": "amber"}


def security_issue(module, watch):
    """The Security page, from data/security.json (scripts/fetch_security.py)."""
    path = os.path.join(ROOT, "data", "security.json")
    if not os.path.exists(path):
        return None
    raw = json.load(open(path))
    cves, advisories = raw.get("cves") or [], raw.get("advisories") or []
    kev = raw.get("kev") or []
    today = raw.get("today") or {}
    new_kev = set(today.get("new_kev") or [])
    for v in kev:
        v["new_today"] = v["cve"] in new_kev
    ecosystems = sorted({a["ecosystem"] for a in advisories if a["ecosystem"]})
    max_day = max((d["n"] for d in raw.get("counts_by_day") or []), default=1) or 1
    for d in raw.get("counts_by_day") or []:
        d["pct"] = round(100 * d["n"] / max_day, 1)
    return {
        "module": "security", "key": "", "number": 1, "preview": False, "published_at": raw["fetched_at"],
        "title": f"{len(kev)} actively exploited, {len(cves)} new critical/high CVEs",
        "kev": kev, "cves": sorted(cves, key=lambda c: c["published"], reverse=True),
        "advisories": advisories, "ecosystems": ecosystems, "your_stack": raw.get("your_stack") or [],
        "counts_by_day": raw.get("counts_by_day") or [], "counts_by_severity": raw.get("counts_by_severity") or {},
        "sources": raw["sources"], "items": cves, "watch_count": sum(len(v) for v in watch.values()),
        "today": today,
    }


def calendar_month(ym, days_with):
    """Weeks of a month as lists of (date or None), Monday first."""
    y, m = map(int, ym.split("-"))
    first = date(y, m, 1)
    nxt = date(y + (m == 12), m % 12 + 1, 1)
    cells = [None] * first.weekday() + [first + timedelta(days=i) for i in range((nxt - first).days)]
    cells += [None] * (-len(cells) % 7)
    return [[(d, d.isoformat() in days_with) if d else None for d in cells[i:i + 7]] for i in range(0, len(cells), 7)]


def pipeline_stats(editions, sources, topic_order, today):
    """Everything the Stats page shows, from what the editions already record."""
    names = {s["name"].lower(): s["name"] for s in sources}
    per_source = {s["name"]: {"all": 0, "d30": 0, "last": None} for s in sources}
    topics, signals = {}, {"must-read": 0, "recommended": 0, "notable": 0}
    for e in editions:
        day = date.fromisoformat(e["key"])
        for st in e["stories"]:
            topics[st["topic"]] = topics.get(st["topic"], 0) + 1
            signals[st["signal"]] = signals.get(st["signal"], 0) + 1
            hit = {names[n.lower()] for x in st["sources"] for n in (x.get("name"), x.get("via")) if n and n.lower() in names}
            for n in hit:
                ps = per_source[n]
                ps["all"] += 1
                ps["d30"] += (today - day).days < 30
                ps["last"] = max(ps["last"] or day, day)
    rows = []
    for s in sources:
        ps = per_source[s["name"]]
        age = (today - ps["last"]).days if ps["last"] else None
        rows.append({**s, **ps, "activity": "active" if age is not None and age <= 7 else "quiet" if age is not None and age <= 30 else "idle"})
    rows.sort(key=lambda r: (-r["all"], r["name"].lower()))
    series = list(reversed(editions[:60]))
    up = [e["stats"]["sources_ok"] / e["stats"]["sources_total"] for e in editions if e["stats"].get("sources_total")]
    fetched = [e["stats"]["fetched"] for e in editions if e["stats"].get("fetched")]
    full = sum(e["stats"].get("full_text", 0) for e in editions)
    stories = sum(e["counts"]["stories"] for e in editions)
    original = sum(int(s["read_minutes"] or 0) for e in editions for s in e["stories"])
    digest = sum(e["counts"]["minutes"] for e in editions)
    order = topic_order + sorted(t for t in topics if t not in topic_order)
    return {
        "kpis": [
            ("Editions printed", f"{len(editions)}", f"since {editions[-1]['key']}"),
            ("Stories written", f"{stories}", f"{stories / len(editions):.0f} a day on average"),
            ("Sources up", f"{100 * sum(up) / len(up):.0f}%" if up else "–", "average per run"),
            ("Items read each night", f"{sum(fetched) / len(fetched):.0f}" if fetched else "–", "fetched, before the shortlist"),
            ("Read in full", f"{100 * full / stories:.0f}%" if stories else "–", "of printed stories"),
            ("Reading saved", f"{original / 60:.0f}h", f"distilled to {digest / 60:.0f}h of the paper"),
        ],
        "series": series,
        "max_stories": max((e["counts"]["stories"] for e in series), default=1),
        "topics": [(t, topics[t], TOPIC_COLORS[i % len(TOPIC_COLORS)]) for i, t in enumerate(order) if t in topics],
        "max_topic": max(topics.values(), default=1),
        "signals": signals,
        "sources": rows,
        "active": sum(r["activity"] == "active" for r in rows),
        "records": {
            "covered": max(((e, st) for e in editions for st in e["stories"]), key=lambda x: len(x[1]["sources"])),
            "discussed": max(((e, st) for e in editions for st in e["stories"]), key=lambda x: int(x[1]["points"] or 0)),
        },
    }


# ---------- build ----------

def static_version():
    """A hash of everything in site/static, so browsers refetch assets only when they change."""
    h = hashlib.sha256()
    for d, _, files in sorted(os.walk(os.path.join(SITE, "static"))):
        for f in sorted(files):
            h.update(f.encode())
            h.update(open(os.path.join(d, f), "rb").read())
    return h.hexdigest()[:10]


def rss(site, site_url, title, link, editions):
    """RSS 2.0 for the latest editions, one item per story, newest first."""
    items = []
    for e in editions:
        pub = format_datetime(datetime.fromisoformat(e["published_at"]))
        for s in e["stories"]:
            body = "".join(f"<p>{xml(p)}</p>" for p in [s["dek"], *s["body"]])
            items.append(
                f"<item><title>{xml(s['headline'])}</title><link>{xml(site_url + e['url'].strip('/'))}/#s-{s['n']}</link>"
                f"<guid isPermaLink=\"false\">{e['key']}-{s['n']}</guid><category>{xml(s['topic'])}</category>"
                f"<pubDate>{pub}</pubDate><description>{xml(body)}</description></item>")
    last = format_datetime(datetime.fromisoformat(editions[0]["published_at"])) if editions else ""
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
            f"<title>{xml(title)}</title><link>{xml(link)}</link><description>{xml(site['description'])}</description>"
            f'<atom:link href="{xml(link)}feed.xml" rel="self" type="application/rss+xml"/>'
            f"<language>en</language><lastBuildDate>{last}</lastBuildDate>{''.join(items)}</channel></rss>\n")


def build(site_url="http://localhost:8000/"):
    site_url = site_url.rstrip("/") + "/"
    base = urlparse(site_url).path or "/"
    site = load("config/site.json")
    modules = [m for m in load("config/modules.json")["modules"] if m["enabled"]]
    by_id = {m["id"]: m for m in modules}
    clock = Clock(site)
    topic_order = [t["label"] for t in load("config/interests.json")["topics"]]
    sources = [s for s in load("config/sources.json")["sources"] if s.get("enabled", True)]
    groups = {}
    for src in sources:
        label = {"ai": "AI", "cs.AI": "Research", "cs.LG": "Research", "consumer_tech": "Consumer tech", "infra": "Infrastructure"}.get(
            src.get("category", ""), src.get("category", "other").replace("_", " ").capitalize())
        groups.setdefault(label, []).append(src["name"])
    source_groups = sorted(groups.items(), key=lambda g: -len(g[1]))

    editions = [news_issue(d, topic_order) for d in edition_dates()]
    if not editions:
        sys.exit("no editions found in editions/")
    issues = {"news": editions[0]}
    if "models" in by_id and (mi := models_issue(by_id["models"])):
        issues["models"] = mi
    if "github" in by_id and (gi := github_issue(by_id["github"])):
        issues["github"] = gi
    if "security" in by_id and (si := security_issue(by_id["security"], load("config/github.json")["watch"])):
        issues["security"] = si
    modules = [m for m in modules if m["id"] in issues]
    for mid, issue in [("news", e) for e in editions] + [(k, v) for k, v in issues.items() if k != "news"]:
        published = clock.local(issue["published_at"]).date()
        issue["published_on"] = published
        issue["next_on"] = next_issue(by_id[mid], published)
        issue["url"] = f"{by_id[mid]['path']}/{issue['key']}" if issue["key"] else by_id[mid]["path"]
        issue.setdefault("preview", False)

    # desk archive: content/<desk>/<date>.json is written by the fetch scripts
    # (scripts/fetch_models.py etc, run by data-refresh.yml, which can commit it) --
    # the build only reads what's there, same as it reads editions/.
    desk_archive, desk_dots = {}, {}
    for mid in ("models", "github", "security"):
        if mid not in issues:
            continue
        content_dir = os.path.join(ROOT, "content", mid)
        days = {}
        if os.path.isdir(content_dir):
            for f in os.listdir(content_dir):
                if f.endswith(".json"):
                    days[f[:-5]] = json.load(open(os.path.join(content_dir, f)))["band"]
        desk_archive[mid] = days
        for day in days:
            desk_dots.setdefault(day, []).append(by_id[mid]["color"])

    # archive: months newest first, each with its calendar and its issues
    months = {}
    for e in editions:
        months.setdefault(e["key"][:7], []).append(e)
    archive = [{
        "ym": ym, "label": f"{date.fromisoformat(ym + '-01'):%B %Y}", "editions": eds,
        "weeks": calendar_month(ym, {e["key"] for e in eds}),
        "stories": sum(e["counts"]["stories"] for e in eds),
    } for ym, eds in months.items()]
    # the calendar runs from the first edition's month to today's month, even when a
    # month has no editions yet
    def month_seq(first, last):
        y, m = map(int, first.split("-"))
        while f"{y}-{m:02d}" <= last:
            yield f"{y}-{m:02d}"
            y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    this_month = datetime.now(clock.tz).strftime("%Y-%m")
    calendar = [{
        "ym": ym, "label": f"{date.fromisoformat(ym + '-01'):%B %Y}", "editions": months.get(ym, []),
        "weeks": calendar_month(ym, {e["key"] for e in months.get(ym, [])}),
        "stories": sum(e["counts"]["stories"] for e in months.get(ym, [])),
    } for ym in reversed(list(month_seq(editions[-1]["key"][:7], max(this_month, editions[0]["key"][:7]))))]

    version = static_version()
    env = Environment(
        loader=FileSystemLoader(os.path.join(SITE, "templates")),
        undefined=StrictUndefined, autoescape=True, trim_blocks=True, lstrip_blocks=True,
    )
    env.globals.update(
        site=site, modules=modules, issues=issues, clock=clock, sources=sources, source_groups=source_groups,
        url=lambda p="": base + p.lstrip("/"),
        abs_url=lambda p="": site_url + p.lstrip("/"),
        # assets live under a folder named by their content hash, so a changed file
        # (including a script another script imports) always gets a new address
        asset=lambda p: f"{base}assets/{version}/{p.lstrip('/')}",
        abs_asset=lambda p: f"{site_url}assets/{version}/{p.lstrip('/')}",
        year=datetime.now(clock.tz).year,
    )
    env.filters.update(longdate=longdate, shortdate=shortdate, inline=inline, compact=compact, tokens=tokens, price=price)

    # build into a scratch folder and swap it in at the end, so a failed build
    # leaves the last good site in place
    out_dir = tempfile.mkdtemp(prefix=".dist-", dir=ROOT)  # private to this build
    shutil.copytree(os.path.join(SITE, "static"), os.path.join(out_dir, "assets", version))
    pages = []

    def write(path, text):
        out = os.path.join(out_dir, path)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w") as f:
            f.write(text)

    def page(path, template, canonical=None, **ctx):
        path = path.strip("/")
        ctx.setdefault("wire", editions[0]["stories"])
        ctx.setdefault("wire_href", "" if ctx.get("ed") else base + editions[0]["url"].lstrip("/"))
        ctx["canonical"] = (canonical if canonical is not None else path)
        ctx["path"] = path
        write(os.path.join(path, "index.html") if path else "index.html", env.get_template(template).render(**ctx))
        if canonical is None:
            pages.append(path)

    for i, e in enumerate(editions):
        nav = {"newer": editions[i - 1] if i > 0 else None, "older": editions[i + 1] if i + 1 < len(editions) else None,
               "latest": editions[0]}
        page(e["url"], "pages/news.html", active="news", nameplate=True, ed=e, wire=e["stories"], **nav)
        if i == 0:
            page("", "pages/home.html", active="news", nameplate=True, ed=e, **nav)
            # /news, /today and /news/today always show the latest paper (canonical: its dated page)
            for alias in ("news", "today", "news/today"):
                page(alias, "pages/news.html", active="news", nameplate=True, ed=e, canonical=e["url"].strip("/"), **nav)
    page("archive", "pages/archive.html", active="archive", archive=archive, calendar=calendar, editions=editions, desk_dots=desk_dots)
    if "models" in issues:
        page("models", "pages/models.html", active="models", issue=issues["models"])
    if "github" in issues:
        page("github", "pages/github.html", active="github", issue=issues["github"])
    if "security" in issues:
        page("security", "pages/security.html", active="security", issue=issues["security"])
    for mid, days in desk_archive.items():
        for d, band in days.items():
            page(f"{by_id[mid]['path']}/{d}", "pages/desk_day.html", active=mid, mod=by_id[mid],
                 date=date.fromisoformat(d), band=band)
    page("about", "pages/about.html", active="about")
    page("about/stats", "pages/stats.html", active="about", editions=editions,
         stats=pipeline_stats(editions, sources, topic_order, editions[0]["published_on"]))
    page("privacy", "pages/privacy.html", active="about")
    write("404.html", env.get_template("pages/404.html").render(active="", canonical="404", path="404",
                                                                  wire=editions[0]["stories"], wire_href=base + editions[0]["url"].lstrip("/")))

    # feeds and machine-readable copies
    feed = rss(site, site_url, site["name"], site_url, editions[:3])
    write("feed.xml", feed)
    write("news/feed.xml", feed)
    latest = edition_md.parse(open(os.path.join(ROOT, "editions", editions[0]["key"], "edition.md")).read())
    latest["date"] = editions[0]["key"]
    write("latest.json", json.dumps(latest, ensure_ascii=False, separators=(",", ":")))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
          + "".join(f"<url><loc>{xml(site_url + (p + '/' if p else ''))}</loc></url>" for p in pages) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {site_url}sitemap.xml\n")
    # hosting headers (Cloudflare Pages / Netlify read this file): hashed-by-query assets cache long,
    # pages and feeds revalidate, and the usual security headers
    write("_headers", f"""{base}*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  X-Frame-Options: SAMEORIGIN
{base}assets/*
  Cache-Control: public, max-age=31536000, immutable
{base}*.xml
  Cache-Control: public, max-age=600
""")

    os.chmod(out_dir, 0o755)
    old = DIST + f".old-{os.getpid()}"
    if os.path.exists(DIST):
        os.rename(DIST, old)
    os.rename(out_dir, DIST)
    shutil.rmtree(old, ignore_errors=True)
    print(f"built dist/ for {site_url}: {len(pages)} pages, {len(editions)} news editions; latest No. {editions[0]['number']}, {editions[0]['key']}")


def _mtimes():
    # templates, styles, scripts, config and content; a change to this Python file needs a restart
    paths = [os.path.join(ROOT, "config"), SITE, os.path.join(ROOT, "editions")]
    return max(os.path.getmtime(os.path.join(d, f)) for p in paths for d, _, fs in os.walk(p) for f in fs)


class Handler(http.server.SimpleHTTPRequestHandler):
    """Static files from dist/, with dist/404.html for anything missing (as the host does)."""
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=DIST, **kw)

    def send_error(self, code, message=None, explain=None):
        page = os.path.join(DIST, "404.html")
        if code == 404 and os.path.exists(page):
            body = open(page, "rb").read()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            super().send_error(code, message, explain)

    def log_message(self, *a):
        pass


def serve(port, site_url):
    build(site_url)
    handler = Handler
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    print(f"serving http://localhost:{port}  (rebuilds on change, ctrl-c to stop)", flush=True)
    seen = _mtimes()
    try:
        while True:
            time.sleep(0.7)
            now = _mtimes()
            if now != seen:
                seen = now
                try:
                    build(site_url)
                except Exception as exc:  # keep serving the last good build
                    print(f"build failed: {exc}", flush=True)
    except KeyboardInterrupt:
        httpd.shutdown()


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Build the EverythingTech v2 site into dist/.")
    ap.add_argument("--url", default=os.environ.get("ET_SITE_URL"), help="the public address, e.g. https://everythingtech.news/")
    ap.add_argument("--serve", action="store_true", help="serve dist/ locally and rebuild on change")
    ap.add_argument("--port", type=int, default=8000)
    args = ap.parse_args()
    if args.serve:
        serve(args.port, args.url or f"http://localhost:{args.port}/")
    else:
        build(args.url or "http://localhost:8000/")
