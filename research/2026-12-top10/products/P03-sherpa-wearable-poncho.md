# P03 — sherpa-wearable-poncho (Phase 2 deep dive)

- Research date: 2026-12-01 (all AutoDS/TikTok figures pulled 2026-12-01, before the 2026-12-02 12:04 UTC trial expiry)
- Author: Product Research agent (Phase 2). Status: research recommendation for independent QC review. Not a final selection.
- Nothing was imported, published, purchased, sourced or generated. No credits were spent. The Higgsfield calls were cost estimates only. The 1688 image search is a read-only AutoDS lookup, and no sourcing request was made.

## 0. Access limits (read first)
| Source | Result |
|---|---|
| AutoDS TikTok Analytics (details, overview, videos, products) | Worked. All TikTok metrics below come from this API. |
| www.tiktok.com (pages and oEmbed `https://www.tiktok.com/oembed?url=...`) | **Blocked** (`getaddrinfo ENOTFOUND`). I did not open or watch any video. Every creative breakdown is built from the API metadata only: caption, duration, date, views, likes and comments. |
| Third-party store pages (e.g., catcurio.com) | **Blocked** (ENOTFOUND). I stopped fetching further sites, following the session network rule. |
| Meta Ad Library | **Not accessed.** I did not attempt it after two hosts failed, per the session network rule. Paid status of any creative: **Not verified.** |
| Google Trends | Not accessed (blocked in Phase 1). |
| WebSearch | Worked. It returns snippets only. |

---

## 1. Product research report (Section 12 template)

**Product Name:** Sherpa Wearable Blanket Poncho ("the blanket you can wear outside"). Working brand angle: an outdoor-event cozy layer.

**Product Description:** A one-size, double-layer sherpa/plush wrap poncho with front pockets and thumb holes. It is worn open over leggings or jeans. The baseline listing is the Hixiaohe TikTok Shop item: "Women's Sherpa Wearable Blanket Poncho - One Size, Solid Double Layer, Cozy Plush Shawl with Pockets & Thumb Holes" (TT id `a9f21c68a745ad4ade911c64d55822df` / internal `1731722632816333732`).

**Baseline Product:** Wearable blanket / blanket shawl / "blanket cardigan". The category is proven: Hixiaohe has sold 28,472 units all-time on TikTok Shop, the Comfy/Oodie category exists, PAVILIA has 5,372 Amazon ratings, and L.L.Bean sells a sherpa wearable throw.

**Target Market:** United States. All demand evidence is US TikTok Shop, the seller location is US, and the AutoDS Ships To region is US. Other markets: Not verified.

**Target Niche:** "Cold girls" / cozy-season fashion (women 20–45), plus outdoor-event people: football and soccer parents, Christmas-market and bonfire dates, and remote workers in cold homes. Couples variant (his/hers matching) is a **hypothesis**. The baseline is sold and marketed as women's, and no men's version has been verified.

**Ideal Customer:** A US woman aged 22–45 who is always cold and wants to look put-together rather than "in a blanket". She buys on TikTok and Instagram on impulse in the $30–55 range. Secondary buyer: a partner or family member buying a "cozy gift for her".

**Consumer Pain Point or Desire:** Wanting blanket-level warmth while staying hands-free and presentable outside the house. Captions observed in the AutoDS video metadata express this directly: "wearing a blanket out of the house just got a whole lot easier" (@tiiffancy, 2026-01-19) and "It's like wearing your favorite blanket while still having your hands free!" (@nessa19930, 2026-10-19).

**Emotional Buying Triggers:** Comfort and softness ("softest thing you will ever put on your body", @alaina__dawn caption). Looking expensive for less ("boujee on a budget", "look for less", @torijflow and @emgraceyoung). Scarcity ("FINALLY RESTOCKED… these will go fast", @torijflow). Fit reassurance ("One size fits all!", repeated by 3 creators). Gifting ("Christmas gift idea", "#christmasgiftideasforher").

**Why People Would Buy It:** It solves a felt problem (cold), gives an immediate visible and tactile payoff, comes in one size (less fit anxiety than sized apparel), sits at a gift-friendly price, and reads as "fashion" rather than "loungewear".

**Market Demand Evidence (VERIFIED via AutoDS TikTok Analytics, pulled 2026-12-01; figures are TikTok Shop analytics estimates, not audited sales):**
- Hixiaohe listing: 7d **4,165 units**; 30d **15,697**; 60d 22,313; 90d 26,450; all-time 28,472. GMV 30d $774,655; all-time $1,362,434. Price $50.69. Rating 4.6 (1,439 reviews). **2,070 related videos, 791 affiliates.** In stock 1,502. Listing created 2026-01-19. Growth: 7d +17.6%, 30d +129.8%, 60d +407%, 90d +1,971%. Rank: top_sales 747 overall, 59 in category. Commission 8%.
- Daily series for 2026-11-01 to 11-30 (`get_tiktok_product_overview`): **15,386 units, $759,447 GMV** (implied average selling price about $49.36). Daily average 513 units. The range had 984 new videos and 459 affiliates. The run-rate rose from about 300–570/day in early November to 820–925/day on 11-26, 11-27 and 11-29 (Black Friday). There was a peak of 1,158 on 11-12. Zero days on 11-01 and 11-11 are most likely refresh gaps (the Phase 1 caveat).
- Demand comes from many creators and months, not one hit (see Section 3): 1M+ view videos from at least 6 different accounts between 2026-01-19 and 2026-11-16.
- Adjacent category data from the same pull: Siyue double-sided fleece robe 50,793 units/30d (P01). Inland Birch "Cozy Wearable Blanket Wrap… Adjustable Heating" 13,795 units/30d but **0 units in the last 7 days**, an anomaly. It is battery-heated, so out of scope.

**Competitor Accounts and Links:** See Section 2 (4 competitors).

**Recent Social Media Performance:** See Section 3. Summary: the top video has 8.8M views (2026-09-18). Five more videos posted 2026-10-04 to 11-16 have 0.94M–2.4M views each. The mid-tail (offset 300 by views) sits around 3.9K–4.0K views each, so there is a long tail of small affiliates.

**Product Differentiation Opportunities:**
1. **Outdoor-event positioning** ("stadium / sideline / Christmas market / bonfire poncho") instead of couch use. The top competitor captions focus on fall outfits and couch comfort. Outdoor-use angles appear only in the Hixiaohe title ("Backyard Use").
2. **Couples / "matching cozy" pair** (a neutral oatmeal and a charcoal). Needs a supplier with a larger cut. Not verified.
3. **Gift-ready packaging** (ribbon box + "for the one who's always cold" card). Cost Not verified.
4. **Colorways the leader lacks.** Hixiaohe's palette was not read (images only), so this is Not verified.
5. **Custom embroidered initials** via a POD/embroidery partner. Supplier and cost: Not verified.

**Supplier Links and Product IDs:** See Section 5. **The priority gap (a non-Amazon single-unit supplier for a sherpa poncho with pockets and thumb holes) is still NOT closed.** The best verified single-unit option is still PAVILIA on Amazon (retail arbitrage).

**Product Cost:** VERIFIED (AutoDS, 2026-12-01): PAVILIA Amazon `B07VRF8PT4` family costs $19.99 or $24.99 depending on color. No verified non-Amazon equivalent exists.

**Shipping Cost and Delivery Time:** VERIFIED (AutoDS): PAVILIA $0 shipping, US, 2–9 days depending on variant. CN alternatives are 11–17 days and do not match the product (Section 5).

**Recommended Selling Price:** **$44.99** (ESTIMATE). Justification: it sits under the Hixiaohe TikTok Shop anchor of $50.69 (about $49.36 realized average in November) and well under L.L.Bean's sherpa wearable throw at $74.95 (WebSearch snippet, date not stated). It is high enough to carry the cost of an Amazon-sourced unit. Note: the Shopify store currency is **SAR**. Pricing needs USD presentment or a currency change before a US launch.

**Estimated Profit Per Order:** ESTIMATE about $15.70 contribution before content cost ($12.34 after amortized content) on the $24.99 variant. See Section 6.

**AI Content Compatibility:** Medium-good. See Section 4.

**Potential Marketing Angles:** "The blanket you can wear outside". Sideline/stadium mom. Christmas-market date. WFH cold-house. "Look expensive for less" (without naming any brand). "For the girlfriend who steals your hoodie". Gift for "the one who's always cold".

**Potential Hooks:** 5 original hooks are in Section 4.

**Creative Scalability:** High. Settings (stadium, car, market, porch, office, airport), colors, outfit pairings, POV humor and gifting skits all rotate, so daily content without repetition is plausible.

**Market Saturation:** Medium. One dominant TikTok Shop seller (Hixiaohe) has 791 affiliates. PAVILIA dominates Amazon/Walmart. The DTC "outdoor poncho" angle looks open, but that is not verified with search-share data.

**Seasonal or Evergreen Potential:** Recurring seasonal (Oct–Feb peak). The 90d growth of +1,971% shows a fall ramp. Expect a decline after February. Not an evergreen product.

**Risks and Weaknesses:** See Section 8. The critical ones are the missing verified non-Amazon supplier, the Christmas window, and flammability compliance for raised-pile fabric.

**Unverified Information:** See Section 9.

**Research Confidence:** **Medium.** Demand and creative evidence are strong and tool-verified. Supplier fit is weak, no sample has been seen, and paid/organic status and Google Trends are unavailable.

**Product Score: 65 / 100 (Weak candidate, 60–69)**
| Criterion | Score | Justification |
|---|---|---|
| Market demand | 13/15 | 15,697 units/30d, 2,070 videos, 791 affiliates, growth across 30/60/90d. Docked because one seller carries most of the evidence. |
| Passionate niche compatibility | 5/10 | "Cold girl"/cozy is a mood, not a strong identity community. The couples angle is unproven for a women's-cut item. |
| Organic viral potential | 13/15 | 8.8M top video, 6+ creators over 1M views, Jan–Nov spread. |
| AI content compatibility | 11/15 | Fabric drape and sherpa texture generate well. Thumb holes, pockets and hand interactions add artifact risk. |
| Profitability | 8/15 | About $15.70 contribution at $44.99 using an Amazon-priced unit. A cheaper CN equivalent is unverified. |
| Supplier and fulfillment reliability | 3/10 | No verified non-Amazon single-unit supplier. Amazon retail arbitrage carries account and packaging risk. |
| Competitive opportunity | 6/10 | Dominant TikTok Shop seller at $50.69. The outdoor/couples DTC angle looks open but is unproven. |
| Creative scalability | 4/5 | Many settings and use cases. |
| Longevity and timing | 2/5 | Peak is now. Christmas is likely missed via CN. Demand fades after February. |

**Final Recommendation: WATCH.** The fulfillment gap overrides the score. Move to TEST only if (a) a non-Amazon supplier with a matching double-layer sherpa, pockets and thumb holes is verified through a sample, or (b) the user accepts Amazon retail arbitrage for a short Q1 test. Not recommended, see risks.

---

## 2. Competitor research

| # | Competitor | Link | Designs / variations | Price & offers (date) | Audience / positioning | Status |
|---|---|---|---|---|---|---|
| C1 | **Hixiaohe** (TikTok Shop seller, US; 188,883 seller units all-time) | AutoDS TT page: https://platform.autods.com/marketplace/tiktok-analytics/a9f21c68a745ad4ade911c64d55822df/1731722632816333732 (the TikTok Shop page itself could not be opened) | One-size, solid double-layer sherpa, pockets, thumb holes. 9 gallery images; color count Not verified. | $50.69 list (AutoDS, 2026-12-01). The title carries a "Black Friday" tag. Realized November average about $49.36 (GMV/units). 8% affiliate commission. | Women, "gifts for women", backyard/TV use. Affiliate-driven (791 affiliates). | **Currently performing.** 7d 4,165 vs prior-23-day run-rate of about 502/day. The last 7 days average about 595/day, and Black Friday days reached 820–925. |
| C2 | **PAVILIA** (Caravan Group; Amazon / Walmart) | Amazon B07VRF8PT4 via AutoDS `_id e37622d7319265ffdf00d0f1`. Walmart example: https://www.walmart.com/ip/PAVILIA-Angel-Wrap-Hooded-Blanket-Sherpa-Lined-Wearable-Blanket-Women-Cozy-Poncho-Throw-Adult-Plush-Warm-Cape-Shawl-Pockets-Hood-Gift-Wife-Mother-Win/981605121 | Hooded flannel-fleece (240 GSM) poncho with sherpa trim, 2 pockets, front buttons, 58x72 in. **16 colors/prints** (Wine, Navy, Black, Cheetah, Tartan Plaid, Snowflake Red, Checker Red, etc.). Item specifics say "Runs Large". | $19.99 / $24.99 by color, free shipping, 2–9 days (AutoDS, 2026-12-01). | Gift for mom, grandma, elderly women; home and office. Older and practical positioning. | **Steady, mature.** 4.6 stars from 5,372 ratings (AutoDS). Sales velocity Not verified (no Amazon BSR access). |
| C3 | **L.L.Bean**, Cozy Sherpa Wearable Throw | https://www.llbean.com/llb/shop/126040?qs=+3162403 | Sherpa wearable throw, two pockets, machine washable (WebSearch snippet) | $74.95 (WebSearch snippet, observed 2026-12-01; page not opened) | Premium heritage outdoor brand, older affluent buyers | Status Not verified (no sales data). It is a premium price anchor. |
| C4 | **Inland Birch**, heated wearable blanket wrap (TikTok Shop) | AutoDS TT `bdc0b34c4e9ffc6654fcdbfc87c73f27` | Knit cape-style wrap with **battery heating** | $33.99 | Home/office/travel | **Past spike / fading or data anomaly.** 13,795 units/30d but 0 units in 7d and every day from 11-24 to 11-30. Battery-heated, so a different safety class (out of scope). |
| C5 | The Oodie (category leader, wearable blankets) | https://us.theoodie.com | Hoodie-style, not poncho | Not verified this phase | Mass cozy | Not verified |

**Creators promoting C1** (affiliate creators, not stores; from the AutoDS video API): @torijflow, @tiiffancy, @nessa19930, @alaina__dawn, @juliasuselesshauls, @jujubeingdelulu, @lymonline (nickname "shopwithsteph"), @emgraceyoung. Posting frequency: torijflow posted 2 videos (Sep 18, Oct 7), tiiffancy 2 (Jan 19, Oct 16), nessa19930 2 (Oct 16, Oct 19), alaina__dawn 2 (Oct 4, Oct 31). Account growth: Not verified.

**Strengths / weaknesses / opportunities**
- C1 strengths: a deep affiliate army, a "one size fits all" promise, a strong look-for-less framing, and the TikTok Shop checkout. Weaknesses: generic listing title stuffed with keywords; no brand or story; positioned at home and backyard use. Opportunity: own the outdoor-event and gift-story angle with original content and better packaging.
- C2 strengths: price ($19.99–24.99), Prime-speed delivery, 16 prints, a huge review base. Weaknesses: older-skewing creative, a flannel body with only sherpa trim (not full sherpa), a hood plus buttons look. Opportunity: a younger fashion-forward positioning. **Do not use the PAVILIA name or images.**
- C3 strengths: brand trust and a premium price. Weakness: no social virality evidence found. Opportunity: price positioning between $45 and $75.
- Comments and buying intent: comment text is **not accessible** (TikTok blocked). Comment counts only: 309 on the 8.8M video (0.0035% of views), which is low relative to views. Purchase-intent comment share: Not verified.

---

## 3. Creative & ad analysis (AutoDS `get_tiktok_product_videos`, sorted by `stats.play_count`, pulled 2026-12-01)

Source rule: I did NOT watch any video. Observed fields are views, likes, comments, engagement rate, duration, date, caption text, handle and the `is_ai_generated` flag (false for all). Everything visual is labelled **Inferred** (from the caption only). Paid vs organic: **Not verified.** Meta Ad Library was not accessed, and the AutoDS video API carries no ad flag. These are linked to the TikTok Shop product, so they are most likely affiliate posts. Engagement does not imply profitability.

### Strong (top 5 by views)
| # | Video | Views | Likes | Comments | ER % | Dur. | Published | Caption (Observed) |
|---|---|---|---|---|---|---|---|---|
| S1 | https://www.tiktok.com/@torijflow/video/7686578475116875039 | 8,800,000 | 41,500 | 309 | 0.59 | 70 s | 2026-09-18 | "FINALLY RESTOCKED!😍 seriously so boujee on a budget! And it's one size fits all!! PERFECT for fall to throw on with leggings! 🍂 these will go fast!!" #fallfashion #boujeeonabudget #shawl |
| S2 | https://www.tiktok.com/@tiiffancy/video/7697298204039056653 | 2,400,000 | 8,962 | 76 | 0.48 | 23 s | 2026-10-16 | "for the cold girlies ❄️" #blanket #cardigan #fitcheck |
| S3 | https://www.tiktok.com/@tiiffancy/video/7595732960557403405 | 1,900,000 | 17,200 | 102 | 1.00 | 38 s | 2026-01-19 | "wearing a blanket out of the house just got a whole lot easier" #ootd #fitcheck #blanket |
| S4 | https://www.tiktok.com/@nessa19930/video/7697105800015170847 | 1,300,000 | 12,300 | 47 | 1.14 | 41 s | 2026-10-16 | "The perfect cozy layer for chilly days… effortless elegance… Perfect for fall outfits, office days, or cozy evenings." |
| S5 | https://www.tiktok.com/@alaina__dawn/video/7702690682145623309 | 1,184,157 | 5,468 | 41 | 0.55 | 31 s | 2026-10-31 | "One size fits all! 🫶🏻" #cozy #christmasgift #blackfriday |

Also strong: @juliasuselesshauls 1.1M (2026-11-13, 19 s, **empty caption**); @alaina__dawn 1.0M (2026-10-04, 32 s); @jujubeingdelulu 936,433 (2026-11-16, **7 s**, "softest thing everr"); @lymonline 851,100 (2026-10-12, 39 s, a reply-to-comment video); @emgraceyoung 634,900 (2026-10-17, 29 s, "look for less").

### Weak (offset 300 by views, a representative tail)
| # | Video | Views | Likes | Comments | ER % | Dur. | Published | Caption (Observed) |
|---|---|---|---|---|---|---|---|---|
| W1 | https://www.tiktok.com/@divinetruth111/video/7704700410119916831 | 3,987 | 21 | 0 | 0.63 | 36 s | 2026-11-06 | "This is the best thing I've bought in a long time" #blanketlife #TikTokShopBlackFriday |
| W2 | https://www.tiktok.com/@theashleywill/video/7695132070695292191 | 3,966 | 7 | 1 | 0.33 | 41 s | 2026-10-12 | "The softest Sherpa 🤩 I'm gonna be living in this!" |
| W3 | https://www.tiktok.com/@shaycroft/video/7700751679444077855 | 3,955 | 20 | 0 | 0.63 | 45 s | 2026-10-26 | "INSANELY soft and cozy… perfect Christmas gift…" #wearableblanket #christmasgiftidea |

### Per-creative breakdown (from metadata; visuals Inferred)
- **S1 (torijflow, 70 s).** Opening visual and first 3 s: Inferred, a try-on in a home setting. Hook text: Inferred, it opens on a "restocked / boujee on a budget" claim (from caption). Bridge: Inferred, a color or outfit walkthrough (the 7 Oct follow-up caption says "every single color is sooo good"). Context: leggings styling, one-size reassurance (Observed in caption). Payoff: a price/value reveal plus urgency (Observed: "these will go fast"). Camera, editing, music, on-screen text: Not verified. Why it may have worked: scarcity, value framing and a fit-anxiety remover hit three objections at once. The long duration suggests a talking haul format. Note that her 7 Oct follow-up with the same caption reached only 749,900 views (89 s). The same script did not repeat the result.
- **S2 (tiiffancy, 23 s).** Identity hook "for the cold girlies" (Observed). #fitcheck suggests an outfit-reveal format (Inferred). The short, identity-led caption was enough for 2.4M views.
- **S3 (tiiffancy, 38 s).** Problem/solution hook: "wearing a blanket out of the house" (Observed). Highest likes-per-view among the top 3 (ER 1.00). Published the same day the listing was created (2026-01-19), so it is likely a seller-seeded launch video (Inferred).
- **S4 (nessa19930, 41 s).** "Elegance" positioning, with office and evening use cases (Observed). ER 1.14, the highest of the top 5.
- **S5 (alaina__dawn, 31 s).** Ultra-short claim, "One size fits all!", with gift and Black Friday tags (Observed).
- **W1–W3.** Generic superlatives ("best thing I've bought", "softest sherpa", "perfect Christmas gift"). There is no identity, no problem and no specific scenario. They are 36–45 s long. Their ER (0.33–0.63) is similar to the strong videos, so the gap is distribution and hook, not audience reaction once seen (Inferred).

### Strong vs weak: recurring patterns
1. Strong captions name **who** ("cold girlies"), **where** ("out of the house", "office") or **why now** ("restocked", "fall"). Weak captions name only a feeling ("so soft").
2. "One size fits all" appears in 3 of the top 10. Fit reassurance is a key objection-killer.
3. Value framing ("boujee on a budget", "look for less") appears in 3 of the top 10. Do NOT imply brand equivalence (dupe/IP risk).
4. Duration does not predict views: there are hits at 7 s (936K) and 70 s (8.8M).
5. The same creator and script repeated weeks later underperformed (torijflow 8.8M, then 749.9K), so novelty matters.
- Organic vs paid: **Not verified.** No paid flags are available.

---

## 4. AI content compatibility (Higgsfield / Kie.ai)

- **Consistency across scenes:** Good. A solid-color, large, soft garment is easy to keep consistent with a product reference image. Risk: the AI may change the pocket placement or add a hood. Mitigate with locked reference images and a short prompt list.
- **Human-product interaction:** Medium. Draping over the shoulders and walking are easy. Thumb holes, hands in pockets and pulling the poncho closed are harder: finger artifacts and fabric clipping through arms are likely.
- **Complexity / likely artifacts:** Sherpa pile can read as noise or shimmer in motion. Hands and thumb holes. Text on any packaging. Crowd scenes (stadiums) bring background artifacts.
- **Cost per usable video (ESTIMATE):** Higgsfield `estimate_video_cost` for `seedance_2_5`, 8 s, 9:16 = **56 credits per generation** (quote only, 2026-12-01). A usable 16–24 s video needs 2–3 clips at about 2 generations each, so **224–336 credits per usable video**. Balance is 1,010 credits, which is about 3–4 usable videos. At 1 video/day for this product that is about 6,720–10,080 credits/month. USD per credit: **Not verified.** Section 6 uses an assumption of $0.05/credit, which gives about $336/month at 1 video/day (6,720 credits).
- **UGC potential:** High. Try-on, haul and "POV you're always cold" formats are native here. A real sample worn by a real person would outperform full-AI for close-up texture shots. Hybrid recommended: real sample B-roll plus AI-generated settings.
- **Storytelling / scalability / originality:** Strong. Outdoor-event scenarios give many original scenes the competitor creatives (home try-ons, per their captions) do not use.

### 5 original hooks
1. "Things you can do in a blanket now: tailgate, Christmas markets, and your kid's 7 a.m. soccer game."
2. "My husband said I can't bring a blanket to the game. Technically, I didn't."
3. "If your office thermostat is a personality test, this is the answer."
4. "Rating every 'wearable blanket' on how embarrassing it looks in public. This one passes." (Use only our own product. Do not show or name competitors.)
5. "The text he got from me at minute 3 of the bonfire: 'never mind, I'm warm.'"

### 3 video concepts (Hook → Bridge → Context → Payoff, about 15–25 s)
**Concept A: "Sideline Mom" (20 s)**
1. 0–2 s HOOK: Wide shot of a cold sideline at dawn, breath visible. On-screen text: hook #1.
2. 2–5 s BRIDGE: Mom shivering in a puffer. Cut to her pulling the poncho from a tote.
3. 5–14 s CONTEXT: Poncho thrown on over the puffer, hands slide into pockets, close-up of the sherpa texture. Coffee cup held through thumb-hole cuffs (a high artifact-risk shot; use a real sample if possible).
4. 14–20 s PAYOFF: Other parents glance over. She raises her coffee. Text: "one size, zero shame." End card with product.

**Concept B: "Christmas-market date" (couples, 18 s)**
1. 0–2 s HOOK: Hook #5 as a text-message overlay on string lights.
2. 2–5 s BRIDGE: He offers his jacket. She declines with a smirk.
3. 5–13 s CONTEXT: She opens her poncho and wraps half of it around him (walk-and-talk, slow motion). Market stalls, mulled wine.
4. 13–18 s PAYOFF: Both laughing, warm. Text: "matching set coming." This tests demand for a couples version before sourcing it.

**Concept C: "Office Thermostat" (15 s)**
1. 0–2 s HOOK: A thermostat shot at 66°F. Text: hook #3.
2. 2–4 s BRIDGE: Coworker in a parka. Cut to the main character calm and smug.
3. 4–11 s CONTEXT: Typing in the poncho, standing up to a meeting, pockets holding a phone. It looks like a cardigan, not a blanket.
4. 11–15 s PAYOFF: Boss: "Where'd you get that?" Freeze frame, product card.

---

## 5. Supplier research (AutoDS, 2026-12-01)

**Priority gap result: no verified non-Amazon single-unit supplier was found for a double-layer sherpa poncho with pockets and thumb holes.** Searches run (all read-only):
- `search_products` "sherpa wearable blanket poncho pockets" (AliExpress and private suppliers). Results were camping/tactical ponchos (OneTigris $54.82), a blanket hoodie (`6a01ad5e6884d700018b1258`, $32.95–34.18, CN 17 days) and one flannel wrap (below).
- "blanket shawl poncho" with a US-warehouse filter: only Amazon (Epsion, Cobety knit shawls, ExtremeHEAT heated poncho $59.95–89.95, PAVILIA).
- "sherpa shawl wrap thumb hole": irrelevant (wrist sleeves, wool scarves).
- "wearable blanket" (private suppliers only): MIDSUM hooded blanket (AutoDS Warehouse `64088d1e66e399ad7e7cf9fa`, $17.39–24.32, CN 11–14 days, **no returns**) and a double-sided fleece hoodie (`65743dd194dc1008f802f5b8`, $8.72–14 + $8.99, US 4–6 days). Both are hoodie-style, not ponchos.
- "fleece poncho cape pocket women winter" (AliExpress, $8–35): knit or printed fashion capes (Zeeba Store $17.36, listed as US warehouse but 11 days). No sherpa with pockets.
- "sherpa poncho" (US warehouse; private suppliers, CJ, AliExpress): printed/knit ponchos only (Bassem private supplier $28.22–33.85 + $4.99, US 2–4 days, 14-day returns).
- `get_similar_products` on the flannel wrap returned unrelated items (handbag bags, car bulbs), so the tool is not useful for this category.
- `search_1688_offers_by_image` on the Hixiaohe hero image returned 7 offers. All are knit cardigans and wool shawls by title (similarity 52–78). **No sherpa poncho match.** 1688 also needs a paid sourcing request (1 auto-order credit) to become orderable, which is outside this read-only task.

| Option | ID | Product match | Cost (VERIFIED) | Shipping (VERIFIED) | Warehouse | Variations | Reliability signals | Notes |
|---|---|---|---|---|---|---|---|---|
| **A. PAVILIA (Amazon)**, best available | Amazon `B07VRF8PT4` (Navy), AutoDS `_id e37622d7319265ffdf00d0f1`; also `B08HPLBXD5`, `B0849V58Z9` | Partial: flannel fleece with sherpa trim, hood, buttons, 2 pockets, 58x72 in. **Not** double-layer full sherpa, **no** thumb holes. | $19.99 (Wine, Sea Blue, Navy, Purple, Light Grey, Tartan Plaid, Checker White) / $24.99 (others) | $0; 2–9 days | US | 16 colors/prints, one size ("Runs Large") | 4.6 stars, 5,372 ratings; Amazon 30-day return policy (AutoDS) | Retail arbitrage. Amazon-branded packaging, possible order cancellation, Amazon-as-supplier policy risk. Stock on Navy is 13 and Cheetah 2. |
| B. AliExpress, Charlie Luna Store (alternative, poor match) | `3256810053908279`, AutoDS `_id 6952ba040a31a6000145715f` | Poor: printed plaid coral-fleece wrap blanket 80x135 cm. Not a sherpa poncho. | $12.55–13.15 | $0; 13 days (AliExpress Selection Standard, tracked) | CN | 5 colors (A–E), one size | **3 orders, 3 ratings (4.7), stock 2–9 per variant**, created 2025-12-29 | Not recommended: product mismatch and stock too thin. |
| C. AutoDS Warehouse, MIDSUM hooded blanket (category alternative) | private supplier `8182840361252`, `_id 64088d1e66e399ad7e7cf9fa` | Different product (blanket hoodie with sleeves) | $17.39–24.32 | $0; 11–14 days | CN | Not read | White-label invoice allowed. **All sales final, no returns.** | Only relevant if the product pivots to a hoodie (overlaps P04). |

- MOQ: 1 unit for A, B and C (dropship). Customization (embroidery, custom labels, POD): **Not available or Not verified** from any of these listings. A white-label invoice is available only on C.
- **Next step to close the gap (needs user authorization):** (1) Ask the AutoDS sourcing team / Orders Processor, or run `create_1688_sourcing_request` (costs 1 non-refundable auto-order credit), using the Hixiaohe images. (2) Order one sample from any candidate before launch. Neither was done.

---

## 6. Financials (USD; store currency is SAR, flagged)

Assumptions are labelled. "VERIFIED" means tool-confirmed on 2026-12-01.

| Line | Value | Basis |
|---|---|---|
| Selling price | $44.99 | ESTIMATE (Section 1) |
| Product cost | $24.99 (worst-case PAVILIA color; $19.99 for 7 colors) | VERIFIED (AutoDS) |
| Shipping | $0.00 | VERIFIED (AutoDS) |
| Landed cost | $24.99 | Calculation. US-sourced, no import duty. |
| Payment, Shopify Payments 2.9% + $0.30 | $1.60 | ASSUMPTION (standard rate) |
| Payment, MyFatoorah alternative (about 2.5–3%; midpoint 2.75%, no fixed fee assumed) | $1.24 | ASSUMPTION |
| Refund/return allowance (6% of price: one size lowers fit returns; quality/"not sherpa" complaints possible) | $2.70 | ASSUMPTION |
| **Contribution before content (Shopify Payments)** | **$15.70 (34.9%)** | Calculation |
| Contribution before content, $19.99 colors | $20.70 (46.0%) | Calculation |
| Amortized content per order (about $336/month ÷ 100 orders/month, ASSUMPTION) | $3.36 | ASSUMPTION |
| **Contribution after content** | **$12.34 (27.4%)** | Calculation |
| With MyFatoorah instead | $12.70 after content | Calculation |
| Sales tax | Collected and remitted, pass-through. Not in margin. | ASSUMPTION |

**Break-even on a stated fixed test cost** (ESTIMATE): 1 sample $24.99 + 1 month of content for this product (6,720 credits, assumed about $336) + apps (assumed $30/month) = **$390.99**. Divided by $15.70 per order, that is **25 orders**. Note that the current Higgsfield balance (1,010 credits) covers only about 3–4 usable videos, so a credit top-up is required for any real test.

Revenue is not profit. Platform fees for TikTok Shop (if sold there instead of Shopify) are Not modelled.

---

## 7. Competitive opportunity
- **Why it has potential:** proven, growing US demand (15,697 units/30d, 30d +130%) driven by many independent creators, a one-size product and clear visual payoff.
- **Why people buy:** warmth plus hands-free plus "presentable in public", at a gift price.
- **Competitors do well:** affiliate scale (C1), price and color range (C2), brand trust (C3).
- **Competitors do poorly:** generic, keyword-stuffed listings; home-centric framing; older-skewing creative (C2); no outdoor-event storytelling.
- **Differentiation:** outdoor-event positioning, a couples "share the poncho" story, gift packaging, and possibly embroidered initials (unverified).
- **Saturation:** medium. The TikTok Shop leader has 791 affiliates.
- **Demand trend:** **growing into December** (daily units in late November about 595/day vs about 502/day earlier). Expect a seasonal decline after February. Google Trends: Not verified.
- **Seasonal vs evergreen:** recurring seasonal (Oct–Feb).
- **Brand path:** a "cozy outdoors" capsule (poncho, then matching beanie and mittens, then a couples set) under one brand. Needs a supplier who can customize.

## 8. Risks
1. **Fulfillment (critical):** no verified non-Amazon supplier. Amazon retail arbitrage brings Amazon-branded boxes, possible cancellations and policy risk. The only CN listing found has 3 orders and single-digit stock.
2. **Product mismatch:** the PAVILIA unit is flannel with sherpa trim, hooded and buttoned, with no thumb holes. Customers drawn by "double-layer sherpa" content may complain. Content must show the actual unit.
3. **Flammability (safety/legal):** sherpa and fleece are raised-surface fabrics under 16 CFR 1610. Class 1 is acceptable; Class 2 means intermediate flammability, "use with caution"; Class 3 is dangerously flammable and banned for apparel ([CPSC Clothing FAQ](https://www.cpsc.gov/FAQ/Clothing); [16 CFR 1610.4](https://www.law.cornell.edu/cfr/text/16/1610.4)). Supplier test reports or a General Certificate of Conformity: **Not verified.** Avoid "fire-pit"/bonfire-proximity imagery in ads (Concept B is a market, not a fire, for this reason). Replace hook #5's bonfire with a "heater" or "market" setting if QC prefers.
4. **IP:** do not use "Barefoot Dreams", "Oodie", "Comfy", "PAVILIA" or L.L.Bean names or images. "Look for less" language must not imply equivalence to a named brand.
5. **Timing:** Christmas 2026 can only be met with US stock (Option A). CN routes (11–17 days) plus store build and processing miss 12-25. Valentine's Day 2027 is not a natural occasion for this product. "Galentine's / cold-girl winter" is a weaker hook. January–February cold-weather demand remains.
6. **Import duties:** if a CN supplier is later used, check whether AliExpress prices include US import duties after the 2025 suspension of the US de minimis exemption (Not verified).
7. **Platform policy:** TikTok Shop dominance means organic viewers may buy from TikTok Shop listings rather than our Shopify store. Driving off-platform traffic from TikTok organic is weaker than on Instagram and Facebook.
8. **Store currency SAR vs USD:** must be resolved before a US test.

## 9. Research confidence and unverified items
**Research Confidence: Medium.** Demand and creative metadata are tool-verified. Supplier fit is weak, and there is no sample, no comments, no paid flags and no Trends data.

Unverified / access limits:
- Video visuals, hooks on screen, music, comments and purchase-intent share (TikTok blocked; metadata only).
- Paid vs organic status (Meta Ad Library not accessed; no TikTok ad flag in the API).
- Hixiaohe color list, materials, supplier origin and return policy.
- L.L.Bean price beyond the WebSearch snippet; The Oodie pricing.
- Any non-Amazon sherpa poncho supplier with pockets and thumb holes; customization options; sample quality; flammability test reports.
- USD value of Higgsfield credits ($0.05/credit is an assumption); app costs; refund rate.
- Google Trends seasonality.
- Whether a men's or larger cut exists for the couples variant.

Sources: AutoDS TikTok Analytics and catalog (tool calls, 2026-12-01); [Walmart PAVILIA listing](https://www.walmart.com/ip/PAVILIA-Angel-Wrap-Hooded-Blanket-Sherpa-Lined-Wearable-Blanket-Women-Cozy-Poncho-Throw-Adult-Plush-Warm-Cape-Shawl-Pockets-Hood-Gift-Wife-Mother-Win/981605121); [L.L.Bean Cozy Sherpa Wearable Throw](https://www.llbean.com/llb/shop/126040?qs=+3162403); [CPSC Clothing FAQ](https://www.cpsc.gov/FAQ/Clothing); [16 CFR 1610.4](https://www.law.cornell.edu/cfr/text/16/1610.4).
