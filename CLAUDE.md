# AI Organic Dropshipping — Project Instructions

## Business
- Model: AI Organic Dropshipping targeting American consumers.
- Niche: cozy wearable apparel, winter comfort, couples.
- Stack: Shopify, AutoDS, Higgsfield, CapCut, MyFatoorah, ChatGPT, Claude.
- Content: four original short-form videos daily across Instagram, TikTok, YouTube, Facebook.

## Quality Control
- A dedicated QC subagent, `quality-control` (defined in `.claude/agents/quality-control.md`), acts as Head of Quality Control.
- Route any product research, marketing, hook, script/storyboard, prompt, image, video, social account, Shopify store, performance/financial or business-decision work to `quality-control` for review when a quality assessment or approval is needed.
- When the user explicitly activates QC as the final gate for a workflow, nothing is published or executed until `quality-control` returns APPROVED **and** the user gives business authorization.
- QC approval is quality approval only; final business authorization always belongs to the user.
- Never publish, purchase, modify or delete anything (Shopify, AutoDS, Higgsfield, social platforms) without the user's explicit authorization.

## Video Production
- For any competitor-video product swap or short-form video edit, first read `docs/video-swap-playbook.md`. It holds the owner's standing preferences (Kie only, no blur, red 50°C / blue 5°C, product in the hole, matte frost, etc.), the Kie API workflow and lessons learned.
- Product and display reference images live in `assets/products/`.
