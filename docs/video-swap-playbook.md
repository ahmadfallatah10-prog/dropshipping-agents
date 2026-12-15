# Video Product-Swap Playbook (Kie)

How we turn a competitor's short-form video into ours, or make one from our own footage. It's built from the jobs that worked: the matcha tumbler car video, the Matcha Girl office video, and Starbucks x Matcha Girl.

## 1. Owner's standing preferences (always apply)

- **Tool:** use **Kie** (api.kie.ai), not Higgsfield, even if the request says "Genjutsu".
- **Copy the competitor exactly:**
  - same motions, timing, camera, framing, product size and position;
  - don't overcomplicate it; only swap what was asked.
- **Product:** must look exactly like our design.
  - Same size and shape as the competitor's product.
  - **No lid or cover** on the holder unless the competitor has one.
  - If the competitor's holder sits **in a hole** (desk grommet, car cup holder), ours must sit in the hole in **every** frame, never standing on top.
- **Captions:** remove all caption text. **Never blur** anything, ever.
- **Branding:**
  - remove competitor branding from the product;
  - keep store/brand scenery only when the owner asks (e.g. "Starbucks x Matcha" kept the curtain, staff and logo);
  - the shelves revealed under the curtain show our product.
- **American flag keychain tag** in the scene (on keys or the desk) whenever the competitor has one.
- **Temperature display:**
  - dark until the finger presses the button, at the same moment as in the competitor's video;
  - then small, thin digits in the competitor's style, with a small icon underneath;
  - **Hot = red "50°C". Cold = blue "5°C".** Only the digits and icon glow, never the whole button or rim;
  - digits must be upright and readable;
  - no big numbers or big snowflakes.
- **Coffee:** a real latte (natural light-brown with a foam heart), never caramel-looking.
- **Cold drink:**
  - Pepsi becomes a **Coca-Cola classic** can;
  - after chilling, the can shows **realistic, dull, patchy matte frost**, like the competitor's: no sparkles, glitter, glow or mist, because shiny looks AI;
  - the logo stays readable.
- **Background:** change it only "a little" if asked (e.g. trees outside the windows, a few plants). Never change the camera angle or floor.
- **Credits:** be careful with them.
  - Inspect every result before stitching.
  - Report the credits used and the balance after each delivery.
  - Admit mistakes and wasted runs.
- **Delivery:**
  - send the video plus a side-by-side with the competitor;
  - commit it to `output/`;
  - never publish anywhere without explicit authorization.

## 2. Assets

| File | What |
|---|---|
| `assets/products/matcha-girl-green-tumbler.jpg` | Sage green "Matcha Girl" holder (current main design) |
| `assets/products/pink-tumbler.jpg` | Pink tumbler design (car video) |
| `assets/products/display-ref-hot-50C-red.jpg` | Reference crop: red 50°C display |
| `assets/products/display-ref-cold-5C-blue.jpg` | Reference crop: blue 5°C display (only the digits recolored) |
| `assets/products/display-ref-cold-raw.jpg` | Reference crop: white-blue 5°C display |

Uploaded Kie files expire after 24h, so re-upload the references for each job.

## 3. Kie API cheat sheet

The proxy injects auth; send `Authorization: Bearer dummy`.

- **Upload:**
  - `POST https://kieai.redpandaai.co/api/file-stream-upload`
  - fields: `-F file=@x -F uploadPath=kieai/<job> -F fileName=x`
  - returns `data.downloadUrl`
- **Create a task:**
  - `POST https://api.kie.ai/api/v1/jobs/createTask`
  - body: `{"model": ..., "input": {...}}`
- **Poll:**
  - `GET https://api.kie.ai/api/v1/jobs/recordInfo?taskId=...`
  - fields: `data.state` (waiting/success/fail), `resultJson.resultUrls[0]`, `creditsConsumed`
- **Balance:** `GET https://api.kie.ai/api/v1/chat/credit`

**Models:**

- **`wan/2-7-videoedit` (main tool):**
  - input 2–10s;
  - `video_url`, `prompt`, `negative_prompt`, a single `reference_image`, `resolution: 720p`;
  - costs about 32 credits for ~3s, 48 for ~3.5s, 64 for 4–5s;
  - keeps motion and geometry of the input very well;
  - "upstream timed out" failures cost nothing, so just resubmit; jobs sometimes sit in "waiting" for 20–30 min.
- **`happyhorse/video-edit`:**
  - 3–60s, up to 5 reference images;
  - about 56 credits/s, so expensive;
  - tends to drift size and position. Avoid unless needed.

## 4. Workflow that works

1. **Analyze the competitor video:**
   - `ffprobe` for duration, size and fps;
   - scene cuts: `ffmpeg -i src.mp4 -vf "select='gt(scene,0.25)',showinfo" -f null -`;
   - a contact sheet: `fps=2,scale=160:-1,tile=8x5`.
2. **Split** into 3–4 parts at scene cuts, each 2–10s, e.g. intro/store, hot coffee, cold can. Use `-an`; the original audio goes back on at the end.
3. **Edit each part from the ORIGINAL competitor clip** with Wan and the product image as `reference_image`.
   - Put everything into one detailed prompt: swap, size/position ("sunk inside the hole… in every frame"), display behavior, latte, can swap and frost, caption removal ("completely, with no blur"), flag keychain, "keep the same hand, motion, camera movement and timing".
   - Use the negative prompt for known failures, e.g. `standing on desk, lid, caramel coffee, big digit, glowing button, sparkles, blur, caption text`.
4. **Inspect before moving on:**
   - a contact sheet of the original vs. the edit (top/bottom rows);
   - zoomed crops of the display, the product base and the can.
5. **Fix one thing at a time** with a short follow-up Wan pass on the edited clip: "Change only X… nothing else changes".
   - For displays, give a **reference crop of the exact readout**. Make it by cropping a good frame and, if needed, recoloring only the digits with PIL (a fully tinted reference makes the whole scene glow).
6. **Splice instead of re-rolling.** Stacked passes can undo earlier wins, e.g. a digit fix removed the frost. When one version is right before a scene cut and another after, combine them at the cut with `trim`/`concat`. That costs no credits.
7. **Bad last half-second** (e.g. the can swinging into the lens): trim to the last clean frame and hold it with `tpad=stop_mode=clone:stop_duration=0.45`.
8. **Stitch with the original audio:**
   ```
   ffmpeg -nostdin -y -i p1.mp4 -i p2.mp4 -i p3.mp4 -i source.mp4 -filter_complex "[0:v]fps=30,scale=720:1280,setsar=1[a];[1:v]fps=30,scale=720:1280,setsar=1[b];[2:v]fps=30,scale=720:1280,setsar=1[c];[a][b][c]concat=n=3:v=1:a=0[v]" -map "[v]" -map 3:a -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest final.mp4
   ```
   Always use `-nostdin` inside shell loops.
9. **Side-by-side for review:** `[0:v]scale=540:960[l];[1:v]scale=540:960[r];[l][r]hstack`.
10. **Deliver:**
    - copy to `output/<name>-vN.mp4`;
    - commit and push;
    - send the video and the side-by-side;
    - state the credits used, the balance, and any remaining flaws honestly.

## 5. Lessons learned (mistakes not to repeat)

- **Blurring** a caption before the AI edit leaves permanent blur patches. Remove captions with the AI itself.
- **Editing an edit:** if an earlier AI version got the position wrong (the holder on the table), fixing it from that version fails. Redo that part **from the original clip**.
- Check **which part** of the video the owner means before spending credits. Compare their screenshot with the side-by-side.
- **Prompt wording:**
  - "Small digits like the original" without a reference gave "55", "56" or garbled digits. A reference crop fixed it.
  - "Frost" without "matte, no sparkles" looked shiny and AI. Add "realistic, dull, uneven matte patches, no glitter or mist".
- AI text on the product (e.g. "Matcha Girl") can come out misspelled in some shots. Check the close-ups and tell the owner.
- **Size:** match the competitor's product size and shape, even though the owner first said "bigger".
