# AI Organic Dropshipping — Project Instructions

## Business
- Model: AI Organic Dropshipping targeting American consumers.
- Niche: cozy wearable apparel, winter comfort, couples.
- Stack: Shopify, AutoDS, Higgsfield, Kie.ai, CapCut, MyFatoorah, ChatGPT, Claude.

## Kie.ai content generation
- Kie.ai is a permanent image/video generation tool (one API and one credit balance across Veo, Kling, Seedance, Wan, Nano Banana, Seedream, GPT Image, Flux and more). Load the `kie-ai` skill (`.claude/skills/kie-ai/SKILL.md`) for any Kie work.
- Tooling: `tools/kie/kie.py` (CLI) with model docs, parameters, reference-input support and live prices in `tools/kie/data/`. Refresh with `python3 tools/kie/kie.py refresh`.
- Pick the most cost-efficient model that meets the creative requirements (format, resolution, duration, product fidelity and reference images, audio), and name one higher-quality alternative.
- **Never spend Kie credits without the user's explicit approval.** Always give the estimated cost (credits, USD and the balance after) before any generation, and wait for approval of that exact quote. Any change means a new quote.
- Generate only through `kie.py generate --approved-credits <N>`. A hook blocks any other route to task creation, and a permission rule asks the user every time.
- Content: four original short-form videos daily across Instagram, TikTok, YouTube, Facebook.

## Quality Control
- A dedicated QC subagent, `quality-control` (defined in `.claude/agents/quality-control.md`), acts as Head of Quality Control.
- Route any product research, marketing, hook, script/storyboard, prompt, image, video, social account, Shopify store, performance/financial or business-decision work to `quality-control` for review when a quality assessment or approval is needed.
- When the user explicitly activates QC as the final gate for a workflow, nothing is published or executed until `quality-control` returns APPROVED **and** the user gives business authorization.
- QC approval is quality approval only; final business authorization always belongs to the user.
- Never publish, purchase, modify or delete anything (Shopify, AutoDS, Higgsfield, social platforms) without the user's explicit authorization.
