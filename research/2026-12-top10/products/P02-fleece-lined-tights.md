# P02 — `fleece-lined-tights` (skin-illusion fleece tights, inclusive-shade angle)

- Phase: 2 (deep dive). Research date: 2026-12-01. Author: Product Research agent.
- Status: research recommendation for independent QC review. **This is not a final selection.** Nothing was imported, published, purchased, sourced or generated. No AutoDS or Higgsfield credits were spent. The only Higgsfield calls were cost *estimates*.
- Labels used: **VERIFIED** = observed through a tool or source in this task, with the date. **ESTIMATE** = my calculation from verified inputs. **ASSUMPTION** = a placeholder the user must confirm. **Not verified** = not confirmed.
- All TikTok Shop units and GMV figures are AutoDS TikTok Analytics estimates, not audited sales. Views are not sales.

---

## 0. Access log (what worked and what did not)

| Source | Result |
|---|---|
| AutoDS `get_tiktok_product_details` (4 tights listings) | Worked. Pulled 2026-12-01, about 13:00–15:00 UTC. |
| AutoDS `get_tiktok_product_videos` (sorted by `stats.play_count` and `created_at`) | Worked. This is the only source of video metrics. **I did not watch any video.** |
| AutoDS `get_tiktok_product_overview` (SWEET MAYHEM, 2026-11-01 to 2026-11-30) | Worked. |
| AutoDS `get_product_by_id` / `get_product_regions` (suppliers) | Worked. The private-supplier record overflowed and was read with Grep. Fields read: variations, prices, shipping, policy. |
| TikTok oEmbed (`www.tiktok.com/oembed`) | **Failed.** The host does not resolve in this session. No captions beyond the AutoDS `desc` field, no comments, no frames. |
| Meta Ad Library (`www.facebook.com/ads/library`) | **Failed.** The host does not resolve. Paid-ad status could not be checked. |
| whowhatwear.com, aol.com (article fetch) | **Failed.** The hosts do not resolve. I used WebSearch result summaries only, which are flagged as secondary. |
| Instagram, Amazon review pages, brand stores (SWEET MAYHEM, Tournesol, Melanin Fleece Tights) | Not accessed. Brand-site prices and offers are **Not verified**. |

---

## 1. Required product research report (section 12 format)

**Product Name:** Skin-illusion fleece-lined tights, "Shade-Matched" edition. Working name only. No brand or trademark is implied.

**Product Description:** Footed, high-waist thermal tights. The outer knit is sheer-looking, and the inside is brushed fleece in a skin tone, so the legs look bare or sheer but stay warm. Differentiation hypothesis: a curated shade range (Light / Tan / Bronze / Deep, aiming for 5–6 shades), a shade-finder chart and content, honest size guidance ("size up" built into the chart), and 2-pair bundles.

**Baseline Product:** The viral "fake translucent" fleece-lined tights. TikTok Shop sellers in this category include SWEET MAYHEM (#1 in Leggings), OEAK and Tournesol.

**Target Market:** United States. Basis: all four benchmark sellers have `seller_location: US`, and the demand data is US TikTok Shop. The UK and Northern Europe are a secondary hypothesis only. `get_product_regions` on the main AliExpress supplier shows **no UK/DE/FR/CA listing data** (only US and ALL), so a non-US launch is Not verified.

**Target Niche:** Women of colour and women with medium-to-deep skin tones who want the bare-leg look in winter. Also plus-size women. Secondary: women who want to wear skirts or dresses to the office, church or a date in winter.

**Ideal Customer:** A US woman aged 18–40, medium-to-deep skin tone, who wears dresses and skirts and has tried "nude" fleece tights that looked grey or ashy on her. She shops on TikTok/Instagram and buys on impulse at $20–35.

**Consumer Pain Point or Desire:** "I want to wear my dresses in winter without freezing, and I want my legs to look like *my* legs." The secondary pain is cold legs under skirts.

**Emotional Buying Triggers:** Being seen and included ("finally made for my skin tone"), body confidence (smooth legs), "cute but warm", and a small social payoff (compliments, "everyone asked where my tights are from").

**Why People Would Buy It:**
- It solves a real conflict between style and warmth.
- Repeated creator content shows the before/after.
- Impulse-friendly price.
- Caption-level identity signals (VERIFIED from AutoDS `desc`): "#blackgirl" (@mahalynnxo, 23.7M views) and "perfect for us brown girls who wanna be cute and warm" (@pinspo.girl, 9.58M views, 2024-11-18).

**Market Demand Evidence (VERIFIED, AutoDS TikTok Analytics, pulled 2026-12-01):**

| Seller (TT id / internal_id) | Price | 7d units | 30d units | 60d | 90d | All-time | Rating (reviews) | Videos / affiliates | Listing created | Category rank |
|---|---|---|---|---|---|---|---|---|---|---|
| SWEET MAYHEM `05171b7a54112939546a39cf104682ee` / `1729406693411230691` | $29.93 | 27,064 | 88,525 | 130,913 | 145,328 | 786,055 | 4.3 (43,140) | 6,017 / 2,414 | 2023-11-16 | #1 Leggings, #21 overall |
| OEAK-Bras `f9fddd9bde56902206571aab3757319c` / `1731546902730674406` | $19.99 | 23,302 | 75,313 | 115,747 | 123,283 | 218,469 | 4.6 (14,856) | 2,977 / 1,167 | 2025-09-24 | #4 Leggings |
| OUC STUDIO `235d503e3e1daf609790e7059587da42` / `1732003360395072485` | $49.90 (1–5 pack) | 13,852 | 19,154 | 27,383 | 31,755 | 78,626 | 4.4 (8,517) | 222 / 99 | 2025-11-01 | #11 Leggings |
| Tournesol Store `7c73cd7551003e5e11e5c19c11f84f71` / `1729557461873955291` | $29.99 | 11,552 | 35,015 | 41,583 | 45,651 | 245,292 | 4.6 (13,787) | 1,551 / 915 | 2024-09-21 | #19 Leggings |

- SWEET MAYHEM daily units, November 2026 (`get_tiktok_product_overview`): 913–2,315/day in early November, rising to 2,163–7,482/day from 11-11. The peak was 7,482 on 2026-11-27 (Black Friday). The 30-day total is 89,519 units and $2.68M GMV. Zero values on 11-01 and 11-10 are probably refresh gaps (see Phase 1 caveat).
- **Trend: growing seasonally.** Across the four sellers, the 30-day figure is 61–88% of the 90-day figure. The category is in its seasonal ramp and has not peaked.
- Press (secondary, via WebSearch summaries; I could not fetch the articles): Business Insider, 2022-02-08, "I tried the fleece-lined 'sheer' tights that TikTokers love, and while they're practical, there needs to be more inclusive options" (https://www.businessinsider.in/thelife/news/i-tried-the-fleece-lined-sheer-tights-that-tiktokers-love-and-while-theyre-practical-there-needs-to-be-more-inclusive-options/articleshow/89437671.cms). A Prevention/AOL piece (date Not verified) says "the fleece layer inside most skin illusion fleece-lined tights is offered in a single beige shade" (https://www.aol.com/fleece-lined-tights-instantly-upgrade-140000804.html). A Target Q&A on the A New Day sheer-illusion tights says the fleece is light tan and "not suitable" for darker skin (https://target.com/p/women-39-s-flat-knit-sheer-illusion-fleece-lined-tights-a-new-day-8482-black/-/A-91495618; answer date Not verified).

**Competitor Accounts and Links:** See Section 2. In short: SWEET MAYHEM, OEAK-Bras and Tournesol Store (TikTok Shop) are currently performing. OUC STUDIO had a recent promo spike. Melanin Fleece Tights (DTC, shade-focused) has performance that is Not verified.

**Recent Social Media Performance:** See Section 3. The category is currently performing. Recent SWEET MAYHEM videos: 7.17M views (2026-11-13), 4.2M (2026-11-07), 4.0M (2026-11-10). Recent OEAK videos: 10.3M (2026-10-18) and 6.0M (2026-10-12).

**Product Differentiation Opportunities:**
1. **Deeper and more shades, clearly named and shown on real skin tones.** Note that this angle is **already partly taken**. SWEET MAYHEM's title says "4 Shades, Light-Brown Fur Fleece". Tournesol's title says "Available in Every Skin Tone". Melanin Fleece Tights is built entirely around this (5 shades per a WebSearch summary of a third-party listing, Not verified). The gap that remains is execution: a shade-matching tool, honest swatches on deep skin, and a "find your shade" content series. Being the only option is no longer possible.
2. **Fit honesty as a feature.** Creators repeatedly say "size up" (see Section 3). A size chart built for this is a real advantage: a height and weight grid plus "if between sizes, size up".
3. **Bundles:** a 2-shade "day/night" pair, or a "light + heavy weight" pair (the US private supplier lists 80g/220g/300g weights).
4. **Occasion framing:** office, church, date night and Valentine's 2027 in a dress.

**Supplier Links and Product IDs (VERIFIED via AutoDS, 2026-12-01):**
- **Primary, for the shade angle:** AliExpress `1005011855720760`, "Exquisite Underwear Store", AutoDS `_id aa6ed267d5065c55e8e0438d`, https://platform.autods.com/marketplace/all-products/aa6ed267d5065c55e8e0438d
  - Shades: **Light, Tan, Bronze, Deep** (4). Sizes: **S, M, L, 1XL only**. Length ranges: S 66–78 cm, M 68–80, L 70–83, 1XL 72–85.
  - Price $9.09–10.39 per variation. Shipping $1.99, CN, 12 days, tracked ("AliExpress Selection Standard").
  - Composition: 88% polyester / 12% elastane (the description says 76/14/10, which conflicts).
  - **Stock is very thin: 3–17 units per variation, except Bronze-1XL at 99.** Rating, orders and store age: null in AutoDS. AutoDS listing created 2026-11-21.
- **US-warehouse alternative:** private supplier `6793192013896`, "Abderraouf Nouri", AutoDS `_id 6573f7b394dc1008f802f28e`, https://platform.autods.com/marketplace/all-products/6573f7b394dc1008f802f28e
  - $7.19 or $8.99 per variation + $8.99 shipping, 4–6 days. Warehouses listed: US, CN, CA, UK, all with identical $8.99 / 6-day shipping and `tracking_number: 0`.
  - "Sizes" are actually fabric weights (80g / 220g / 300g / "plus size"). Colours are **black-based only** ("Black skin with feet", "Coffee skin…", "Grey skin…"). **It does not support the inclusive-shade angle.**
  - Policy: "Returns are accepted within 7 days of delivery, except for non-returnable items and orders under $25." White-label invoice allowed. AutoDS category is wrongly set to "Men > Jackets & Coats". The same supplier also lists unrelated items (a tactical fleece hat) at the same $8.99 / 4–6-day shipping. **Reliability is unclear: identical shipping from four warehouses and no tracking flag look like placeholder data.**
- **Other AliExpress options from Phase 1 (not re-checked at variation level):** `1005006133152173` (`_id 6608db928b46e70308280930`) and `1005006861167006` (`_id 6887d0266cd5b503678973a2`).
- **Customization:** White-label invoice (private supplier only). Custom packaging and labels are Not verified. Private-label shade development (custom-dyed lining) would need a 1688 or factory MOQ: Not verified, and not attempted because sourcing requests are out of scope.

**Product Cost:** $9.09–10.39 (primary, VERIFIED). $7.19–8.99 (US private supplier, VERIFIED).

**Shipping Cost and Delivery Time:** Primary: $1.99, 12 days from CN, tracked (VERIFIED, listed time; real transit Not verified). US private supplier: $8.99, 4–6 days (VERIFIED as listed; credibility doubtful as noted above). Not included: US import duties. The US de minimis exemption was suspended for all countries from 2025-08-29 (my background knowledge). Whether AliExpress Choice prices include duty is **Not verified**.

**Recommended Selling Price:** **$29.99 for a single pair; $49.99 for a 2-pair bundle.** Justification: SWEET MAYHEM $29.93 and Tournesol $29.99 are the price anchors at volume, and OEAK is $19.99. A shade-focused DTC player is reported at about $34 (Not verified). Above $30, we compete with branded sellers who have 13k–43k reviews and US shipping. Below $25, the margin collapses.

**Estimated Profit Per Order:** About $8.84 contribution (29.5%) at $29.99 with the primary supplier, after fees, refunds, apps and content. About $12.84 (42.8%) before content and apps. See Section 6.

**AI Content Compatibility:** Medium-hard. Score 8/15. See Section 4.

**Potential Marketing Angles:** Shade-match; "dress season never ends"; office or church in winter; "the warmth is the secret"; plus-size honest fit; Valentine's 2027 date-night outfit; a creator-style "test on 4 skin tones" comparison.

**Potential Hooks:** See Section 4 (5 original hooks).

**Creative Scalability:** High. Outfit-of-the-day formats, shade-by-shade series, occasion series and weather-day content repeat daily without exhausting the angle. Score 4/5.

**Market Saturation:** **High.** SWEET MAYHEM alone has 6,017 related videos and 2,414 affiliates. Across the four listings: 10,767 videos and 4,595 affiliates. Seller count beyond these four is Not verified.

**Seasonal or Evergreen Potential:** Recurring seasonal, roughly September to February (videos marked "spooky season" in late August, ramping to a November/December peak). Valentine's 2027 is a natural final wave. Christmas 2026 is effectively **missed** with 12-day CN shipping plus store build. Re-launch window: August–September 2027.

**Risks and Weaknesses:** See Section 8. Top issues: the differentiator is already copied by incumbents; supplier stock is thin and the supplier has no shade depth beyond 4 and no sizes above 1XL; shade-mismatch and size returns; AI realism of skin and sheer fabric; "slimming" or "hides cellulite" claims.

**Unverified Information:** See Section 9.

**Research Confidence:** **Medium.** Demand data is strong and multi-source (AutoDS TT analytics across four sellers, daily series, about 30 videos with metrics). Supplier quality, true shade match on deep skin, real delivery times, duty treatment, review text and paid-ad status are Not verified, and no sample has been seen.

**Product Score: 68 / 100 — Weak candidate (60–69)**

| Criterion | Score | Justification |
|---|---|---|
| Market demand | 14/15 | Four US sellers with 11.5k–27k units per 7 days; seasonal ramp still rising (VERIFIED). |
| Passionate niche compatibility | 7/10 | Real identity-driven demand ("brown girls", "#blackgirl" captions), but the angle is already used by the #1 seller and a dedicated DTC brand. |
| Organic viral potential | 13/15 | Repeated 10M–26M-view videos across 2024–2026 and many creators; strong visual demo (stretch/reveal). |
| AI content compatibility | 8/15 | Sheer-over-skin realism, skin-tone accuracy, stretch demos with hands and legs in motion are all hard for AI. Real-sample footage is needed. |
| Profitability | 10/15 | About $8.8 contribution at $29.99; the price anchor caps upside; duties Not verified. |
| Supplier and fulfillment reliability | 5/10 | The only shade-range supplier has 3–17 units per variant, no ratings data and stops at 1XL. The US supplier looks unreliable and lacks shades. |
| Competitive opportunity | 4/10 | Saturated, with entrenched leaders holding 13k–43k reviews and thousands of affiliates. |
| Creative scalability | 4/5 | Many repeatable formats. |
| Longevity and timing | 3/5 | Recurring seasonal; launching in December leaves about 10–12 selling weeks, and Christmas is missed. |

**Final Recommendation: WATCH.** This becomes a conditional TEST only if (a) a supplier offering at least 5 lining shades up to 2X/3X with stock of 50+ units per variant is verified, and (b) samples confirm the deep shades look natural on deep skin and the lining does not shed. Without both, the inclusive-shade positioning cannot be delivered and the product competes on price against #1 sellers. If the user wants a fast seasonal test anyway, see Section 6 for test economics.

---

## 2. Competitor research (≥3)

| Competitor | Link | Designs / variations | Price and offers | Audience and positioning | Status (evidence) | Strengths | Weaknesses | Opportunity for us |
|---|---|---|---|---|---|---|---|---|
| **SWEET MAYHEM** (TikTok Shop, US) | https://platform.autods.com/marketplace/tiktok-analytics/05171b7a54112939546a39cf104682ee/1729406693411230691 | High-waist, 1-seam option, closed foot, XXS–3XL, **4 shades**, light-brown fleece (from title) | $29.93 on TT Shop, 2026-12-01. Offers on brand site Not verified. 12% affiliate commission. | Broad, with strong pickup among Black creators (@pinspo.girl, @mahalynnxo). Calls itself "Original". New "magic skin" version promoted 2026-10-18 ("look more like you're wearing nothing", @pinspo.girl caption). | **Currently performing.** 27,064 / 7d; Nov daily up to 7,482; videos of 7.17M (2026-11-13) and 4.2M (2026-11-07). | Category leader (#1), largest affiliate army (2,414), XXS–3XL. | Rating 4.3 is lower than peers (43,140 reviews; review text not accessed). Shade range still only 4. | Out-execute on deep-shade swatches and fit guidance. Do not use "Magic Skin" or "Original" wording (likely their marketing terms). |
| **OEAK-Bras** (TikTok Shop, US) | https://platform.autods.com/marketplace/tiktok-analytics/f9fddd9bde56902206571aab3757319c/1731546902730674406 | "Sheer fake translucent", footed, plus size, high waist; shades include brown (caption) | $19.99, 2026-12-01; 10% commission | Price-driven; "body slimming" claim in title | **Currently performing.** 23,302 / 7d; 30d growth +53.8%; videos 10.3M (2026-10-18) and 6.0M (2026-10-12). Stock 1,021 (low, possible stockout). | Lowest price anchor; strong recent videos. | Slimming claims; low stock; creator caption "Please go up a size! If you can go up 2 sizes" (@manayatoolit, 2025-11-15) shows sizing pain. | Undercutting $19.99 is not viable for us. Compete on fit honesty and shade. |
| **Tournesol Store** (TikTok Shop, US) | https://platform.autods.com/marketplace/tiktok-analytics/7c73cd7551003e5e11e5c19c11f84f71/1729557461873955291 | One-seam, butt-lifting waistband, XS–4XL, "Available in Every Skin Tone" (title) | $29.99, 2026-12-01; 9% commission | Inclusive size and shade claim | **Currently performing (mid-tier).** 11,552 / 7d; 35,015 / 30d. Biggest videos mostly 2025, plus 10.96M on 2026-08-29. | Already claims every skin tone and 4XL; 4.6 rating. | Fewer recent mega-videos; @mikaa.lalaaa caption: "It isn't actually a huge difference in real life" (translucency gap). | Direct proof the inclusive-shade angle exists and sells. We would need better content and swatches, not a new claim. |
| **OUC STUDIO** (TikTok Shop, US) | https://platform.autods.com/marketplace/tiktok-analytics/235d503e3e1daf609790e7059587da42/1732003360395072485 | 1–5 packs, 1-seam fake translucent | $49.90 (multi-pack), 2026-12-01; 13% commission | Value multipack | **Recent spike / promo-driven.** 13,852 of its 19,154 30d units fell in the last 7 days (Black Friday week); only 222 videos. | Multipack AOV; high commission. | Low creator base; momentum may fade after BFCM. | Supports offering a 2-pack bundle. |
| **Melanin Fleece Tights** (DTC) | Listing via third-party app: https://joincheckmate.com/products/01j3wemc0nf4k0xfjcn44vy3yr/d1950f3994513c94eb76725e4c8dc718 | "SheerTone" fleece tights, 5 natural skin tones (WebSearch summary) | About $34–35 (third-party coupon page and press; **Not verified**) | Built only for women of colour | **Not verified** (no sales or social data accessed) | Owns the identity positioning and name. | Unknown. | Shows willingness to pay $34+. Do not imitate the name; "Melanin" in a product name would also confuse with their brand. |

Comments and buying intent: comment *text* was not accessible (TikTok blocked). Comment counts only: e.g. @meyatatiana 11,400 comments on 15.1M views. A high comment-to-view ratio suggests questions, but intent is **Not verified**.

Posting frequency and growth: account follower growth is Not verified (no TikTok access). Affiliate activity in November 2026 for SWEET MAYHEM: 1,703 related videos and 640 affiliates in the 30-day window (overview API).

---

## 3. Creative and ad analysis

Source of every metric: AutoDS `get_tiktok_product_videos`, pulled 2026-12-01. **I did not watch any video.** The only text available is the caption (`desc`), duration, handle and date. Anything about visuals is labelled **Inferred**. Cover images exist as URLs but were not viewed. Paid status: the AutoDS video API has no ad flag, and Meta Ad Library was inaccessible. So **all are treated as organic/affiliate unless the caption discloses otherwise.** Only @twinn._1 (P08) used "#ad". No P02 video in this sample has a disclosure tag.

### 3.1 Strongest videos (5)

| # | Video | Product | Views | Likes | Comments | ER | Duration | Published |
|---|---|---|---|---|---|---|---|---|
| S1 | https://www.tiktok.com/@mahalynnxo/video/7546692341193624887 | SWEET MAYHEM | 23.7M | 582.8K | 4,263 | 2.60% | 23s | 2025-09-06 |
| S2 | https://www.tiktok.com/@mykattshop/video/7556992074424372511 | SWEET MAYHEM | 26.4M | 396.7K | 2,859 | 1.57% | 54s | 2025-10-05 |
| S3 | https://www.tiktok.com/@onlykemie/video/7554519514415729934 | OEAK | 26.1M | 436.3K | 2,114 | 1.75% | 29s | 2025-09-28 |
| S4 | https://www.tiktok.com/@mikaa.lalaaa/video/7580982199785180447 | Tournesol | 14.15M | 491.9K | 808 | 3.50% | 10s | 2025-12-07 |
| S5 | https://www.tiktok.com/@mary.thefavored/video/7697823315179605278 | OEAK | 10.33M | 218.1K | 1,182 | 2.20% | 40s | 2026-10-18 |

Also strong and recent (current season): @influenceddailyy 7.17M / 110.8K / 2,151, 11s, 2026-11-13 (SWEET MAYHEM); @influenceddailyy 2.3M with ER 3.36%, 10s, 2026-11-05.

Breakdowns (Observed = caption, duration, date; everything else Inferred):
- **S1 @mahalynnxo.** Observed caption: "idk about yall but I'm already in spooky season 😂 #falloutfits #blackgirl #winterfashion". Hook, Inferred: an early-season outfit reveal with humour about being cold. Bridge, Inferred: outfit transitions. Context: tights worn with a fall outfit. Payoff, Inferred: the full look. Why it may have worked: identity tag plus seasonal timing plus a short 23s runtime. Highest ER of the mega-videos.
- **S2 @mykattshop.** Observed: "Replying to @jac_of_diamonds friend, these leggings hide your cellulite so good!" Format, Observed: reply-to-comment. Hook, Inferred: a body-insecurity answer. Context, Inferred: a stretch or try-on demo over 54s. Worked, Inferred: a comment-reply implies social proof, and the body-confidence promise is strong. **Caution: "hides cellulite" is a body-image claim. Do not copy it** (platform policy and ethics).
- **S3 @onlykemie.** Observed: "a must to have for the Fall/Winter… keep you warm in your skirts/Dresses all Winter long". Hook, Inferred: outfit with skirt. Context: a warmth-plus-style utility promise. Payoff: "wear dresses all winter".
- **S4 @mikaa.lalaaa.** Observed: "It isn't actually a huge difference in real life. They keep me hella warm though😩". 10s, highest ER (3.5%). Inferred: a quick side-by-side or bare-vs-tights reveal with an honest caveat. Worked, Inferred: honesty plus a very short runtime gives high completion. **It is also evidence of an expectation gap: the illusion is less convincing in person.**
- **S5 @mary.thefavored.** Observed: "An absolute must have for the cooler months". The handle self-describes as "TTS Affiliate | UGC". Inferred: a classic affiliate try-on. It shows the format still performs in the current season (2026-10-18).

### 3.2 Weaker videos (3)

| # | Video | Views | Likes | Comments | ER | Duration | Published | Note |
|---|---|---|---|---|---|---|---|---|
| W1 | https://www.tiktok.com/@lizzmi45/video/7584282820504194317 | 15.0M | 80.8K | 471 | 0.58% | 35s | 2025-12-17 | Huge reach but the lowest engagement among the top videos. The caption is generic ("These fleece lined tights have saved me 😩"). Possibly distribution-driven (boosted or Spark Ad?). **Not verified.** |
| W2 | https://www.tiktok.com/@deals.and.daisies/video/7554467073443810573 | 9.8M | 80.1K | 1,486 | 0.85% | 70s | 2025-09-28 | 70s long. Caption is a warning: "DONT BE LIKE ME and think you can get away with ordering a darker color… make sure to look at the color chart… I'm wearing the l/xl… (I'm a 14/16)". **Key return-risk evidence (shade mismatch).** |
| W3 | https://www.tiktok.com/@makeezy93/video/7714071115450174734 | 298 | 6 | 0 | 2.01% | 220s | 2026-12-01 | 3m40s haul-style video with generic tags (#workfromhome #sahm). Caveat: it was hours old when pulled, so recency is a confound. Length and lack of a niche hook are the likely weak points (Inferred). |

Also observed: @the.girly.findss had 4.0M and 2.97M views on 2026-11-10 posts but 27 and 38 views on 2026-12-01 posts (hours old). This shows high per-post variance even for proven creators. Do not plan on one post.

### 3.3 Strong vs weak patterns (Inferred unless noted)
- Strong: short (10–30s) or tightly structured; identity or occasion in the caption (Observed); a clear "can wear dresses in winter" promise (Observed in S3/S5 captions); reply-to-comment format (S2, Observed); honesty (S4, Observed).
- Weak: long (70s+, 220s); generic captions; low-intent tags.
- Recurring creator advice (Observed in captions): **"size up"** (S-meyatatiana "L/XL (Size Up)", @manayatoolit "go up 2 sizes") and **check the colour chart** (W2). This is consistent sizing and shade-mismatch evidence.
- Engagement is not profit. None of these numbers show seller profitability.

---

## 4. AI content compatibility (Higgsfield / Kie.ai)

| Factor | Assessment |
|---|---|
| Consistency across scenes | Hard. A sheer outer layer over skin-tone fleece, the exact shade, and footed seams must stay identical across clips. Models drift on translucency and tone. |
| Human-product interaction | Hard. The signature demo is hands stretching fabric to show the fleece. Fingers on stretchy fabric is a known artifact zone. Walking legs in motion are moderate. |
| Skin-tone realism | **Critical for this angle.** Generating deep skin tones accurately and without "ashy" or "orange" drift is the whole promise. A bad render would undermine trust in the core claim. |
| Likely artifacts | Shimmering sheer texture, wrong toe seams, shade shifts between frames, warped hands during stretch, leg anatomy in walking. |
| UGC potential | High with **real samples**: a person filming the stretch test and outfit try-ons. Pure-AI "UGC" of an inclusive product risks looking inauthentic. |
| Storytelling | Good: cold commute to warm office, "my shade finally" moments, dress season. |
| Recommended approach | **Hybrid.** Film real sample footage for the demo (stretch, shade swatches on the user's or a hired creator's legs). Use AI for B-roll (snowy streets, cosy settings, outfit flat-lays from GPT Image) and hook backgrounds. |

**Cost estimate (Higgsfield estimate tools only, nothing generated, 2026-12-01):**
- `seedance_2_5`, 8s, 9:16 = **56 credits** per generation (VERIFIED quote `quote:jtIxlUqIaujbnjTWT61S9w`).
- `gpt_image_2_6`, 9:16, medium, 1k = **1 credit** per image (VERIFIED quote `quote:d-GSpPeg1AtJ-bwo3g42TQ`).
- Full-AI 20s video = 3 clips × 56 = 168 credits per attempt. ASSUMPTION: a retry factor of 3× for this hard product, plus about 5 images, gives about **510 credits per usable video**. The current balance of 1,010 credits covers about 2 videos.
- Hybrid video (real demo footage + 1 AI clip × 3 tries + 5 images) is about **175 credits per usable video**.
- USD per credit: **Not verified.** I use a placeholder of **$0.06/credit (ASSUMPTION; replace with the actual plan or top-up rate)**. That gives about $30.60 per full-AI video and about $10.50 per hybrid video.

**5 original hooks** (not copied from competitors):
1. "If 'nude' tights have always looked grey on you — watch this." (shade-match)
2. "I tested four skin-tone tights on four different legs. Only one shade disappeared on each of us." (comparison series)
3. "It's 19°F and I'm wearing a mini dress to brunch. Here's the trick." (temperature overlay)
4. "Stop sizing down in tights. Here's why every review says size up." (fit honesty)
5. "Your Valentine's dress doesn't care that it's February." (occasion, for late January/February)

**3 video concepts (Hook → Bridge → Context → Payoff, about 15–25s):**

*Concept A, "Shade Finder" (20s)*
1. 0–2s **Hook:** Close-up of a hand holding four folded tights against a forearm (real footage). Text: "Which one is *your* shade?"
2. 2–5s **Bridge:** Quick cuts of each shade swatched on an inner wrist (real), with a soft click sound.
3. 5–14s **Context:** The legs from the hook in the matched shade: knee bend, a stretch revealing fleece inside (real). Overlay: "fleece inside, skin outside". AI B-roll (1 clip): a frosted street window.
4. 14–20s **Payoff:** Full outfit, skirt and boots, walking out into snow (AI background composited, or real). Text: "Light · Tan · Bronze · Deep — chart in bio."

*Concept B, "Thermometer Test" (18s)*
1. 0–2s **Hook:** Phone weather app reading 19°F (screen recording, real). Text: "mini skirt today?"
2. 2–6s **Bridge:** Pulling the tights on, with a visible fleece interior (real).
3. 6–13s **Context:** Side-by-side: one leg bare, one in tights. Caption: "can you tell which is which?"
4. 13–18s **Payoff:** Outdoor walk; AI snowfall overlay. Text: "warm all day. size up 1."

*Concept C, "Office to Date Night" (22s)*
1. 0–2s **Hook:** "One pair of tights, two outfits, one 12-hour winter day."
2. 2–7s **Bridge:** Morning commute shot (AI-generated cold city B-roll).
3. 7–15s **Context:** Office look (real) → evening dress swap (real). The tights stay; a fleece close-up.
4. 15–22s **Payoff:** Restaurant arrival (AI interior B-roll) and a confident walk. Text: "Valentine's 2027 sorted."

---

## 5. Supplier research summary (AutoDS)

| Supplier | AutoDS `_id` / supplier id | Cost | Shipping / ETA | Warehouse | Shades | Sizes | Stock | Reliability signals | Verified? |
|---|---|---|---|---|---|---|---|---|---|
| AliExpress "Exquisite Underwear Store" (**primary**) | `aa6ed267d5065c55e8e0438d` / `1005011855720760` | $9.09–10.39 | $1.99, 12 days, tracked | CN | Light, Tan, Bronze, Deep | S, M, L, 1XL | 3–17 per variant (Bronze-1XL 99) | Rating, orders and store age null; AutoDS listing 2026-11-21; "Choice" item | Price, ship and variants VERIFIED; quality Not verified |
| Private supplier "Abderraouf Nouri" (US alt) | `6573f7b394dc1008f802f28e` / `6793192013896` | $7.19 / $8.99 | $8.99, 4–6 days, `tracking_number 0` | US (also lists CN/CA/UK with identical terms) | Black-based only (black/coffee/grey "skin") | By fabric weight 80g/220g/300g + "plus size" | Not read | 7-day returns, none under $25; white-label invoice; record created 2026-10-19; miscategorised | Data VERIFIED as listed; credibility doubtful |
| AliExpress (Phase 1) | `6608db928b46e70308280930` / `1005006133152173` | $4.39–9.89 (Phase 1) | $1.99, 13 days | CN | Not verified | Not verified | Not verified | Not verified | Phase 1 listing level only |
| AliExpress (Phase 1) | `6887d0266cd5b503678973a2` / `1005006861167006` | $3.55–7.25 (Phase 1) | $1.99, 12 days | CN | Not verified | Not verified | Not verified | Not verified | Phase 1 listing level only |

- MOQ: 1 unit (dropship) for all. Bulk or private-label MOQ: Not verified.
- Customization: custom packaging or inserts Not verified. A private-label shade range would need a factory (1688 sourcing is out of scope without user authorization).
- **Gap:** no verified supplier offers more than 4 shades *and* sizes above 1XL. This directly limits the "inclusive" claim (shade *and* size).
- `get_similar_products` was not useful for this category (AutoDS returns "Other Category" noise for AliExpress items; seen on the P08 call).

---

## 6. Financials (USD)

**Currency flag:** the Shopify store's default currency is **SAR** (Phase 1, `list_stores_api`). All figures here are USD. Pricing, payouts and the checkout currency must be reconciled before any US launch.

Inputs: price VERIFIED-competitor-based; cost and shipping VERIFIED (worst-case variant); everything else ASSUMPTION.

| Line | Single $29.99 (primary supplier) | 2-pack $49.99 (primary) | Single $29.99 (US private supplier) |
|---|---|---|---|
| Revenue | 29.99 | 49.99 | 29.99 |
| Product + shipping (VERIFIED, worst case) | 12.38 (10.39 + 1.99) | 24.76 | 17.98 (8.99 + 8.99) |
| Shopify Payments 2.9% + $0.30 (ASSUMPTION: standard US rate) | 1.17 | 1.75 | 1.17 |
| Refund/return allowance 12% of revenue (ASSUMPTION: apparel sizing + shade mismatch) | 3.60 | 6.00 | 3.60 |
| Apps/platform amortized (ASSUMPTION: about $69/mo over about 70–100 orders) | 1.00 | 1.00 | 1.00 |
| AI content amortized (ASSUMPTION: hybrid, 30 videos × 175 cr × $0.06 = $315/mo over about 100 orders) | 3.00 | 3.00 | 3.00 |
| **Contribution profit** | **8.84** | **13.48** | **3.24** |
| **Contribution margin** | **29.5%** | **27.0%** | **10.8%** |
| Contribution before content & apps | 12.84 (42.8%) | 17.48 (35.0%) | 7.24 (24.1%) |

- **MyFatoorah alternative (ASSUMPTION 2.5–3%, fixed fee Not verified):** $0.75–0.90 instead of $1.17, so contribution is about $9.11–9.26 on the single pair. Whether MyFatoorah settles US-card payments for a US-targeted store is **Not verified**.
- Not included: US import duty and tariffs on CN-origin apparel (**Not verified**; could materially reduce margin), and chargebacks beyond the refund allowance. US sales tax is pass-through and not a margin cost.
- **Fixed test cost (ASSUMPTIONS itemized):**
  - Samples: 4 shades × 1 pair + 2 extra sizes ($12.38 each) = $74.28; 1 US-supplier sample $17.98. Total **$92.26**.
  - One month of content: 5,250 credits × $0.06 = **$315** (1,010 already held, so about 4,240 more to buy).
  - Apps: Shopify plan + AutoDS plan, about **$69/mo** (both prices Not verified).
  - **Total ≈ $476.**
- **Break-even ≈ 476 / 12.84 = 37 single-pair orders** (on contribution before amortized content and apps, since those are in the fixed cost).
- **Return risk:** **high.** Evidence: creator captions repeatedly advise sizing up 1–2 sizes, and one creator regretted a darker shade (VERIFIED captions). The supplier tops out at 1XL. The private supplier refuses returns under $25, so we would absorb most refunds. Plan a lenient "shade swap" policy and budget the 12% allowance.

---

## 7. Competitive opportunity

- **Why potential:** One of the largest apparel demand pools on US TikTok Shop right now (about 220k units in 30 days across four sellers, VERIFIED), still ramping, with documented shade-inclusion complaints (BI 2022, Prevention/AOL, Target Q&A).
- **Why people buy:** Style without cold legs, identity match, impulse price.
- **What competitors do well:** Huge affiliate networks; aggressive pricing ($19.99–29.99); fast US shipping (TikTok Shop); size ranges to 3XL/4XL; some already offer 4+ shades.
- **What competitors do poorly:** Body-image claims ("slimming", "hide cellulite"); sizing confusion ("size up 2"); shade charts that buyers misread; translucency expectation gaps ("not a huge difference in real life").
- **Differentiation that is still open:** Shade guidance and education (a "find your shade" series), honest fit charts, a deeper-shade lead in creative, Valentine's/occasion framing, 2-packs. **A truly differentiated product (5–6 shades, to 3X) is not available from any verified dropship supplier.**
- **Saturation:** High (10.8k+ videos, 4.6k+ affiliates on four listings).
- **Demand trend:** **Growing** seasonally (30-day share of 90-day volume is 61–88%; SWEET MAYHEM daily units rose from about 1–2k/day in early November to 2.5–7.5k/day in late November).
- **Seasonal vs evergreen:** Recurring seasonal (September–February).
- **Brand path:** A shade-inclusive hosiery line (tights → socks → seasonal sheer). It is credible only with a custom-dyed private-label run later. Factory MOQ Not verified.

---

## 8. Risks

| Risk | Severity | Note |
|---|---|---|
| Differentiation already taken | High | SWEET MAYHEM (4 shades), Tournesol ("Every Skin Tone"), Melanin Fleece Tights (5 shades, Not verified). |
| Supplier depth and stock | High | The only 4-shade supplier holds 3–17 units per variant and stops at 1XL. Stockouts mid-campaign are likely. The US private supplier's data looks templated (identical 4-warehouse shipping, no tracking flag). |
| Sizing and shade returns | High | Creator captions say size up 1–2; shade-mismatch regret (VERIFIED captions). The US supplier refuses returns under $25. |
| Quality (pilling, shedding, translucency) | Medium | Category reviews mention pilling at inner thighs, fleece coming off, and sheerness at stretch points (Zappos L.L.Bean/Brooks reviews, Simons note via WebSearch). "Not a huge difference in real life" (Tournesol creator). Our supplier's quality is **Not verified**, so samples are mandatory. |
| Claims and policy | Medium | Avoid "slimming", "hides cellulite", "compression shapes" (body-image and ad policy). Avoid "Original", "Magic Skin" and "Melanin…" naming (competitor marketing terms and brand). |
| Flammability and labelling | Medium | Brushed polyester fleece is a raised-fibre textile under **16 CFR 1610** (CPSC). Fibre content, country-of-origin and care labels are also required (Textile Act / Care Labeling Rule). Supplier test reports are **Not verified**. The supplier's fibre-content data is inconsistent (88/12 vs 76/14/10). |
| Duties and tariffs | Medium–High | De minimis suspended (2025-08-29). Duty on CN parcels is **Not verified**. |
| Timing | Medium | Christmas 2026 missed for CN shipping. Valentine's 2027 is viable: store and content live by about 2027-01-05, last CN order by about 2027-01-28. |
| Platform | Low–Medium | Leg-focused content can trigger "suggestive" moderation on some platforms. Keep framing outfit- and warmth-led. |
| IP / design | Low | Generic product. No design rights observed. Do not reuse competitor images or videos. |

---

## 9. Research confidence and unverified items

**Research Confidence: Medium.** Strong, multi-seller demand data; captions and metrics for about 25 videos; variation-level supplier data. Weak on quality, real delivery, review text and ads.

Unverified or inaccessible:
- Video content (no frames watched; TikTok blocked); all visual breakdowns are Inferred.
- Comment text and purchase-intent comments.
- Paid-ad status (Meta Ad Library blocked; TikTok ad flags unavailable).
- Brand-site prices and offers for SWEET MAYHEM, Tournesol and Melanin Fleece Tights.
- Supplier quality, real transit time, tracking, rating and orders for AliExpress `1005011855720760`.
- Whether the "Deep" shade actually matches deep skin tones.
- Duty and tariff treatment; MyFatoorah fees and US-card support; Shopify and AutoDS plan prices; Higgsfield USD per credit.
- Flammability test reports.
- Full articles (whowhatwear, AOL, BI): only WebSearch summaries were read.
- Follower growth of competitor accounts.

## Sources
- AutoDS TikTok Analytics (pulled 2026-12-01): links in Section 2.
- AutoDS catalog: https://platform.autods.com/marketplace/all-products/aa6ed267d5065c55e8e0438d ; https://platform.autods.com/marketplace/all-products/6573f7b394dc1008f802f28e
- Business Insider (2022-02-08): https://www.businessinsider.in/thelife/news/i-tried-the-fleece-lined-sheer-tights-that-tiktokers-love-and-while-theyre-practical-there-needs-to-be-more-inclusive-options/articleshow/89437671.cms ; https://businessinsider.nl/i-tried-the-fleece-lined-sheer-tights-that-tiktokers-love-and-while-theyre-practical-there-needs-to-be-more-inclusive-options/
- AOL/Prevention (single beige shade; date Not verified): https://www.aol.com/fleece-lined-tights-instantly-upgrade-140000804.html
- Target A New Day sheer illusion Q&A: https://target.com/p/women-39-s-flat-knit-sheer-illusion-fleece-lined-tights-a-new-day-8482-black/-/A-91495618
- Melanin Fleece Tights listing (third party): https://joincheckmate.com/products/01j3wemc0nf4k0xfjcn44vy3yr/d1950f3994513c94eb76725e4c8dc718
- Category quality reviews (pilling and shedding, other brands): https://www.zappos.com/product/review/9904043/page/7 ; https://zappos.com/product/review/9388752 ; https://ai.simons.ca/en/women-accessories/nylons-tights/opaque/monochrome-fleece-lining-tights--7131-1605942
- Sizing (other brands): https://www.dsw.com/product/lemon-opaque-fleece-lined-tights/558085
- CPSC 16 CFR 1610: https://www.cpsc.gov/FAQ/Clothing ; https://www.law.cornell.edu/cfr/text/16/1610.1
