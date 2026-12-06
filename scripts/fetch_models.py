"""Models: fetch releases, benchmarks and prices from first-hand public sources.

    python scripts/fetch_models.py            writes data/models.json

Run every morning by .github/workflows/data-refresh.yml (no LLM); the Models page says
when it was fetched and when the next run is due.

No API keys, no LLM. Every number on the Models page comes from one of these, and the
page says which:

  releases   models.dev          first-party model cards: release date, open weights,
                                 context, modalities, list price (per provider)
             Hugging Face Hub    new open-weight checkpoints from the big labs
  benchmarks LMArena             human-preference Elo, 7 arenas (HF leaderboard-dataset)
             Epoch AI            independent runs: GPQA Diamond, FrontierMath, SWE-bench
                                 Verified, SimpleBench, Terminal-Bench, METR time horizon
             SWE-bench           the official SWE-bench Verified leaderboard
  prices     OpenRouter          live market price (cheapest route) for each model

Names differ between sources ("Gemini 4 Neon (High)", "gemini-4-neon_xhigh",
"google/gemini-4-neon"), so every model is reduced to one key (see `key()`), and
config/model_aliases.json can map stubborn names by hand.

A source that fails is logged in `sources` and skipped; the page shows what it has.
"""
import csv
import io
import json
import os
import re
import sys
import zipfile
from datetime import date, datetime, timedelta, timezone

import requests

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "models.json")
UA = {"User-Agent": "EverythingTech/2.0 (models page)"}

# first-party providers on models.dev: the labs themselves, not resellers. Used as a
# fallback maker when a model's own id carries no vendor prefix (see maker_of()).
LABS = {
    "openai": "OpenAI", "anthropic": "Anthropic", "google": "Google", "xai": "xAI", "mistral": "Mistral",
    "deepseek": "DeepSeek", "alibaba": "Alibaba (Qwen)", "moonshotai": "Moonshot AI", "zai": "Z.ai",
    "zhipuai": "Z.ai", "meta": "Meta", "nvidia": "NVIDIA", "cohere": "Cohere", "minimax": "MiniMax",
    "upstage": "Upstage", "xiaomi": "Xiaomi", "ai21": "AI21", "thinkingmachines": "Thinking Machines",
    "inception": "Inception", "perplexity": "Perplexity", "writer": "Writer", "stepfun": "StepFun",
    "stepfun-ai": "StepFun", "liquid": "Liquid AI",
}
# Vendor id-prefix -> display name (for ids like "amazon.ergo-1.0" on amazon-bedrock, or
# "qwen/qwen3-max" on a gateway). Keeps a model's real maker even when it's hosted by
# someone else; see maker_of(). Falls back to a title-cased guess when a prefix isn't here.
MAKER_NAMES = dict(LABS, **{
    "amazon": "Amazon", "apple": "Apple", "ibm": "IBM", "salesforce": "Salesforce",
    "servicenow": "ServiceNow", "snowflake": "Snowflake", "databricks": "Databricks",
    "liquidai": "Liquid AI", "ai21labs": "AI21", "01ai": "01.AI", "yi": "01.AI", "qwen": "Alibaba (Qwen)",
    "alibaba-cn": "Alibaba (Qwen)", "microsoft": "Microsoft", "baidu": "Baidu", "tencent": "Tencent",
    "allenai": "Allen AI", "meta-llama": "Meta", "mistralai": "Mistral", "deepseek-ai": "DeepSeek",
    "zai-org": "Z.ai", "minimaxai": "MiniMax", "huggingfacetb": "Hugging Face", "inclusionai": "Ant Group",
    "ibm-granite": "IBM", "xiaomimimo": "Xiaomi", "sakana": "Sakana AI", "reflection": "Reflection AI",
})
# Lookup by a normalised vendor key ("z-ai", "~google", "deepseek-ai" -> "zai", "google", "deepseekai"),
# so the same maker spelled differently by different hosts maps to one display name.
def norm_vendor(v):
    return re.sub(r"[^a-z0-9]", "", (v or "").lower())
KNOWN_MAKERS = {norm_vendor(k): name for k, name in MAKER_NAMES.items()}
# Serving variants of a model already listed (a faster tier, a confidential-compute "TEE"
# copy, a reseller's fine-tune), not new models: skipped so each release shows once.
VARIANT_RE = re.compile(r"[-_ (](fast|ultrafast|turbo-fast|tee|heretic|cyber|cybersecurity)\b|:", re.I)
# Providers whose own model ids carry no vendor marker and that aren't a lab themselves
# (gateways, routers, "uncensored" resellers): skipped rather than misattributed. Models.dev
# lists hundreds of these; only ids matched by maker_of()'s id-prefix rules are kept from them.
RESELLER_RE = re.compile(r"healthcare|abliterat|uncensor|unfiltered|unrestrict|jailbreak|nsfw", re.I)
REGION_CODES = {"us", "eu", "au", "jp", "apac", "emea", "global", "ap", "cn", "sgp", "ams", "intl"}
# Hugging Face orgs whose new checkpoints count as open-weight releases
HF_ORGS = ["meta-llama", "mistralai", "Qwen", "deepseek-ai", "google", "microsoft", "nvidia", "allenai",
           "moonshotai", "zai-org", "MiniMaxAI", "XiaomiMiMo", "ibm-granite", "openai", "tencent",
           "baidu", "inclusionAI", "thinkingmachines", "HuggingFaceTB", "stepfun-ai",
           "amazon", "apple", "salesforce", "servicenow", "snowflake", "databricks", "LiquidAI",
           "ai21labs", "cohere", "01-ai"]

ARENAS = [  # LMArena config, title, what it measures
    ("text", "Text", "Overall chat quality, by blind human votes"),
    ("webdev", "WebDev", "Building working web apps from a prompt"),
    ("vision", "Vision", "Understanding images"),
    ("search", "Search", "Answering with web search"),
    ("text_to_image", "Image generation", "Text to image"),
    ("image_edit", "Image editing", "Editing an image from instructions"),
    ("text_to_video", "Video generation", "Text to video"),
]
EPOCH = [  # file, title, score column, unit, what it measures
    ("gpqa_diamond.csv", "GPQA Diamond", "mean_score", "%", "PhD-level science questions"),
    ("frontiermath.csv", "FrontierMath", "mean_score", "%", "Research-level maths problems"),
    ("swe_bench_verified.csv", "SWE-bench Verified (Epoch)", "mean_score", "%", "Fixing real GitHub issues"),
    ("simplebench_external.csv", "SimpleBench", "Score (AVG@5)", "%", "Everyday reasoning that trips models up"),
    ("terminalbench_external.csv", "Terminal-Bench", "Accuracy mean", "%", "Agentic tasks in a real terminal"),
    ("metr_time_horizons_external.csv", "METR time horizon", "Time horizon", "min", "Length of task an agent completes half the time"),
]

EFFORT = r"(minimal|low|medium|high|xhigh|max|promax|unknown|thinking|reasoning|preview|exp|latest|instruct|chat)"


def key(name):
    """One comparable key per model: lower case, no org prefix, no effort/date suffixes."""
    n = (name or "").lower().split("/")[-1]
    n = re.sub(r"\(.*?\)", " ", n)
    n = re.sub(r"[_\s]+" + EFFORT + r"\b", " ", n)
    n = re.sub(r"\b20\d\d-?\d\d-?\d\d\b", " ", n)
    n = re.sub(r"[^a-z0-9.]+", "-", n).strip("-")
    n = re.sub(r"-(" + EFFORT + r")$", "", n)
    return re.sub(r"[^a-z0-9]", "", n.replace(".", "p"))   # "gemini-4.1" and "Gemini 4.1" meet


def get(url, tries=3, **kw):
    """GET with a couple of retries: public data servers time out now and then."""
    timeout = kw.pop("timeout", 40)
    for attempt in range(tries):
        try:
            r = requests.get(url, headers=UA, timeout=timeout, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt == tries - 1:
                raise




def bare_id(mid):
    """The id with any vendor prefix maker_of() recognised stripped off, so
    'us.anthropic.claude-opus-5' and 'anthropic.claude-opus-5' key the same."""
    parts = mid.split(".")
    if len(parts) >= 3 and parts[0].lower() in REGION_CODES and re.fullmatch(r"[a-z][a-z0-9]*", parts[1].lower()):
        return ".".join(parts[2:])
    if len(parts) >= 2 and re.fullmatch(r"[a-z][a-z0-9]*", parts[0].lower()) and parts[0].lower() not in REGION_CODES:
        return ".".join(parts[1:])
    if mid.count("/") == 1:
        return mid.split("/", 1)[1]
    return mid


def maker_of(pid, model_id):
    """Who actually made a model, from its own id -- not who happens to host it.
    Bedrock-style ids carry the vendor as a dot segment, with an optional region
    prefix ("us.amazon.ergo-1.0" -> amazon); gateway ids carry it before a slash
    ("qwen/qwen3-max" -> qwen). Falls back to the provider itself only when the
    provider is a known first-party lab; otherwise the model is skipped rather
    than attributed to whoever happens to resell or route it."""
    mid = model_id or ""
    parts = mid.split(".")
    cands = []
    if len(parts) >= 3 and parts[0].lower() in REGION_CODES:
        cands.append(parts[1])
    if len(parts) >= 2:
        cands.append(parts[0])
    for c in cands:
        cl = c.lower()
        if cl not in REGION_CODES and norm_vendor(cl) in KNOWN_MAKERS:
            return norm_vendor(cl), KNOWN_MAKERS[norm_vendor(cl)]
    if mid.count("/") == 1:   # "org/model", not a multi-segment path like "accounts/x/models/y"
        v = norm_vendor(mid.split("/")[0])
        if v in KNOWN_MAKERS:   # unknown orgs on gateways are resellers or stealth names: skipped
            return v, KNOWN_MAKERS[v]
    if pid.lower() in LABS:
        return pid.lower(), LABS[pid.lower()]
    return None, None


def from_models_dev(since):
    """Every provider on models.dev, not a fixed list of labs: grouped by the model's
    own maker (maker_of), so a lab with no first-party provider of its own -- Amazon,
    say -- is still caught wherever Bedrock or a gateway lists its models. A model's
    release date is the earliest date any provider lists it."""
    data = get("https://models.dev/api.json").json()
    out = {}
    for pid, provider in data.items():
        for m in (provider.get("models") or {}).values():
            mid, name = m.get("id") or "", m.get("name") or m.get("id") or ""
            if not name or RESELLER_RE.search(mid) or RESELLER_RE.search(name) or VARIANT_RE.search(mid):
                continue
            maker_key, lab = maker_of(pid, mid)
            if not maker_key:
                continue
            k = key(bare_id(mid) or name)
            rel = m.get("release_date") or ""
            cost, lim = m.get("cost") or {}, m.get("limit") or {}
            row = {
                "key": k, "name": name, "lab": lab, "released": rel, "open_weights": bool(m.get("open_weights")),
                "context": lim.get("context"), "max_output": lim.get("output"),
                "price_in": cost.get("input"), "price_out": cost.get("output"),
                "input": (m.get("modalities") or {}).get("input", []), "output": (m.get("modalities") or {}).get("output", []),
                "reasoning": bool(m.get("reasoning")), "description": m.get("description") or "",
                "source": f"https://models.dev/?search={mid}",
            }
            if k not in out:
                out[k] = row
                continue
            existing = out[k]
            if rel and (not existing["released"] or rel < existing["released"]):
                existing["released"] = rel
            for f in ("price_in", "price_out", "context", "max_output", "description"):
                if existing.get(f) in (None, "") and row.get(f) not in (None, ""):
                    existing[f] = row[f]
    return {k: v for k, v in out.items() if v["released"] >= since}


def from_huggingface(since):
    out = {}
    for org in HF_ORGS:
        try:
            items = get("https://huggingface.co/api/models", params={"author": org, "sort": "createdAt", "direction": -1, "limit": 20}).json()
        except requests.RequestException:
            continue
        for m in items:
            created = (m.get("createdAt") or "")[:10]
            if created < since or (m.get("likes") or 0) < 25:
                continue
            name = m["id"].split("/")[-1]
            k = key(name)
            if re.search(r"(gguf|awq|gptq|fp8|bf16|int4|mlx|base$|lora)", k):   # quantisations and adapters
                continue
            lab = MAKER_NAMES.get(org.lower(), org)
            out.setdefault(k, {"key": k, "name": name, "lab": lab, "released": created, "open_weights": True,
                               "likes": m.get("likes"), "downloads": m.get("downloads"),
                               "source": f"https://huggingface.co/{m['id']}", "pipeline": m.get("pipeline_tag")})
    return out


def from_lmarena():
    boards = {}
    for config, title, desc in ARENAS:
        url = "https://datasets-server.huggingface.co/filter"
        params = {"dataset": "lmarena-ai/leaderboard-dataset", "config": config, "split": "latest",
                  "where": "\"category\"='overall'", "orderby": "\"rank\"", "offset": 0, "length": 15}
        try:
            rows = [r["row"] for r in get(url, params=params, timeout=60).json().get("rows", [])]
        except requests.RequestException as exc:   # one arena down: keep the others
            print(f"  ✗ LMArena {config}: {exc}", file=sys.stderr)
            continue
        if not rows:
            continue
        boards[f"arena-{config}"] = {
            "title": title, "group": "LMArena", "what": desc, "unit": "Elo", "higher": True,
            "updated": rows[0]["leaderboard_publish_date"], "source": "https://lmarena.ai/leaderboard",
            "rows": [{"key": key(r["model_name"]), "model": r["model_name"], "org": r["organization"],
                      "score": round(r["rating"]), "ci": round((r["rating_upper"] - r["rating_lower"]) / 2),
                      "votes": int(r["vote_count"] or 0), "open": (r.get("license") or "").lower() not in ("proprietary", ""),
                      "rank": int(r["rank"])} for r in rows],
        }
    return boards


def from_epoch():
    z = zipfile.ZipFile(io.BytesIO(get("https://epoch.ai/data/benchmark_data.zip", timeout=90).content))
    boards = {}
    for fname, title, col, unit, desc in EPOCH:
        rows = list(csv.DictReader(io.TextIOWrapper(z.open(fname), encoding="utf-8")))
        best = {}
        for r in rows:
            try:
                v = float(r[col])
            except (ValueError, KeyError):
                continue
            k = key(r["Model version"])
            if k not in best or v > best[k]["score"]:
                best[k] = {"key": k, "model": r["Model version"], "org": r.get("Organization", ""), "score": v,
                           "released": r.get("Release date", ""), "agent": r.get("Agent", "")}
        top = sorted(best.values(), key=lambda r: -r["score"])[:15]
        for i, r in enumerate(top):
            r["rank"] = i + 1
            r["score"] = round(r["score"] * 100, 1) if unit == "%" else round(r["score"])
        boards["epoch-" + fname.split(".")[0].replace("_external", "")] = {
            "title": title, "group": "Epoch AI", "what": desc, "unit": unit, "higher": True,
            "updated": max((r["released"] for r in top), default=""), "source": "https://epoch.ai/benchmarks", "rows": top,
        }
    return boards


def from_swebench():
    data = get("https://raw.githubusercontent.com/SWE-bench/swe-bench.github.io/master/data/leaderboards.json").json()
    board = next(b for b in data["leaderboards"] if b["name"] == "Verified")
    best = {}
    for r in board["results"]:
        for m in (r.get("tags") or []):
            pass
        model = r.get("model_display") or r.get("name")
        k = key(model)
        v = float(r.get("resolved") or 0)
        if k not in best or v > best[k]["score"]:
            best[k] = {"key": k, "model": model, "org": r.get("model_org") or "", "score": v, "agent": r.get("name", ""),
                       "released": r.get("model_release_date") or "", "date": r.get("date") or ""}
    top = sorted(best.values(), key=lambda r: -r["score"])[:15]
    for i, r in enumerate(top):
        r["rank"] = i + 1
        r["score"] = round(r["score"], 1)
    return {"swebench-verified": {"title": "SWE-bench Verified", "group": "SWE-bench", "what": "Fixing real GitHub issues, as submitted",
                                  "unit": "%", "higher": True, "updated": max((r["date"] for r in top), default=""),
                                  "source": "https://www.swebench.com", "rows": top}}


def from_openrouter():
    out = {}
    for m in get("https://openrouter.ai/api/v1/models").json()["data"]:
        if m["id"].startswith("openrouter/") or ":" in m["id"]:
            continue
        p = m.get("pricing") or {}
        try:
            pin, pout = float(p.get("prompt") or 0) * 1e6, float(p.get("completion") or 0) * 1e6
        except ValueError:
            continue
        k = key(m["id"])
        if pin and (k not in out or pin < out[k]["in"]):
            out[k] = {"in": round(pin, 3), "out": round(pout, 3), "id": m["id"],
                      "name": (m.get("name") or m["id"]).split(": ", 1)[-1]}
    return out


# Model-family names worth looking for in a headline. Not exhaustive: this is a
# soft safety net ("possibly missed"), not the tracker itself.
BRANDS = ["GPT", "Claude", "Gemini", "Llama", "Grok", "Qwen", "DeepSeek", "Mistral", "Mixtral", "Phi",
          "Nova", "GLM", "Ernie", "Kimi", "MiniMax", "Ergo", "Sonnet", "Opus", "Haiku", "Ling", "Hunyuan",
          "Command", "Pixtral", "Codestral", "Jamba", "Granite", "Reka", "Olmo", "Nemotron", "Palmyra"]
MENTION_RE = re.compile(r"\b(?:" + "|".join(BRANDS) + r")\b(?:[ -][A-Za-z0-9][A-Za-z0-9.]*){0,3}")


def news_cross_check(releases, boards, days=7):
    """Model names the paper's AI stories mentioned in the last `days` editions that
    the tracker doesn't know about, by headline only (a soft check, not a parser)."""
    editions_dir = os.path.join(ROOT, "editions")
    if not os.path.isdir(editions_dir):
        return []
    try:
        import edition_md
    except ImportError:
        return []
    known = {r["key"] for r in releases.values()}
    for b in boards.values():
        known.update(row["key"] for row in b.get("rows", []))
    dates = sorted((d for d in os.listdir(editions_dir) if os.path.exists(os.path.join(editions_dir, d, "edition.md"))), reverse=True)[:days]
    missed, seen = [], set()
    for d in dates:
        try:
            ed = edition_md.parse(open(os.path.join(editions_dir, d, "edition.md")).read())
        except Exception:
            continue
        for s in ed.get("stories", []):
            if s.get("topic") != "AI":
                continue
            headline = s.get("headline", "")
            for m in MENTION_RE.finditer(headline):
                name = m.group(0).strip()
                k = key(name)
                if not k or k in seen or any(k in kk or kk in k for kk in known):
                    continue
                seen.add(k)
                missed.append({"name": name, "headline": headline, "date": d})
    return missed


HISTORY = os.path.join(ROOT, "data", "history", "models.json")


def update_history(releases, boards, prices, today):
    """What's new since the last run: releases first seen today, top-10 moves on any
    board, and price changes. A small history file (first-seen dates, yesterday's
    ranks and prices) is kept for next time; this function returns today's band."""
    prev = {}
    if os.path.exists(HISTORY):
        try:
            prev = json.load(open(HISTORY))
        except (ValueError, OSError):
            prev = {}
    first_seen = dict(prev.get("first_seen") or {})
    prev_ranks, prev_prices = prev.get("board_ranks") or {}, prev.get("prices") or {}
    today_s = today.isoformat()

    new_releases = []
    for k, r in releases.items():
        if k not in first_seen:
            first_seen[k] = today_s
            if prev:   # first run ever: nothing is "new", it's just the first snapshot
                new_releases.append({"key": k, "name": r["name"], "lab": r["lab"], "released": r["released"]})

    moves, ranks_now = [], {}
    for bid, b in boards.items():
        ranks_now[bid] = {row["key"]: row["rank"] for row in b["rows"][:10]}
        old = prev_ranks.get(bid) or {}
        if not prev:
            continue
        for row in b["rows"][:10]:
            was = old.get(row["key"])
            if was is None:
                moves.append({"model": row["model"], "board": b["title"], "rank": row["rank"], "kind": "entered"})
            elif was != row["rank"] and was > row["rank"]:
                moves.append({"model": row["model"], "board": b["title"], "rank": row["rank"], "delta": was - row["rank"], "kind": "up"})

    price_changes = []
    if prev:
        for k, p in prices.items():
            was = prev_prices.get(k)
            if was and (was.get("in") != p.get("in") or was.get("out") != p.get("out")):
                name = releases.get(k, {}).get("name") or p.get("name") or was.get("name") or p.get("id") or k
                price_changes.append({"key": k, "name": name, "was_in": was.get("in"), "now_in": p.get("in")})

    json.dump({"first_seen": first_seen, "board_ranks": ranks_now, "prices": prices, "updated": today_s},
              open(HISTORY, "w"), indent=1)
    band = {"new_releases": new_releases, "moves": moves[:20], "price_changes": price_changes[:20],
            "is_first_run": not bool(prev)}
    # the archive: today's band, saved once, for site_v2.py's /models/<date> pages. Only
    # committed by data-refresh.yml when it's worth a page -- an empty day isn't saved.
    if prev and (new_releases or moves or price_changes):
        archive_dir = os.path.join(ROOT, "content", "models")
        os.makedirs(archive_dir, exist_ok=True)
        path = os.path.join(archive_dir, f"{today_s}.json")
        if not os.path.exists(path):
            json.dump({"desk": "models", "date": today_s, "band": band}, open(path, "w"), indent=1, ensure_ascii=False)
    return band


def main():
    today = datetime.now(timezone.utc).date()
    since = (today - timedelta(days=120)).isoformat()
    aliases = {}
    alias_path = os.path.join(ROOT, "config", "model_aliases.json")
    if os.path.exists(alias_path):
        aliases = {key(k): key(v) for k, v in json.load(open(alias_path)).get("aliases", {}).items()}

    sources, boards = [], {}
    def run(name, url, fn, *a):
        try:
            res = fn(*a)
            sources.append({"name": name, "url": url, "ok": True})
            return res
        except Exception as exc:  # one source down must not sink the page
            sources.append({"name": name, "url": url, "ok": False, "error": str(exc)[:160]})
            print(f"  ✗ {name}: {exc}", file=sys.stderr)
            return {}

    releases = run("models.dev", "https://models.dev", from_models_dev, since)
    hf = run("Hugging Face Hub", "https://huggingface.co/models", from_huggingface, (today - timedelta(days=30)).isoformat())
    boards.update(run("LMArena", "https://lmarena.ai/leaderboard", from_lmarena))
    boards.update(run("Epoch AI Benchmarking Hub", "https://epoch.ai/benchmarks", from_epoch))
    boards.update(run("SWE-bench", "https://www.swebench.com", from_swebench))
    prices = run("OpenRouter", "https://openrouter.ai/models", from_openrouter)

    for k, v in hf.items():   # open weights seen on HF but not (yet) on models.dev
        releases.setdefault(k, v)
    for b in boards.values():
        for r in b["rows"]:
            r["key"] = aliases.get(r["key"], r["key"])

    os.makedirs(os.path.dirname(HISTORY), exist_ok=True)
    today_band = update_history(releases, boards, prices, today)
    possibly_missed = news_cross_check(releases, boards)

    json.dump({"fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "sources": sources,
               "releases": sorted(releases.values(), key=lambda r: r["released"], reverse=True),
               "boards": boards, "market_prices": prices, "today": today_band, "possibly_missed": possibly_missed},
              open(OUT, "w"), indent=1, ensure_ascii=False)
    ok = sum(s["ok"] for s in sources)
    print(f"{ok}/{len(sources)} sources ok · {len(releases)} models released since {since} · "
          f"{len(boards)} leaderboards · {len(prices)} market prices · {len(possibly_missed)} possibly missed → {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
