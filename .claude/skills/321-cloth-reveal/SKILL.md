---
name: 321-cloth-reveal
description: Generate a 3-2-1 cloth-reveal product video on Higgsfield (Seedance 2.0, ~7s, 9:16). Use this skill whenever the user asks for a "321", "3-2-1", "countdown reveal", "cloth reveal", "cover reveal", or any product-reveal clip where a covered product is unveiled after a countdown. Always follow this skill's exact timeline and realism rules — do not improvise the beat structure.
---

# 3-2-1 Cloth Reveal

A locked short-form video format: a person counts down "Three... two... one!" while teasing a cloth covering a product, fakes out with "Let's see how it comes out!", pauses, then rips the cloth off in one motion to reveal the product. Runs on Higgsfield via MCP.

## Required inputs from the user

Before generating, you need:
1. **The avatar/person** — either a Higgsfield Element ID (preferred, insert with `<<<UUID>>>` placeholder syntax in the prompt text) or a full text description.
2. **The product** — what's under the cloth (text description, and/or a reference image passed via `medias` with `role: image_references`).
3. **The setting** — a plain everyday location (craft table, kitchen counter, market booth, etc.).

If the user doesn't supply these, ask. Never stack two Element placeholders in one prompt (causes face drift) — use one Element reference plus a text description or `medias` image for the second subject.

## Generation parameters (non-negotiable)

- Model: **Seedance 2.0** (`seedance_2_0`, `mode: std` — `fast` cannot output 1080p)
- `generate_audio: True`
- `resolution: 1080p`
- Aspect ratio: **9:16**
- Duration: **7 seconds** (`duration: 7`; whole numbers only)
- One generation per request. Do not batch extra variations, angles, or takes unless explicitly asked.

## Realism rules (apply to every prompt, every time)

Seedance defaults to a cinematic look and must be explicitly overridden in the prompt text:

- Authentic candid **iPhone 12** handheld look, unpolished
- **f/16, tack-sharp edge to edge, deep depth of field**
- Flat, true-to-life natural lighting only
- Explicitly ban: blur, bokeh, depth-of-field falloff, cinematic color grading, dramatic/moody/backlit/studio lighting
- No on-screen text or captions unless the user asks
- Subject must not look composited/"pasted in": match light direction and white balance between subject and scene, include contact shadows and physical contact points, subject focus no sharper than the rest of the frame

## The locked timeline (write it into the prompt exactly like this)

```
0.0-2.5s — She counts "Three... two... one!" and gives a small
teasing tug on the cloth on each number. The cloth stays fully on
the product every time — it never lifts or slides off.
2.5-4.0s — Still holding the cloth fully in place, no pulling, she
says "Let's see how it comes out!"
4.0-4.7s — A short beat of silence. She doesn't move.
4.7-5.2s — One single fast, sharp rip that whips the cloth
completely out of frame.
5.2-7.0s — [PRODUCT] is revealed, sitting still on the table, held
in clean sharp focus.
```

Also state in the prompt: the covered shape must read as the **same size and footprint** as the product underneath (no size jump at the reveal), and the camera stays locked and handheld-natural throughout.

## Prompt template

```
[AVATAR — Element placeholder or description] stands behind a table
with a cloth-covered shape on it. Handheld iPhone 12 video, candid
and unpolished, f/16 — tack-sharp edge to edge, deep focus, flat
true-to-life natural lighting. No blur, no bokeh, no depth-of-field
falloff, no cinematic color grading, no dramatic or moody lighting.
Plain everyday [SETTING].

Timeline, exactly:
[insert the locked timeline above, with the product filled in]

The covered shape must read as the same size and footprint as the
product underneath — no size jump at the reveal. Camera stays locked
and handheld-natural throughout. No on-screen text.
```

## Workflow notes

- Capture the **job ID at submission time** — never rely on the generations feed to find it later.
- After the clip renders, check the two beats that fail most often: (1) the teasing tugs — the model tends to lift the cloth early; (2) the size match between covered shape and revealed product. If either breaks, tell the user what failed and quote the cost of a retry with those constraints emphasized. Regenerate only after they agree.
- If the user's media (product photo, avatar image) isn't in Higgsfield yet, upload it directly: `media_upload`, PUT the bytes to the returned `upload_url` with curl, then `media_confirm`. If the file can't be read or the PUT fails, use `media_upload_widget`. For media already in Higgsfield, get the UUID from `show_medias`.
- The template says "she". Match the pronouns to the avatar.

## Wearables and soft goods

A cloth over a loose garment reads as a shapeless pile, and the model may blend the two fabrics. For hoodies, wearable blankets and similar items:

- Give the product a defined shape: a neat folded stack, or a hoodie on a tabletop display form.
- Use a thin, plain cloth in a color and texture that clearly contrast with the product.
- State the product's exact color, texture and folded size in the prompt so the revealed item matches the real one.

## Before generating and publishing

- Quote the credit cost and get the user's go-ahead before generating.
- "Let's see how it comes out!" can suggest the speaker made the product. Keep the line by default, but do not pair it with captions claiming the item is handmade or made to order unless that is true. If the user wants a neutral line, offer "Let's see what's under here!"
- Turn on the platform's AI-generated content label when posting.
- Follow the Quality Control rules in the project's CLAUDE.md. Never publish without the user's explicit authorization.
