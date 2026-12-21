---
name: store-point-pan-reveal
description: Produce the viral "shocked shopper point-and-pan" product reveal video on Higgsfield — an avatar in a store aisle gasps and points off-frame, then the camera whip-pans over to reveal the product on a retail shelf. Use this skill any time the user asks for a store reaction video, a pointing/gasping reveal, a POV-you-show-this-to-a-___ clip, a shocked-in-a-store shot, a shelf reveal, or wants a product revealed by a camera pan off a reacting person — even if they don't name the format. Also use it when recreating a competitor TikTok that follows this beat structure.
---

# Store Point-and-Pan Reveal

A two-stage Higgsfield format: generate one still of the reacting shopper, then animate that still into a single continuous shot that ends locked on the product.

The whole clip is **one take, no cuts**. The reveal is the pan, not an edit.

## Beat structure

| # | Beat | Timing |
|---|------|--------|
| 1 | Avatar frozen mid-reaction, pointing off-frame at something we can't see | opens on this |
| 2 | Audible sharp gasp; non-pointing hand flies up over the mouth | ~1s in |
| 3 | *(optional)* the drink in her other hand slips and drops out of frame | immediately after the gasp, no gap |
| 4 | Camera whip-pans in the direction she's pointing, off her and across the aisle | immediately, one continuous move |
| 5 | Pan lands and locks square on the retail shelf, product filling the frame | holds for the remainder |

Duration: **5s** for the silent version, **7s** if you need the gasp + drink drop + pan to all breathe.

## Stage 1 — the still

Model: `gpt_image_2`, `quality: high`, `9:16`, 2K. Quality defaults to low if you omit it — always set it.

Frame it as a handheld phone selfie in a bright big-box store aisle. What the still must contain:

- The avatar at medium framing, **body already turned and arm already extended**, pointing off toward one side of frame
- Empty aisle / shelving visible in the direction she's pointing — the pan needs somewhere to go
- Flat overhead fluorescent lighting, white shelving, generic red or blue accent signage at frame edge
- If the drink-drop variant: a visible iced coffee cup in her other hand

The product is **not** in this still. It only exists at the end of the pan.

Use a locked avatar reference element so the face is consistent across the line. Do not stack more than 2–3 reference elements in one prompt — stacking causes face drift. If you need both the avatar and the product locked, pass the avatar as the element and describe the product in text, or lock the product at Stage 2 (see "Locking the product").

## Stage 2 — the animation

Pass the still's **job ID** as `medias` → `role: start_image`. That's what carries the composition into the video.

**Silent version — Kling 3.0:**
```json
{
  "model": "kling3_0",
  "mode": "pro",
  "duration": 5,
  "aspect_ratio": "9:16",
  "sound": "off",
  "declined_preset_id": "24bae836-2c4a-48e0-89b6-49fcc0b21612",
  "medias": [{ "role": "start_image", "value": "<still job id>" }],
  "prompt": "..."
}
```

**Audio version (gasp, cup splash, ambient store tone) — Seedance 2.0:**
```json
{
  "model": "seedance_2_0",
  "generate_audio": true,
  "resolution": "1080p",
  "duration": 7,
  "aspect_ratio": "9:16",
  "medias": [{ "role": "start_image", "value": "<still job id>" }],
  "prompt": "..."
}
```

Kling 3.0 does support audio via `sound: "on"` if you'd rather stay on Kling for a dialogue-free gasp.

### Locking the product

The two models accept different media roles:

| Model | Ways to lock the product |
|---|---|
| Kling 3.0 | Product element in the prompt, **or** a still of the product on the shelf as `role: end_image`. Kling only accepts `start_image` and `end_image`; it has no general reference-image role. |
| Seedance 2.0 | Product element in the prompt, a product photo as `role: image_references`, **or** a shelf still as `role: end_image`. |

The `end_image` route also gives the pan an exact frame to land on. It needs a second still, so include that in the credit quote. Match the store, lighting and shelving to the first still.

Capture the job ID at submission time. Do not go looking for it in the generations feed afterward.

## The prompt template

Fill the bracketed slots. Everything else is load-bearing — the phrasing in each clause exists because a vaguer version of it failed.

> Handheld smartphone video inside a bright [GENERIC STORE TYPE, e.g. big-box home goods] aisle. The camera starts framed on [AVATAR DESCRIPTION — outfit, hair, distinguishing details]. Her expression is intensely shocked, eyes wide and locked unblinking on the same fixed point off to the side where she is pointing — her gaze never drifts or wanders, staying fixed in that one direction the entire time. Her pointing hand stays extended toward that fixed spot. Her other hand, the one not pointing, rises and presses over her mouth and lower face in a shocked gasp gesture, fingers together. She holds this pose with subtle natural life — gentle breathing, tiny micro-movements — but never changes her pose or expression and never turns.
>
> She lets out a sharp audible gasp. [DRINK VARIANT: The instant she gasps, the iced coffee cup slips from her other hand and falls straight out of the bottom of the frame. The camera does not tilt down and does not follow the cup — it stays level at her eye level the whole time.] With no hesitation and no holding beat, the camera immediately pans [LEFT/RIGHT] in one fast continuous move, following her pointing finger off of her and across the aisle. No cuts.
>
> The pan lands and locks off tight and square on a retail shelf display, holding steady for the rest of the clip with minimal dead space, the product filling the frame: [PRODUCT — either <<<ELEMENT-UUID>>> or a full physical description] on the shelf on display, with printed retail boxes stacked beside it, shelf-edge price tag strips, white pegboard.
>
> Bright flat overhead fluorescent retail lighting. Authentic candid iPhone 12 look, f/16 tack-sharp edge to edge for the entire pan, deep depth of field, no blur, no bokeh, no depth-of-field falloff, no cinematic color grading, no cinematic or dramatic lighting, true-to-life color.
>
> Audio: sharp audible gasp[, cup hitting the floor with a liquid splash], ambient store hum. No music, no background score, no dialogue, no spoken words.

### Happy variant

Same structure, swap the emotion block: expression is happy and excited, big genuine smile, eyes bright and crinkling above the hand, hand pressing over the mouth in delighted excitement instead of shock. Keep every other clause identical — especially the locked gaze.

### Retail box art

If the reveal is boxed product rather than the bare item, specify the packaging fully: box color, product name in the label, type style, a small logo shape, a photo of the product printed on the front, a size label in the corner. Layout that reads as real: one open display box on the top shelf, price tag strip below it, two identical closed boxes on the shelf beneath.

## Hard rules

1. **The realism lock is not optional.** Seedance and Kling both default to cinematic and must be overridden in every single prompt. Every generation carries the f/16 / no-bokeh / no-grading / iPhone 12 language.
2. **Locked gaze.** Without the explicit "never drifts or wanders" clause the model floats her eyes around the frame and the pointing reads as fake.
3. **No pause anywhere in the gasp → drop → pan chain.** State it as continuous unbroken action. Any implied beat and the model inserts dead air.
4. **Camera stays level.** The model wants to tilt down and follow the dropped cup. Ban it explicitly.
5. **One continuous pan.** No cuts, no second pan, no drifting back to her.
6. **Land tight on the product.** Say "locks off tight and square," "minimal dead space," "filling the frame" — otherwise the pan overshoots or ends on empty shelving.
7. **No on-screen caption or text overlay** unless it was explicitly requested.
8. **No brand names, franchise names, or trademarked characters** anywhere in the prompt. Describe designs by physical features only — silhouette, colors, materials, shapes.
9. **Generate exactly what was asked for.** One shot means one shot. Don't add extra angles or variations unprompted.
10. **Recreating a reference photo or competitor frame?** Match its exact composition and camera angle rather than reinterpreting it.

## Troubleshooting

| What went wrong | Fix in the prompt |
|---|---|
| Her eyes wander while pointing | Add gaze-lock clause: unblinking, fixed on the same point, never drifts |
| Dead beat before the pan | "No hesitation, no holding beat, in the same motion, one fluid continuous move" |
| Camera dives after the falling cup | "Camera does not tilt down, does not follow the cup, stays level at her eye level throughout" |
| Pan ends on empty shelf / product tiny in frame | "Locks off tight and square on the display, product filling the frame, minimal dead space" |
| Avatar looks pasted into the scene | Match light direction and white balance to the aisle, add contact shadows, keep her no sharper than the rest of the frame |
| Face changes mid-clip | You stacked too many reference elements — drop to one and describe the rest in text |
| Product shrinks or morphs at the reveal | Pass it as an element UUID rather than text, or lock it with a shelf still as `end_image`; on Seedance, a product photo as `image_references` also works |
| Clip looks like a movie | You dropped the realism lock — re-add the full f/16 / no-bokeh / no-grading block |

## Uploading your own reference

If the photo is attached and readable, upload it directly: `media_upload`, PUT the bytes to the returned `upload_url` with curl, then `media_confirm`. If the file can't be read or the PUT fails, use `media_upload_widget`. For a photo already in Higgsfield, get its media UUID from `show_medias`.

Then pass the UUID in `medias` with a role the model accepts: `image` for the GPT Image 2 still, `start_image` to animate that exact photo, or the roles in "Locking the product".

## Wearables and soft goods

For hoodies, wearable blankets and similar items, end on a neatly folded stack or a hanging display that shows the fabric, instead of stacked retail boxes. Replace the "printed retail boxes stacked beside it" clause to match. Only show retail packaging the customer will actually receive.

## Before generating and publishing

- Quote the credit cost and get the user's go-ahead before generating.
- Keep the store generic: no real retailer's name, logo or recognizable look, and no caption implying a retailer stocks the product.
- Turn on the platform's AI-generated content label when posting.
- Follow the Quality Control rules in the project's CLAUDE.md. Never publish without the user's explicit authorization.
