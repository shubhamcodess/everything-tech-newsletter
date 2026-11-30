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

# first-party providers on models.dev: the labs themselves, not resellers
LABS = {
    "openai": "OpenAI", "anthropic": "Anthropic", "google": "Google", "xai": "xAI", "mistral": "Mistral",
    "deepseek": "DeepSeek", "alibaba": "Alibaba (Qwen)", "moonshotai": "Moonshot AI", "zai": "Z.ai",
    "zhipuai": "Z.ai", "meta": "Meta", "nvidia": "NVIDIA", "cohere": "Cohere", "minimax": "MiniMax",
    "upstage": "Upstage", "xiaomi": "Xiaomi", "ai21": "AI21", "thinkingmachines": "Thinking Machines",
    "inception": "Inception", "perplexity": "Perplexity",
}
# Hugging Face orgs whose new checkpoints count as open-weight releases
HF_ORGS = ["meta-llama", "mistralai", "Qwen", "deepseek-ai", "google", "microsoft", "nvidia", "allenai",
           "moonshotai", "zai-org", "MiniMaxAI", "XiaomiMiMo", "ibm-granite", "openai", "tencent",
           "baidu", "inclusionAI", "thinkingmachines", "HuggingFaceTB", "stepfun-ai"]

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


def from_models_dev(since):
    data = get("https://models.dev/api.json").json()
    out = {}
    for pid, lab in LABS.items():
        for m in (data.get(pid) or {}).get("models", {}).values():
            k = key(m.get("id") or m["name"])
            rel = m.get("release_date") or ""
            cost, lim = m.get("cost") or {}, m.get("limit") or {}
            row = {
                "key": k, "name": m["name"], "lab": lab, "released": rel, "open_weights": bool(m.get("open_weights")),
                "context": lim.get("context"), "max_output": lim.get("output"),
                "price_in": cost.get("input"), "price_out": cost.get("output"),
                "input": (m.get("modalities") or {}).get("input", []), "output": (m.get("modalities") or {}).get("output", []),
                "reasoning": bool(m.get("reasoning")), "description": m.get("description") or "",
                "source": f"https://models.dev/?search={m.get('id')}",
            }
            if k not in out or rel > out[k]["released"]:
                out[k] = row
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
            out.setdefault(k, {"key": k, "name": name, "lab": org, "released": created, "open_weights": True,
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
            out[k] = {"in": round(pin, 3), "out": round(pout, 3), "id": m["id"]}
    return out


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

    json.dump({"fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"), "sources": sources,
               "releases": sorted(releases.values(), key=lambda r: r["released"], reverse=True),
               "boards": boards, "market_prices": prices},
              open(OUT, "w"), indent=1, ensure_ascii=False)
    ok = sum(s["ok"] for s in sources)
    print(f"{ok}/{len(sources)} sources ok · {len(releases)} models released since {since} · "
          f"{len(boards)} leaderboards · {len(prices)} market prices → {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
