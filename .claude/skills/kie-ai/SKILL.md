---
name: kie-ai
description: Kie.ai image and video generation for the AI Organic Dropshipping business. Use whenever the user wants product images, lifestyle stills, ad creatives, AI video clips, image-to-video animation, reference-based (product/character) generation, upscaling or background removal through Kie.ai, asks which Kie model is cheapest or best for a creative brief, asks what a Kie generation would cost, or asks about Kie credits, models, parameters or reference-image support. Covers model selection by cost efficiency, cost quotes and the mandatory approval gate before any credit is spent.
---

# Kie.ai content generation

Kie.ai is one API with one credit balance (1 credit = $0.005 standard rate) that serves many third-party image and video models: Veo 3.1, Kling, Seedance, Wan, Grok Imagine, Hailuo, PixVerse, LTX, Vidu, Runway, Nano Banana, Seedream, GPT Image, Flux, Qwen, Ideogram, Imagen and others.

Everything lives in `tools/kie/`:

| File | What it is |
|---|---|
| `tools/kie/kie.py` | CLI. Read-only commands plus the single guarded `generate` command |
| `tools/kie/data/model-reference.md` | Human-readable table of every image/video model: reference inputs, key options and price rows |
| `tools/kie/data/catalog.json` | Every endpoint's full parameter schema (types, enums, limits, required fields), parsed from docs.kie.ai |
| `tools/kie/data/prices.json` | Every image/video price row from Kie's live pricing feed, linked to model ids |

Auth is automatic: the cloud environment's network proxy injects the Kie API key for `api.kie.ai`. Never put a key in code, files, chat or commits.

## NON-NEGOTIABLE: spending rules

1. **Never spend credits without the user's explicit approval of a specific quote.** Generating, extending, upscaling, editing, background removal, moderation and every `createTask` call cost credits.
2. **Always quote before you generate.** The quote must include the model, the key parameters, the price row, the units, the total in credits and USD, and the balance before and after.
3. Approval covers **only that quote**. Re-quote and get approval again if anything changes: model, resolution, duration, count, audio, reference video or retries.
4. Submit only through `python3 tools/kie/kie.py generate ... --approved-credits <N>`, where N is the approved total. Never call `createTask` with curl or other code. A PreToolUse hook blocks raw `createTask` calls, and a permission rule makes `generate` prompt the user every time.
5. When a run of several generations is approved, `--approved-credits` on each call is that call's share of the total. Track the running total against the approved amount and stop before going over it.
6. After every task, run `status <taskId>` and report `creditsConsumed` (the actual charge) against the quote. If they differ, say so.
7. If the user says "don't generate yet" or only asks for options or prices, stop at the quote.
8. These rules apply to subagents too. A subagent may research models and prepare quotes, but may never run `generate`.

The CLAUDE.md rules still apply on top of this. Content meant for publishing goes through `quality-control`, and nothing is published without the user's business authorization.

## Workflow

### 1. Pin down the creative requirements
Get or infer these, and state any assumption you make:
- **Output:** image or video. For video, text-to-video, image-to-video (animate a still), first/last-frame, reference-to-video (keep a product or character consistent), video-to-video edit, motion control, lip-sync/avatar, extend or upscale.
- **Fidelity to the real product:** does the garment's exact print, color and texture have to survive? If so, prefer image-to-video from a real product photo, or a reference-to-video model, over pure text-to-video.
- **Format:** for TikTok, Reels and Shorts, use 9:16. Check that the model supports 9:16; some only offer `auto` (follows the input image) or 16:9.
- **Resolution:** 720p is usually enough for organic short-form; 1080p is the premium tier; 4K is rarely worth it.
- **Duration** per clip, **native audio** yes/no (we usually add music and voice in CapCut, so audio-off rows are cheaper), and **count** (variants × clips).

### 2. Shortlist the cheapest models that meet those requirements
```bash
python3 tools/kie/kie.py cheapest --type video --seconds 5 --res 720 --refs --top 15
```
```bash
python3 tools/kie/kie.py cheapest --type image --q "image to image" --top 15
```
```bash
python3 tools/kie/kie.py models --type video --refs
```
```bash
python3 tools/kie/kie.py show <model-id>
```
- `cheapest` ranks full generations only. It hides add-on and surcharge rows (`--include-addons` shows them) and rows billed with an input video (`--video-input` shows those, only for video-to-video jobs). It skips models whose maximum clip length is shorter than `--seconds`.
- `show` lists every parameter, its allowed values and limits, the reference inputs (with max counts) and every price row with an index.
- Check the parameter schema before quoting. A model whose `aspect_ratio` lacks 9:16, or whose duration options can't reach the target, isn't a candidate.
- Cheapest is not automatically best. Give a recommendation with the cheapest option that meets the bar, plus one step up in quality and what the extra money buys. When quality is uncertain, propose a single low-cost test clip before a batch.

### 3. Quote
```bash
python3 tools/kie/kie.py estimate <model-id> --row <index> --seconds <s> --count <n>
```
The estimate prints credits, USD and the balance after. Present the quote like this:

> **Quote:** `kling-4.0/reference-to-video`, 720p, no video input, 9:16, 5 s, 2 variants
> Price row [106]: 28.5 cr/s → 28.5 × 5 × 2 = **285 credits (~$1.43)**. Balance 846 → 561.
> Cheaper alternative: … Higher quality: …
> **Approve 285 credits?**

Then stop and wait for the answer.

### 4. Generate (only after explicit approval)
```bash
python3 tools/kie/kie.py generate <model-id> --input '<json input object>' --approved-credits <N>
```
The `--input` object holds the model's input fields exactly as `show` lists them. Do not wrap them in another `input` key; the CLI adds `model` and `input`. Reference media must be public HTTPS URLs; Shopify CDN and AutoDS product image URLs work. Kie's own upload host (`kieai.redpandaai.co`) is not on this environment's network allowlist, and uploads there are deleted after 24 h.

### 5. Collect and verify
```bash
python3 tools/kie/kie.py status <taskId>
```
- The states run waiting, then queuing, then generating, then success or fail. Poll sparingly: first check after about 15 s for an image or about 60 s for a video, then every 30–60 s.
- Report the result URLs and `creditsConsumed` against the quote.
- Kie deletes generated media after **14 days**. Use `download-url` for a temporary download link, and save anything we keep.
- Route outputs that are meant for publishing to `quality-control`.

## Billing details that change the quote

- **Per second:** credits × seconds × count. **Per video/image:** a flat price per output. **Veo 3.1:** a flat price per clip (4, 6 or 8 s; reference-to-video only does 8 s).
- **"with video" / "video input" rows** (Seedance 2.x, Kling 4.0, MiniMax H3 and others) have a lower per-second rate, but bill **input-video seconds + output seconds**. Use them only for video-to-video or reference-video jobs, and count both durations.
- **Per-reference surcharges** apply on some models (for example Kling Image 4.0 and MiniMax H3 at 0.5 cr per reference image, Qwen 3 input images, and "first image free" on Seedream 5 Pro). Add them to the quote; `show` lists them.
- **Token-billed models** (GPT Image 2.5/2.6 Flare/Sunburst rows "per million tokens") cannot be quoted exactly. Give a range, or prefer a flat-priced model such as `gpt-image-2-6/economy-*` at 5 cr per image.
- **No price in the feed:** Runway (`runway`, `runway/gen4-aleph`, `runway/extend-ai-video`), Seedance 2.5 Draft and the OmniHuman detection helpers. Don't quote these from memory. Tell the user the price has to be confirmed on the kie.ai model page or playground, or pick a priced alternative.
- Kling 2.1 Master prices come from its kie.ai page (`(from model page)` in `show`), not from the feed.
- Rates can change. If pricing data is older than about two weeks, or a quote looks off, run `refresh` before quoting.

## Price snapshot (2026-11-30, run `refresh` for current prices)

Full generations only, cheapest first. Use the CLI for exact rows.

**Images (per image):** Z-Image 0.8 · Flux 3 Klein 1K 1.6 (text-to-image and edit) · MiniMax H3 Image 1–2K 1.8 · Seedream 5 Flash 3.24 (text-to-image and image-to-image) · Ideogram v3 Turbo 3.5 · Seedream 5.5 1–1.5K 3.6 · Nano Banana 2.1 1K 4 · Qwen Image 2.1 1K 4 · GPT Image 2.6 Economy 1K 5 · Nano Banana Pro 1–2K 18.

**Video, 720p, 5 s, no audio, image-to-video:** Seedance v1 Pro Fast 16 · Wan 2.6 Flash 20 · Grok Imagine 22.5 · Seedance v1 Lite 22.5 · Veo 3.1 Lite 30 per clip (up to 8 s) · Seedance v1 Pro 30 · PixVerse v6 36 · LTX 2.5 Fast 54 · Kling 3.0 Omni 75.5.

**Video, 1080p, 8 s:** Veo 3.1 Lite 35 per clip · Grok Imagine 64 · Veo 3.1 Fast 65 · Gemini Omni Flash 1.2 80 · Seedance v1 Lite 80 · Veo 3.1 Quality 255.

**Reference-to-video (product or character consistency):** Veo 3.1 Lite/Fast reference mode (1–3 images, 8 s) · Kling 4.0 reference (≤10 images, ≤7 elements; 28.5 cr/s at 720p) · Kling 4.0 Flash reference · Seedance 2 / 2 Fast / 2 Mini (≤9 images) · Vidu Q4 reference (≤15 images) · MiniMax H3 reference · HappyHorse reference · PixVerse v6 reference (≤7) · Wan 2.7 R2V.

**Editing and utility:** Recraft Remove Background 1 · Recraft Crisp Upscale 0.5 · KIE Video Upscale 1080p 1.5 cr/s · Topaz video upscale from 8 cr/s.

These are price facts, not quality rankings. Quality for our niche (cozy apparel, couples, winter lifestyle) has to be judged on test outputs through `quality-control`.

## Maintenance

- `python3 tools/kie/kie.py refresh` re-downloads docs.kie.ai (`llms.txt` plus every image/video model page) and the live pricing feed, then rewrites `tools/kie/data/`. It spends no credits. Run it when Kie launches models or changes prices, and commit the updated data.
- Any price row it reports as "not linked to a model id" needs a `FAMILY` entry in `kie.py`.
- The network allowlist has `docs.kie.ai` and `kie.ai` for docs and pricing. `api.kie.ai` is reachable through the saved credential.
