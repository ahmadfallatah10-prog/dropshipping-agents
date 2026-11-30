#!/usr/bin/env python3
"""Kie.ai content-generation helper for the AI Organic Dropshipping project.

Read-only commands (free, no credits spent):
  credits                      Current Kie credit balance.
  refresh                      Re-download model docs + live pricing into tools/kie/data/.
  models [--type T] [--q TEXT] [--refs]
                               List image/video models with reference support and cheapest price.
  show MODEL                   Full parameters, reference inputs and every price row of one model.
  prices TEXT                  Search price rows.
  cheapest --type T [--q TEXT] [--res RES] [--seconds N] [--refs] [--audio yes|no] [--top N]
                               Rank options by cost for a requirement.
  estimate MODEL --row N [--seconds S] [--count K]
                               Exact credit / USD estimate for one price row.
  status TASK_ID               Task state, result URLs and credits actually consumed.
  download-url URL             Temporary download link for a Kie result file.

Credit-spending command (needs the user's explicit approval of the quoted cost):
  generate MODEL --input JSON --approved-credits N
                               Submits a createTask job. Refuses without --approved-credits,
                               and refuses if N exceeds the current balance.

Auth: the API key is injected by the session's network proxy for api.kie.ai.
Outside that environment set KIE_API_KEY.
"""
import argparse
import json
import os
import re
import sys
import urllib.parse
import urllib.request

API = "https://api.kie.ai"
DOCS = "https://docs.kie.ai"
USD_PER_CREDIT = 0.005  # Kie standard rate; bonus-credit packs make effective price slightly lower.
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
CATALOG = os.path.join(DATA, "catalog.json")
PRICES = os.path.join(DATA, "prices.json")
REFERENCE_MD = os.path.join(DATA, "model-reference.md")

# Parameters that carry reference media (images / videos / audio / elements).
REF_KEYS = re.compile(
    r"(image|img|frame|reference|ref_|_ref|video_url|video_urls|elements|subject|character|mask|audio_url|audio_urls|style|input_urls|files?_url|^task_id$)",
    re.I,
)

# Price rows whose anchor has no ?model= parameter: map the kie.ai page slug to model ids.
FAMILY = {
    "/veo-3-1": ["veo-3-1", "veo/extend"],
    "/gemini-omni-1-1-flash": ["google/gemini-omni-flash-1-1"],
    "/gemini-omni-1-2-flash": ["google/gemini-omni-flash-1-2", "google/gemini-omni-flash-1-2-extend"],
    "/gemini-omni": ["gemini-omni-video"],
    "/seedance-2-5": ["bytedance/seedance-2-5"],
    "/seedance-2-5-flash": ["bytedance/seedance-2-5-flash"],
    "/seedance-2-0-mini": ["bytedance/seedance-2-mini"],
    "/gpt-image-2-5": ["gpt-image-2-5-flare-text-to-image", "gpt-image-2-5-flare-image-to-image",
                       "gpt-image-2-5-sunburst-text-to-image", "gpt-image-2-5-sunburst-image-to-image"],
    "/kling-3-0": ["kling-3.0/video"],
    "/kling-3-0-turbo": ["kling/v3-turbo-image-to-video", "kling/v3-turbo-text-to-video"],
    "/kling-4-0": ["kling-4.0/keyframe-to-video", "kling-4.0/reference-to-video"],
    "/kling-2-6": ["kling-2.6/image-to-video", "kling-2.6/text-to-video"],
    "/kling-3-motion-control": ["kling-3.0/motion-control"],
    "/kling-2.6-motion-control": ["kling-2.6/motion-control"],
    "/wan-animate": ["wan/2-2-animate-move", "wan/2-2-animate-replace"],
    "/wan3.0-video-prime": ["wan/3-0-video-prime"],
    "/wan3.0-video": ["wan/3-0-video"],
    "/wan-speech-to-video-turbo": ["wan/2-2-a14b-speech-to-video-turbo"],
    "/wan-2-7-image": ["wan/2-7-image", "wan/2-7-image-pro"],
    "/minimax-h3": ["minimax-h3/text-to-video", "minimax-h3/image-to-video", "minimax-h3/reference-to-video"],
    "/grok-imagine-video-1.5": ["grok-imagine-video-1-5-preview"],
    "/nano-banana-2-1": ["nano-banana-2-1"],
    "/nano-banana-2": ["nano-banana-2"],
    "/nano-banana-2-lite": ["nano-banana-2-lite"],
    "/nano-banana-pro": ["nano-banana-pro"],
    "/nano-banana": ["google/nano-banana", "google/nano-banana-edit"],
    "/qwen-image-2.1": ["qwen2-1/text-to-image", "qwen2-1/image-to-image"],
    "/qwen-image": ["qwen/text-to-image", "qwen/image-to-image"],
    "/qwen/image-edit": ["qwen/image-edit"],
    "/seedream-5-0-pro": ["seedream/5-pro-text-to-image", "seedream/5-pro-image-to-image"],
    "/seedream": ["bytedance/seedream"],
    "/image-upscaler": ["kie/image-upscale"],
    "/video-upscaler": ["video/upscale"],
    "/topaz-video-upscaler": ["topaz/video-upscale"],
    "/topaz-image-upscale": ["topaz/image-upscale"],
    "/recraft-remove-background": ["recraft/remove-background"],
    "/recraft-crisp-upscale": ["recraft/crisp-upscale"],
    "/flux-kontext-api": ["flux1-kontext"],
    "/4o-image-api": ["4o-image-api"],
    "/z-image": ["z-image"],
    "/ideogram/character": ["ideogram/character"],
    "/volcengine-video-to-video-lip-sync": ["volcengine/video-to-video-lip-sync"],
    "/infinitalk": ["infinitalk/from-audio"],
}


# Prices missing from the live feed, copied from the model's kie.ai page (re-check on refresh).
MANUAL_PRICES = [
    {"desc": "Kling 2.1 Master, image-to-video, 5s", "kind": "video", "models": ["kling/v2-1-master-image-to-video"], "credits": 252.0, "unit": "per video", "page": "https://kie.ai/kling/v2-1"},
    {"desc": "Kling 2.1 Master, image-to-video, 10s", "kind": "video", "models": ["kling/v2-1-master-image-to-video"], "credits": 504.0, "unit": "per video", "page": "https://kie.ai/kling/v2-1"},
    {"desc": "Kling 2.1 Master, text-to-video, 5s", "kind": "video", "models": ["kling/v2-1-master-text-to-video"], "credits": 252.0, "unit": "per video", "page": "https://kie.ai/kling/v2-1"},
    {"desc": "Kling 2.1 Master, text-to-video, 10s", "kind": "video", "models": ["kling/v2-1-master-text-to-video"], "credits": 504.0, "unit": "per video", "page": "https://kie.ai/kling/v2-1"},
]


# ---------------------------------------------------------------- HTTP

def http(method, url, body=None, timeout=60):
    headers = {"Content-Type": "application/json", "User-Agent": "kie-cli/1.0"}
    key = os.environ.get("KIE_API_KEY")
    if key and url.startswith(API):
        headers["Authorization"] = "Bearer " + key
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw = r.read().decode()
    try:
        return json.loads(raw)
    except ValueError:
        return raw


def api(method, path, body=None):
    res = http(method, API + path, body)
    if isinstance(res, dict) and res.get("code") not in (200, None):
        sys.exit(f"Kie API error {res.get('code')}: {res.get('msg')}")
    return res


def balance():
    return float(api("GET", "/api/v1/chat/credit")["data"])


# ---------------------------------------------------------------- data

def load(path):
    if not os.path.exists(path):
        sys.exit(f"{path} missing - run: python3 tools/kie/kie.py refresh")
    with open(path) as f:
        return json.load(f)


def short(text, n=240):
    text = re.sub(r"\s+", " ", text or "").strip()
    return text if len(text) <= n else text[: n - 1] + "…"


def parse_spec(md):
    import yaml  # only needed for refresh

    m = re.search(r"^```yaml\n(.*?)^```\s*$", md, re.S | re.M)
    return yaml.safe_load(m.group(1)) if m else None


def clean_overview(text):
    text = re.split(r"#+\s*(Query Task Status|Related Resources|查询任务状态)", text or "")[0]
    text = re.sub(r"<Card[^>]*>.*?</Card>|<CardGroup[^>]*>|</CardGroup>|:::\s*\w*(\[\])?|#+\s*Overview", " ", text, flags=re.S)
    return short(text, 700)


def merged(schema):
    """Flatten oneOf/anyOf/allOf variants into one schema (union of properties)."""
    if not isinstance(schema, dict):
        return {}
    out = {k: v for k, v in schema.items() if k not in ("oneOf", "anyOf", "allOf")}
    props = dict(out.get("properties") or {})
    req = list(out.get("required") or [])
    for key in ("allOf", "oneOf", "anyOf"):
        for sub in schema.get(key) or []:
            sub = merged(sub)
            for k, v in (sub.get("properties") or {}).items():
                props.setdefault(k, v)
            if key == "allOf":
                req += [r for r in sub.get("required") or [] if r not in req]
            for kk in ("type", "description", "enum", "items", "maxItems"):
                if kk in sub and kk not in out:
                    out[kk] = sub[kk]
    if props:
        out["properties"] = props
    out["required"] = req
    return out


def extract(doc_url, spec):
    out = []
    for path, ops in (spec.get("paths") or {}).items():
        for method, op in ops.items():
            if not isinstance(op, dict):
                continue
            body = (((op.get("requestBody") or {}).get("content") or {}).get("application/json") or {})
            schema = body.get("schema") or {}
            props = schema.get("properties") or {}
            model = None
            if "model" in props:
                model = (props["model"].get("enum") or [props["model"].get("default")])[0]
            if not model:
                ex = body.get("example") or {}
                model = ex.get("model") if isinstance(ex, dict) else None
            if not model:
                mm = re.search(r'"model"\s*:\s*"([^"]+)"', json.dumps(op))
                model = mm.group(1) if mm else None
            if "input" in props:
                inp = merged(props["input"])
            else:
                inp = {"properties": {k: v for k, v in props.items() if k not in ("model", "callBackUrl")},
                       "required": schema.get("required", [])}
            params = {}
            for k, v in (inp.get("properties") or {}).items():
                v = merged(v)
                p = {"type": v.get("type")}
                for kk in ("enum", "default", "minimum", "maximum", "maxItems", "minItems", "maxLength"):
                    if kk in v:
                        p[kk] = v[kk]
                items = v.get("items")
                if isinstance(items, dict) and items.get("type") == "object":
                    p["item_fields"] = list((items.get("properties") or {}).keys())
                p["desc"] = short(v.get("description"))
                params[k] = p
            tag = (op.get("tags") or [""])[0].replace("docs/en/", "")
            kind = "video" if "Video" in tag else "image" if "Image" in tag else "other"
            refs = {k: {"maxItems": p.get("maxItems"), "type": p["type"], "desc": p["desc"][:140]}
                    for k, p in params.items()
                    if REF_KEYS.search(k) and p["type"] in ("string", "array", "object")
                    and not re.search(r"(aspect|ratio|resolution|size|quality|format|strength|weight|count|num|seed|mode)$", k, re.I)}
            out.append({
                "model": model, "kind": kind, "family": tag.split("/")[-1].strip(),
                "summary": op.get("summary"), "method": method.upper(), "path": path,
                "doc": doc_url, "required": inp.get("required", []), "params": params,
                "reference_inputs": refs, "overview": clean_overview(op.get("description")),
            })
    return out


def refresh(_args):
    os.makedirs(DATA, exist_ok=True)
    idx = http("GET", DOCS + "/llms.txt")
    pages = []
    for line in idx.splitlines():
        m = re.search(r"\((https://docs\.kie\.ai/[^)]+\.md)\)", line)
        if not m or "/cn/" in m.group(1) or "allback" in line:
            continue
        if re.search(r"(Image\s+Models|Video Models)", line) or re.search(
                r"/(common-api/(get-account-credits|download-url)|market/common/get-task-detail|file-upload-api/upload-file-url)\.md", m.group(1)):
            pages.append(m.group(1))
    pages = sorted(set(pages))
    catalog, failed = [], []
    for i, url in enumerate(pages, 1):
        try:
            spec = parse_spec(http("GET", url))
            if spec:
                catalog.extend(extract(url, spec))
            else:
                failed.append(url)
        except Exception as e:  # keep going; report at end
            failed.append(f"{url} ({e})")
        if sys.stderr.isatty():
            print(f"\rdocs {i}/{len(pages)}", end="", file=sys.stderr)
    print(f"parsed {len(pages)} doc pages", file=sys.stderr)
    rows, page = [], 1
    while True:
        res = http("POST", API + "/client/v1/model-pricing/page",
                   {"pageNum": page, "pageSize": 100, "modelDescription": "", "interfaceType": ""})
        d = res["data"]
        rows += d["records"]
        if page >= d["pages"]:
            break
        page += 1
    kinds = {m["model"]: m["kind"] for m in catalog if m["model"]}
    prices = []
    for r in rows:
        if r["interfaceType"] not in ("image", "video"):
            continue
        u = urllib.parse.urlparse(r.get("anchor") or "")
        q = urllib.parse.parse_qs(u.query).get("model")
        desc = r["modelDescription"].lower()
        if q:
            models = [q[0]]
            # Rows like "Text /Image to Video" or "text-to-image / image-to-image" cover both siblings.
            if re.search(r"text\s*/\s*image|text-to-image\s*/\s*image-to-image", desc):
                for a, b in (("image-to-video", "text-to-video"), ("text-to-image", "image-to-image"),
                             ("image-to-image", "text-to-image")):
                    if a in q[0]:
                        models.append(q[0].replace(a, b))
        else:
            models = [m for m in FAMILY.get(u.path, []) if kinds.get(m, r["interfaceType"]) == r["interfaceType"]]
            ext = [m for m in models if "extend" in m]
            if ext:
                models = ext if "extend" in desc else [m for m in models if "extend" not in m]
        models = [m for m in models if m in kinds or q]
        prices.append({
            "desc": r["modelDescription"], "kind": r["interfaceType"], "models": models,
            "credits": float(r["creditPrice"]), "unit": r["creditUnit"], "usd": float(r["usdPrice"]),
            "fal_usd": float(r["falPrice"]) if r.get("falPrice") not in (None, "") else None,
            "page": r.get("anchor"),
        })
    for r in MANUAL_PRICES:
        prices.append(dict(r, usd=r["credits"] * USD_PER_CREDIT, fal_usd=None, manual=True))
    with open(CATALOG, "w") as f:
        json.dump({"source": DOCS + "/llms.txt", "models": catalog}, f, indent=1)
    with open(PRICES, "w") as f:
        json.dump({"source": API + "/client/v1/model-pricing/page", "usd_per_credit": USD_PER_CREDIT,
                   "rows": prices}, f, indent=1)
    write_reference(catalog, prices)
    unmapped = sorted({p["page"] for p in prices if not p["models"]})
    print(f"{len(catalog)} endpoints, {len(prices)} image/video price rows saved to {DATA}")
    if failed:
        print("Pages not parsed:", *failed, sep="\n  ")
    if unmapped:
        print("Price rows not linked to a model id (add to FAMILY):", *unmapped, sep="\n  ")


# ---------------------------------------------------------------- pricing helpers

# Rows that are surcharges / add-ons / post-processing rather than a full generation.
ADDON = re.compile(r"(add-on|upscal|remove background|\binput\b(?! ?video)|input image|\(each\)|first image free|moderation|lip.?sync|get 1080p|get 4k|human-identification|subject-detection|layer.?decomposition|segment)", re.I)


def rows_for(model, prices):
    return [r for r in prices if model in r["models"]]


def duration_of(desc):
    m = re.search(r"(\d+(?:\.\d+)?)\s*s\b", desc)
    return float(m.group(1)) if m else None


def cost(row, seconds=None, count=1):
    """Return (credits, note). None credits = cannot be estimated exactly."""
    unit = row["unit"]
    if unit == "per second":
        if not seconds:
            return None, "needs --seconds"
        return row["credits"] * seconds * count, f"{row['credits']} cr/s × {seconds}s × {count}"
    if unit == "per 2 images":
        return row["credits"] * count, f"{row['credits']} cr per call (2 images) × {count}"
    if unit in ("per image", "per video", "per request", "per upscale", "per generation"):
        return row["credits"] * count, f"{row['credits']} cr {unit} × {count}"
    return None, f"billed {unit} - estimate from token/megapixel usage; confirm with a quote range"


def max_seconds(row, cat):
    """Longest clip the row's model(s) can produce per call, from the duration param (None = unknown)."""
    best = None
    for mid in row["models"]:
        p = cat.get(mid, {}).get("params", {}).get("duration") or {}
        vals = [float(v) for v in p.get("enum", []) if str(v).replace(".", "").isdigit()]
        if "maximum" in p:
            vals.append(float(p["maximum"]))
        if vals:
            best = max(best or 0, max(vals))
    return best


def per_second(row):
    if row["unit"] == "per second":
        return row["credits"]
    if row["unit"] == "per video":
        d = duration_of(row["desc"])
        return row["credits"] / d if d else None
    return None


def fmt_usd(credits):
    return f"${credits * USD_PER_CREDIT:,.3f}"


# ---------------------------------------------------------------- commands

def cmd_credits(_a):
    b = balance()
    print(f"{b:g} credits  (~{fmt_usd(b)} at ${USD_PER_CREDIT}/credit)")


def cmd_models(a):
    cat = load(CATALOG)["models"]
    prices = load(PRICES)["rows"]
    for m in cat:
        if m["kind"] not in ("image", "video") or not m["model"]:
            continue
        if a.type and m["kind"] != a.type:
            continue
        if a.q and a.q.lower() not in (m["model"] + " " + (m["summary"] or "")).lower():
            continue
        if a.refs and not m["reference_inputs"]:
            continue
        rs = rows_for(m["model"], prices)
        cheapest = min(rs, key=lambda r: r["credits"]) if rs else None
        price = f"from {cheapest['credits']:g} cr {cheapest['unit']}" if cheapest else "price: see page"
        refs = ",".join(f"{k}{'≤'+str(v['maxItems']) if v.get('maxItems') else ''}"
                        for k, v in m["reference_inputs"].items()) or "-"
        print(f"{m['kind']:5} {m['model']:45} {price:32} refs: {refs}")


def cmd_show(a):
    cat = load(CATALOG)["models"]
    prices = load(PRICES)["rows"]
    hits = [m for m in cat if m["model"] == a.model] or [m for m in cat if a.model in (m["model"] or "")]
    if not hits:
        sys.exit("No such model. Try: models --q " + a.model)
    for m in hits:
        print(f"# {m['model']}  ({m['kind']}, {m['family']})\n{m['summary']}\nDocs: {m['doc']}\n")
        print(m["overview"], "\n")
        print("Parameters (input):")
        for k, p in m["params"].items():
            req = "*" if k in m["required"] else " "
            extra = []
            for kk in ("enum", "default", "minimum", "maximum", "maxItems", "maxLength"):
                if kk in p:
                    extra.append(f"{kk}={p[kk]}")
            if p.get("item_fields"):
                extra.append("fields=" + ",".join(p["item_fields"]))
            print(f" {req} {k} ({p['type']}) {' '.join(extra)}\n      {p['desc']}")
        print("\nReference inputs:", ", ".join(m["reference_inputs"]) or "none")
        rs = rows_for(m["model"], prices)
        print("\nPrice rows (use the index with `estimate`):")
        for i, r in enumerate(prices):
            if r in rs:
                print(f"  [{i}] {r['credits']:g} cr {r['unit']} (~${r['usd']:g})  {r['desc']}" + ("  (from model page)" if r.get("manual") else ""))
        if not rs:
            print("  NO PRICE IN FEED - do not estimate; check the model's kie.ai page / playground first.")
        print()


def cmd_prices(a):
    prices = load(PRICES)["rows"]
    q = a.text.lower()
    for i, r in enumerate(prices):
        if q in (r["desc"] + " " + " ".join(r["models"])).lower():
            print(f"[{i}] {r['credits']:g} cr {r['unit']} (~${r['usd']:g})  {r['desc']}  -> {', '.join(r['models']) or r['page']}")


def cmd_cheapest(a):
    prices = load(PRICES)["rows"]
    cat = {m["model"]: m for m in load(CATALOG)["models"] if m["model"]}
    ranked = []
    for i, r in enumerate(prices):
        if r["kind"] != a.type:
            continue
        text = (r["desc"] + " " + " ".join(r["models"])).lower()
        if a.q and not all(t in text for t in a.q.lower().split()):
            continue
        if a.res and a.res.lower() not in r["desc"].lower():
            continue
        if a.audio == "no" and re.search(r"with (native )?audio|with audio", r["desc"], re.I):
            continue
        if a.audio == "yes" and re.search(r"no (native )?audio|without audio|no audio", r["desc"], re.I):
            continue
        if a.refs and not any(cat.get(m, {}).get("reference_inputs") for m in r["models"]):
            continue
        if not a.include_addons and ADDON.search(r["desc"] + " " + " ".join(r["models"])):
            continue
        # "with video (input)" rates bill input-video seconds + output seconds; only for video-to-video jobs.
        if bool(re.search(r"with video|video input(?! no)|, video input", r["desc"], re.I)
                and not re.search(r"no video input", r["desc"], re.I)) != bool(a.video_input):
            continue
        if a.type == "video":
            fixed = r["unit"] == "per video"
            d = duration_of(r["desc"])
            if a.seconds and max_seconds(r, cat) is not None and max_seconds(r, cat) < a.seconds:
                continue
            if fixed and not d:
                ranked.append((r["credits"], i, r, "fixed price per clip - check clip length"))
                continue
            ps = per_second(r)
            if ps is None:
                continue
            if fixed and a.seconds and d and abs(d - a.seconds) > 0.01:
                continue
            total = r["credits"] if fixed else ps * (a.seconds or 1)
            ranked.append((total, i, r, f"{ps:.2f} cr/s"))
        else:
            c, _ = cost(r)
            if c is None:
                continue
            ranked.append((c, i, r, r["unit"]))
    ranked.sort(key=lambda x: x[0])
    label = f"for {a.seconds}s" if a.type == "video" and a.seconds else ("per second" if a.type == "video" else "per call")
    print(f"Cheapest {a.type} options {label}:")
    for total, i, r, note in ranked[: a.top]:
        print(f"  [{i}] {total:8.2f} cr  {fmt_usd(total):>8}  ({note})  {r['desc']}  -> {', '.join(r['models']) or r['page']}")


def cmd_estimate(a):
    prices = load(PRICES)["rows"]
    r = prices[a.row]
    if a.model not in r["models"]:
        print(f"warning: row [{a.row}] is not linked to {a.model} ({', '.join(r['models'])})")
    c, note = cost(r, a.seconds, a.count)
    print(f"Model:   {a.model}\nOption:  {r['desc']}\nRate:    {r['credits']:g} cr {r['unit']}")
    if c is None:
        print("Estimate: not exact -", note)
        return
    b = balance()
    print(f"Estimate: {c:g} credits (~{fmt_usd(c)})  [{note}]")
    print(f"Balance:  {b:g} credits -> {b - c:g} after")


def cmd_status(a):
    d = api("GET", "/api/v1/jobs/recordInfo?taskId=" + urllib.parse.quote(a.task_id))["data"]
    out = {k: d.get(k) for k in ("taskId", "model", "state", "failCode", "failMsg", "costTime", "creditsConsumed")}
    try:
        out["result"] = json.loads(d.get("resultJson") or "{}")
    except ValueError:
        out["result"] = d.get("resultJson")
    print(json.dumps(out, indent=1))


def cmd_download(a):
    print(api("POST", "/api/v1/common/download-url", {"url": a.url})["data"])


def cmd_generate(a):
    if a.approved_credits is None:
        sys.exit("REFUSED: generation spends credits. Quote the cost to the user, get explicit approval, "
                 "then pass --approved-credits <approved amount>.")
    try:
        inp = json.loads(a.input)
    except ValueError as e:
        sys.exit(f"--input is not valid JSON: {e}")
    b = balance()
    if a.approved_credits > b:
        sys.exit(f"REFUSED: approved {a.approved_credits:g} credits exceeds balance {b:g}.")
    body = {"model": a.model, "input": inp}
    if a.callback:
        body["callBackUrl"] = a.callback
    print(f"Submitting {a.model} (approved ≤ {a.approved_credits:g} cr, balance {b:g})", file=sys.stderr)
    res = api("POST", "/api/v1/jobs/createTask", body)
    print(json.dumps(res.get("data"), indent=1))
    print("Check with: python3 tools/kie/kie.py status <taskId>  (reports creditsConsumed)", file=sys.stderr)


# ---------------------------------------------------------------- reference doc

def write_reference(catalog, prices):
    L = ["# Kie.ai image & video model reference", "",
         "Generated by `python3 tools/kie/kie.py refresh` from docs.kie.ai and the live Kie pricing feed. "
         "Do not edit by hand. 1 credit = $0.005 (standard rate).", ""]
    for kind in ("image", "video"):
        L += [f"## {kind.title()} models", "",
              "| Model id | Family | Reference inputs | Key options | Price rows (credits) |",
              "|---|---|---|---|---|"]
        for m in sorted((m for m in catalog if m["kind"] == kind and m["model"]), key=lambda m: m["model"]):
            refs = "<br>".join(f"`{k}`" + (f" ≤{v['maxItems']}" if v.get("maxItems") else "")
                               for k, v in m["reference_inputs"].items()) or "—"
            opts = []
            for k in ("resolution", "aspect_ratio", "duration", "quality", "image_size", "output_format", "mode", "sound", "generate_audio", "n", "num_images"):
                p = m["params"].get(k)
                if p and p.get("enum"):
                    opts.append(f"{k}: {'/'.join(map(str, p['enum']))[:80]}")
                elif p:
                    opts.append(k)
            rs = rows_for(m["model"], prices)
            pr = "<br>".join(f"{r['credits']:g} {r['unit'].replace('per ', '/')} — {r['desc'][:70]}" for r in rs[:8])
            if len(rs) > 8:
                pr += f"<br>…+{len(rs) - 8} more (`show {m['model']}`)"
            L.append(f"| `{m['model']}` | {m['family']} | {refs} | {'<br>'.join(opts) or '—'} | {pr or 'see docs'} |")
        L.append("")
    with open(REFERENCE_MD, "w") as f:
        f.write("\n".join(L) + "\n")


# ---------------------------------------------------------------- main

def main():
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("credits").set_defaults(f=cmd_credits)
    sp.add_parser("refresh").set_defaults(f=refresh)
    p = sp.add_parser("models"); p.add_argument("--type", choices=["image", "video"]); p.add_argument("--q"); p.add_argument("--refs", action="store_true"); p.set_defaults(f=cmd_models)
    p = sp.add_parser("show"); p.add_argument("model"); p.set_defaults(f=cmd_show)
    p = sp.add_parser("prices"); p.add_argument("text"); p.set_defaults(f=cmd_prices)
    p = sp.add_parser("cheapest"); p.add_argument("--type", choices=["image", "video"], required=True); p.add_argument("--q"); p.add_argument("--res"); p.add_argument("--seconds", type=float); p.add_argument("--refs", action="store_true"); p.add_argument("--audio", choices=["yes", "no"]); p.add_argument("--top", type=int, default=15); p.add_argument("--include-addons", action="store_true"); p.add_argument("--video-input", action="store_true", help="only rows billed with a reference/input video"); p.set_defaults(f=cmd_cheapest)
    p = sp.add_parser("estimate"); p.add_argument("model"); p.add_argument("--row", type=int, required=True); p.add_argument("--seconds", type=float); p.add_argument("--count", type=int, default=1); p.set_defaults(f=cmd_estimate)
    p = sp.add_parser("status"); p.add_argument("task_id"); p.set_defaults(f=cmd_status)
    p = sp.add_parser("download-url"); p.add_argument("url"); p.set_defaults(f=cmd_download)
    p = sp.add_parser("generate"); p.add_argument("model"); p.add_argument("--input", required=True); p.add_argument("--approved-credits", type=float); p.add_argument("--callback"); p.set_defaults(f=cmd_generate)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
