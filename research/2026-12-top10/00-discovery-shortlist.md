# Phase 1 — Discovery & Shortlist (Top 10)

- Date of research: 2026-12-01
- Author: Product Research agent (Phase 1, discovery only)
- Status: research recommendations for QC review. These are NOT final selections. Nothing was imported, published, purchased, sourced or generated.

---

## 1. Methodology and tools used

### 1.1 Account state (read-only checks)
| Check | Result |
|---|---|
| `get_user_subscription` | Add-ons `orders_processor` (status 1) and `product_hub` (status 1). **Both are on a trial that expires 2026-12-02 12:04 UTC.** After that the TikTok Analytics tools will probably return `forbidden`, so deep dives that need TikTok data must run before then. Credits: auto-order 5, product-finder 400, AI-rewrite 30. None were spent. |
| `list_stores_api` | 1 Shopify store, id **6099844** (`wpf61y-b9.myshopify.com`), 0 listings. **Store default_currency = SAR**, while the Marketplace region is US/USD. QC/user should check this mismatch before any US launch. |
| `get_marketplace_settings` | Ships To = **US**, currency **USD**. So all `search_products` results are US-region listings. |
| Higgsfield `balance` | 1,010 credits, plan "plus". |
| Higgsfield `estimate_video_cost` | `seedance_2_5` (the default video model), 8 s, 9:16, 720p = **56 credits per generation** (quote only, nothing generated). At 4 videos/day with about 2 generations per usable clip, that is roughly 450 credits/day, so the current balance covers about 2 days. This affects every product on the list. |

### 1.2 AutoDS calls: what worked and what to watch for
| Call | Worked? | Notes for deep-dive agents |
|---|---|---|
| `get_winning_products` (sort `-created_at`, `created_date=30`; `search="slippers"`, sort `-orders_count`) | Yes | Returns `orders_count`, `engagement`, `saturation`, `competitors`, suggested `sell_price`/`profit`, warehouse and shipping. `search` works. |
| `get_tiktok_products` | Yes | **limit=30 overflowed** (65 KB) and was saved to a file. Keep limit at 15 or less. There is no free-text search. Filter by `category`, using the AutoDS category ids that appear in each row's `categories[]`. Ids used: Home & Garden > Bedroom `6169735594f2b1708dccdbf0`; Women > Clothing `6173ef0862f03545a4bf970d`; Clothing, Shoes & Jewelry `6169735894f2b1708dcce22c`; Men > Clothing `6173ef0962f03545a4bf9811`. Range filters (`price="-70"`, `sold_units_during_7d="3000-"`) work. |
| `get_tiktok_product_details` | Yes | Adds `rating`, `reviews_qty`, `related_videos_qty`, `affiliates_qty`, `in_stock_qty`, `created_at`. Takes the 32-hex `id`. |
| `get_tiktok_product_videos` | Yes | Takes the 19-digit `internal_id`. `sort_field=stats.play_count` works. Returns the creator handle, post URL, views, likes, comments and date. |
| `search_products` | Yes | Responses are very large because of image arrays (one 6-item query was 55 KB and overflowed). Use limit 3–6. Bash is not available, but `Grep` on the saved overflow file can pull titles and prices. `site_name` `in` `aliexpress,private_suppliers` works, and so does `variations.variation_details.warehouse` `in` `US`. |
| `get_product_by_id`, `get_product_regions`, `get_similar_products`, `get_tiktok_product_overview`, `get_categories` | Not called | Untested in this phase. Use them in deep dives for variation-level cost and shipping. |

Data-quality caveats in AutoDS TikTok data:
- `gained_units_sold` shows days with 0 between high days (e.g., 2026-11-27/28/29). These are likely refresh gaps, not real zero-sales days.
- Some `price` values are clearly wrong (e.g., a medicube serum at 9,878.7).
- All unit and GMV numbers are AutoDS/TikTok-Shop analytics estimates, not audited sales.

### 1.3 Web research
WebSearch was used for press, retail and trend coverage. Each source is cited inline with its URL. Where a source is a brand blog or affiliate article, it is labelled as such.

---

## 2. Access limitations (exact)
- **trends.google.com: blocked** (host does not resolve in this session). No Google Trends data was observed. Any "seasonality" statement below is reasoning, not Trends data.
- **www.tiktok.com: blocked** (host does not resolve). I did not open any TikTok page or watch any video. All TikTok video metrics (views/likes/comments/dates/handles) come from the AutoDS `get_tiktok_product_videos` API only.
- Instagram, Pinterest, Amazon BSR pages and Etsy were **not accessed** directly. Etsy best-seller status is Not verified.
- No supplier was contacted. No samples were ordered.
- AutoDS supplier prices and shipping are the catalog's listing-level min/max. Variation-level cost and shipping are **Not verified** until `get_product_by_id` is run.

---

## 3. Longlist (27 candidates) and cut decisions

Shortlisted (10): see Section 4 (P01–P10).

Rejected (17):
| # | Candidate | Evidence seen | Rejection reason |
|---|---|---|---|
| R01 | Oversized throw blankets (Comfrt Dreamer, Mellow Cloud Throw, UFIST striped plush) | Comfrt Dreamer 44,056 units/7d at $128.70 (TikTok id 20b641ed4ea3eab4cd7126a7f7881c77); UFIST striped plush 11,304/7d, viral_score 44 | Not wearable. Big brands own the category. Wearable versions (P03/P04) capture the same demand with more room to differentiate. |
| R02 | Leopard faux-fur coat | Fashion Nova 3,966/7d, but 3,734 of those units fell on a single day (2026-11-26) | One-day spike, not consistent demand. Brand-driven. High sizing and return risk. |
| R03 | Men's "faux bare butt" Christmas pajama pants | 17,200 units/30d (TikTok 1732754196310954965); 259 videos; @witdad 5.6M views 2026-11-24 | Strong signal, but Christmas 2026 cannot be met from CN shipping (13–17 days) after store build. Taste/brand risk. Re-check for Christmas 2027 or as a Valentine's "gag gift" variant. |
| R04 | Santa-style fleece longline coat | 15,715 units/30d (TikTok 1732837164865458507) | Costume/seasonal. Window too tight. |
| R05 | Heated jackets (Snullo) | 5,754/7d, $66.86 | Battery-heated garment: UL/FCC and lithium shipping risk, high cost. Violates the "flag heated items" rule. Skip unless a certified supplier is verified. |
| R06 | USB heated hooded blanket (AliExpress 1005010425549303) | AutoDS search result, $37.69 + $25.33 shipping | Uncertified heating element. Shipping cost makes it uneconomic. |
| R07 | Sculpting/tummy-control leggings (Halara, YEOREO) | Halara 27,005/7d; YEOREO 23,408/7d | Brands dominate. Activewear, not the cozy niche. Saturated. |
| R08 | Jelly bras (OEAK) | 39,726/7d | Intimates sizing and return risk. No niche/emotional angle for us. |
| R09 | Fajas / shapewear bodysuits (KKPeople, Luxseren) | KKPeople 39,456/7d | Body-image claims, sizing returns, sensitive ad policies. |
| R10 | K-beauty skincare (medicube, Dr.Melaxin, etc.) | Dominate TikTok Shop top 30 | Regulated cosmetics, brand-owned. Not dropshippable as our own product. |
| R11 | eGift cards (DoorDash, PlayStation, Target) | Top TikTok sellers | Not a physical dropship product. |
| R12 | Kids LED drawing board | GOMYMO 26,990/7d | Children's product (CPSIA / child-safety testing). Off-niche. |
| R13 | Heart-shaped purse light | AutoDS winning 8e07bdd5498fae81b9ffe3c1; suggested sell $22.89 | Low AOV, battery, saturation 40, weak niche fit. |
| R14 | Inkless baby/pet paw-print kit | AutoDS winning 501805389b8bf71e2b987ba4 | Newborn skin contact (safety claims), low AOV. |
| R15 | Trash-can novelty mug | AutoDS winning 408b51e538341ee6eef18dda (136 orders) | Novelty with short lifespan. Breakage risk. Weak content longevity. |
| R16 | Animal kigurumi onesies/robes | AliExpress 1005003069595515 etc. | Character IP is common in the category, plus kids sizing. Robe demand is better captured by P01. |
| R17 | Fuzzy cow-print slippers | AutoDS winning b7479730865145459a5eab3b, 76138ce6bc58521ac0bd54ed | Duplicates P07. The cat-lover niche is more passionate. |

---

## 4. Shortlist (P01–P10)

Legend: "TT" = TikTok Shop analytics via AutoDS (estimates). "AutoDS _id" = AutoDS catalog id (for `get_product_by_id`). "Not verified" = not confirmed in this phase.

---

### P01 — `plush-fleece-robe` (His & Hers double-sided plush robe)
- **Definition:** A full-length, double-sided plush/coral-fleece robe. The baseline is the viral women's TikTok Shop robe. The differentiation is a matched His & Hers couples set ("our Sunday robes") and a gift-box presentation for Christmas and Valentine's Day.
- **Proposed target market:** US (primary). Evidence: US TikTok Shop velocity below, and US is the store's stated market. Secondary hypothesis: UK/CA cold-climate gifting (Not verified).
- **Demand evidence:**
  - TT product `c7a1f69e24f1cabf5009c85039271a89` / internal `1731748247366767371` (seller "Siyue Clothing Store", US): **20,142 units 7d; 50,793 units 30d; 91,698 units 90d; 169,167 all-time**; price $50.06; rating 4.7 (9,351 reviews); **5,519 related videos, 2,276 affiliates**; listing created 2025-11-10; 30d growth +44%. Observed 2026-12-01.
  - Top videos from the AutoDS video API. I did not watch them.
    - https://www.tiktok.com/@sabinagilman1998/video/7602408810900163853 : 12.9M views, 136.5k likes, 2026-02-04. Caption uses **#barefootdreams**, a brand-adjacency/IP flag.
    - https://www.tiktok.com/@tanamongeaulol/video/7668540120366140703 : 10.0M views, 2026-07-31.
    - https://www.tiktok.com/@melleefrank/video/7677296223920885006 : 6.6M views, 2026-08-25.
  - Repeated demand across creators and months (Jan, Feb, Jul, Aug 2026), not a single viral hit.
- **Competitors found:** Siyue Clothing Store (TikTok Shop, above); PAVILIA plush robe (Target listing via AutoDS, `_id 69acc8f8dc82650001f4f739`); TMOYZQ robe (Walmart, `_id 68daf994a86f580001406279`); The Oodie sherpa robe https://us.theoodie.com/products/love-candy-sherpa-robe. Barefoot Dreams is the premium benchmark brand. Do not reference its name in our marketing.
- **AutoDS supplier candidates (US region listing data):**
  - AliExpress `4001308819622` (AutoDS `_id 6197d6d8bd7cd6f7dfa3a157`): "Double-Sided Coral Fleece Couple Kimono Robe", $17.82–24.97 + $14.18 shipping, CN, 16 days.
  - AliExpress `3256805962447153` (`_id 993b37015b3396fcfa848a58`): couple flannel robe, $21.98 + $16.20 shipping, CN, 21 days.
  - Walmart `5172529585` (`_id 68daf994a86f580001406279`): $24.99–32.99 + $5.99–9.99, US, 8–12 days. Retail-arbitrage source, so packaging and policy risk.
- **Main risks:** Bulky item, so CN shipping ($14–16) eats margin and is slow. Retail-arbitrage sources ship branded packaging. Brand-dupe/IP language must be avoided. Couples sets mean 2 sizes per order, which raises size-exchange risk.

---

### P02 — `fleece-lined-tights` (skin-illusion fleece tights, inclusive-shade angle)
- **Definition:** Fleece-lined "fake translucent" thermal tights. Differentiation: a full skin-tone shade range, because press coverage says most offer one beige lining shade. Also plus-size fit, and "date-night / office in winter" styling content.
- **Proposed target market:** US (primary, from TT volume). Secondary hypothesis: UK/Northern & Central Europe, where cold climates make tights culturally standard (Not verified; regional supplier/shipping needed).
- **Demand evidence:**
  - TT `05171b7a54112939546a39cf104682ee` / `1729406693411230691` (SWEET MAYHEM): **27,064 units 7d; 88,525 units 30d; 786,055 all-time**; $29.93; 6,017 related videos.
  - TT `f9fddd9bde56902206571aab3757319c` / `1731546902730674406` (OEAK-Bras): 23,302 units 7d; $19.99; 30d growth +54%.
  - TT `235d503e3e1daf609790e7059587da42` / `1732003360395072485` (OUC STUDIO): 13,852 units 7d; $49.90 (multi-pack).
  - TT `7c73cd7551003e5e11e5c19c11f84f71` / `1729557461873955291` (Tournesol Store): 11,552 units 7d; $29.99.
  - Videos (AutoDS API):
    - https://www.tiktok.com/@mykattshop/video/7556992074424372511 : 26.4M views, 2025-10-05.
    - https://www.tiktok.com/@mahalynnxo/video/7546692341193624887 : 23.7M views, 2025-09-06.
    - https://www.tiktok.com/@meyatatiana/video/7542965490960846094 : 15.1M views, 2025-08-28.
  - Press, mostly affiliate articles:
    - https://whowhatwear.com/fashion/winter/fleece-lined-tights
    - https://bestreviews.com/articles/fashion/womens-clothing/tiktok-viral-fleece-lined-tights : claims 40,000+ Amazon buyers in one month, date range not stated.
    - https://www.aol.com/lifestyle/seen-tiktok-viral-winter-leggings-211700779.html
- **Competitors found:** SWEET MAYHEM, OEAK, Tournesol, OUC STUDIO (all TikTok Shop sellers above). CHRLEISURE (Amazon, per BestReviews).
- **AutoDS supplier candidates:**
  - Private supplier `6793192013896` (`_id 6573f7b394dc1008f802f28e`): $7.19 + $8.99 shipping, **US warehouse, 4–6 days**. 7-day returns. White-label invoice allowed.
  - AliExpress `1005011855720760` (`_id aa6ed267d5065c55e8e0438d`): $9.09–10.39 + $1.99, CN, 12 days.
  - AliExpress `1005006133152173` (`_id 6608db928b46e70308280930`): $4.39–9.89 + $1.99, 13 days.
  - AliExpress `1005006861167006` (`_id 6887d0266cd5b503678973a2`): $3.55–7.25 + $1.99, 12 days.
- **Main risks:** Heavily saturated, and TikTok Shop price anchor is $20–30. Sizing returns. "Slimming" claims. Quality variance (pilling, runs). The shade-range differentiation depends on supplier shade availability (Not verified).

---

### P03 — `sherpa-wearable-poncho` ("the blanket you can wear outside")
- **Definition:** A double-layer sherpa/fleece wearable blanket poncho/shawl with pockets and thumb holes, one size. Positioning: stylish outdoor/"cold girl" outfit layer rather than a couch blanket. Couples variant: matching his/hers for stadium, campfire or Christmas-market dates.
- **Proposed target market:** US (TT data). It also fits outdoor-event culture (football games, fall/winter markets).
- **Demand evidence:**
  - TT `a9f21c68a745ad4ade911c64d55822df` / `1731722632816333732` (Hixiaohe): 4,165 units 7d; **15,697 units 30d; 30d growth +130%, 90d growth +1,971%**; $50.69; rating 4.6 (1,439 reviews); 2,070 videos; 791 affiliates; listing created 2026-01-19.
  - Videos (AutoDS API):
    - https://www.tiktok.com/@torijflow/video/7686578475116875039 : 8.8M views, 2026-09-18.
    - https://www.tiktok.com/@tiiffancy/video/7697298204039056653 : 2.4M views, 2026-10-16.
    - https://www.tiktok.com/@tiiffancy/video/7595732960557403405 : 1.9M views, 2026-01-19.
  - Early-to-growing stage: lower absolute volume than P01/P02, but steep growth.
- **Competitors found:** Hixiaohe (TikTok Shop); PAVILIA hooded blanket poncho (Amazon B07VRF8PT4, AutoDS `_id e37622d7319265ffdf00d0f1`); The Oodie (wearable-blanket category leader, us.theoodie.com). Third direct poncho competitor: Not verified.
- **AutoDS supplier candidates:** Amazon `B07VRF8PT4` / `B08HPLBXD5` / `B0849V58Z9` (PAVILIA, `_id e37622d7319265ffdf00d0f1`, `1091038bb3140d8eb92406e9`, `a235b8a5fbdc69a38bdc69ae`): $19.99–24.99, free shipping, US, 2–13 days. Amazon-as-supplier is a brand and arbitrage risk. **An AliExpress/private-supplier sherpa poncho with pockets: Not verified (no match found yet).**
- **Main risks:** No verified non-Amazon supplier yet. Bulky. One-size fit expectations. Seasonal (Oct–Feb).

---

### P04 — `oversized-blanket-hoodie` (sherpa wearable blanket hoodie, couples "his & hers")
- **Definition:** An oversized sherpa-lined blanket hoodie, the proven baseline (The Comfy/Oodie category). Differentiation: a couples matching set (coordinated colours), a long-distance "wear my hug" gift angle, and premium gift packaging.
- **Proposed target market:** US primary. Proven US category with large brands. UK/AU are where The Oodie is strong (Not verified with data this phase).
- **Demand evidence:**
  - TT Comfrt Signature Hoodie Mega `1167ddefb56e91206d66d57b62a8068f`: 12,403 units 7d, $50.70, 30d growth +104%. TT Comfrt Minimalist Hoodie Mega `ed937bbde1cccf939751a642164f9ee6`: 8,445 units 7d. Both show oversized-cozy apparel velocity. They are hoodies, not blanket hoodies.
  - Comfrt growth claims (third-party blog, unverified): https://virlo.ai/blog/how-comfrt-grew-on-tiktok-2026
  - The Comfy: $150M in sales since 2017, per AOL citing CNBC (older figure): https://www.aol.com/gigantic-blanket-hoodie-hybrid-only-163600875.html. See also https://www.elitedaily.com/p/the-comfy-blanket-sweatshirt-is-all-over-tiktok-its-peak-cozy-vibes-54811305
  - TikTok Shop data specific to blanket hoodies (non-brand): **Not verified** this phase.
- **Competitors found:** The Comfy (Shark Tank brand); The Oodie; Comfrt (TikTok Shop); Huggle (Walmart: https://www.walmart.com/ip/Huggle-by-Huggle-Ultra-Plush-Fleece-Sherpa-Gray-Wearable-Blanket-Hoodie-One-Size/910118682).
- **AutoDS supplier candidates:**
  - AliExpress `1005007989438043` (`_id 6a01ad5e6884d700018b1258`): $32.95–34.18, free shipping, CN, 17 days.
  - AliExpress `3256809983150186` (`_id 68f82b06b7bfea0001cb4d1b`): extra-long, $20.75 + $18.39, 15 days.
  - Amazon `B0FDJLNHJM` OLAOLA (`_id edb231424f8d7d8aa63a0d7f`): $19.99, US, 2 days.
  - Amazon `B08FQZ2MVQ` Venustas (`_id 6195f33042a85cc3861df74d`): $39.99–45.99.
- **Main risks:** **IP: The Comfy's maker has a history of enforcing design rights against look-alikes. The details are Not verified and need a legal check before launch.** Mature, saturated category. Heavy parcels with high CN shipping. Thin margin at the $40–60 price point.

---

### P05 — `couples-matching-pajamas` (coordinated, not identical, couples PJ sets for Valentine's 2027)
- **Definition:** Flannel or fleece couples pajama sets in a coordinated palette (e.g., his plaid / her solid in the same colours), sold as one bundle. The baseline is family Christmas PJs, which is huge. The differentiation is couples-only, Valentine's red/pink/burgundy, plus "first Valentine's together" storytelling.
- **Proposed target market:** US (Valentine's Day 2027-02-14). Work back from the date: store and content live by ~2027-01-05. CN shipping 13–17 days means order cutoff around 2027-01-25 to 01-28. **Christmas 2026 is too late for CN shipping.**
- **Demand evidence:**
  - Glossy, Nov 2025: nearly half a billion TikTok views for "matching Christmas pajamas" in 2024, and Pinterest searches up 130%+: https://www.glossy.co/fashion/fashion-briefing-more-brands-are-getting-in-on-the-big-business-of-matching-holiday-pajamas/
  - Retail presence: American Eagle couples holiday PJs https://www.ae.com/us/en/o/matching-holiday-pajamas-for-couples ; Primark https://www.primark.com/en-us/a/inspiration/family-time/best-couples-matching-pajamas ; The Knot https://www.theknot.com/content/matching-couple-pajamas
  - Adjacent TT signal: gag Christmas pajama pants, 17,200 units/30d (R03).
  - Valentine's-specific volume: **Not verified** (the only coverage is brand marketing or old).
- **Competitors found:** PatPat (Walmart listings via AutoDS, e.g., `_id 68de8989619fdf00019518ed`, $8.89–21.89 + $6.99, US 1–4 days; also https://www.patpat.com/blogs/family-adult/best-matching-pajamas-for-couples); American Eagle; Primark.
- **AutoDS supplier candidates:** AliExpress `3256806976775296` (`_id 691fefb0a052cd000167da3a`): men's flannel plaid PJ set, $22.78–28.66, free shipping, 13 days. **A matching women's set from the same supplier is Not verified.** PatPat via Walmart is a brand product, not our own.
- **Main risks:** Two-size bundles raise size-exchange risk. Need a single supplier that makes both his and hers in matching fabric (Not verified). Seasonal peak (Dec/Feb).

---

### P06 — `long-distance-touch-bracelets` (couples gift, Valentine's 2027)
- **Definition:** Paired app-linked bracelets that vibrate and light up when the partner touches theirs. Niche: long-distance couples, military couples, "first Valentine's apart". **This is not apparel. It is the highest-AOV couples item found.**
- **Proposed target market:** US primary (LDR and military-family communities). Secondary hypothesis: UK/EU (TOTWOO sells via eBay.de); Not verified.
- **Demand evidence:**
  - AutoDS winning product TOTWOO Sun & Moon `B0DFCDLGK8` (`_id 4a5d2318efe39910451d89ff`): added 2026-11-30, engagement 100, saturation 20, cost $126–143, AutoDS suggested sell $311 (AutoDS estimate).
  - Brand blog claims of TikTok virality (brand source, unverified): https://totwoo.com/blogs/twoo-connect/the-bracelet-that-broke-the-internet-why-tiktok-can-t-stop-talking-about-this-valentine-s-day-gift
  - Retail: Walmart TOTWOO $85–140 https://www.walmart.com/ip/TOTWOO-Candy-Collection-Long-Distance-Touch-Bracelets-Couples-Vibration-Light-Love-Pair-Couples-Long-Relationship-Gifts-Girlfriend/15331774355
- **Competitors found:** TOTWOO (totwoo.com, Walmart, eBay); EAOYAO (Amazon `B0DRYNG8HR`, AutoDS `_id 557a290b6f8366ee2feda206`, $69.99, US, 4 days); generic eBay listing (`_id 051615157991a2b71d7ea541`, $95.62).
- **AutoDS supplier candidates:** Only branded/Amazon sources found. **A generic white-label supplier with app support: Not verified.**
- **Main risks (critical):** Lithium battery + Bluetooth means FCC certification, battery shipping rules and app-support dependency. Reselling a branded product is not "our" product. Small, shiny, touch-dependent object is hard for AI video (hands and fine manipulation). Low review base (3.8 stars on one reseller). **Likely WATCH unless a certified white-label supplier is verified.**

---

### P07 — `cat-paw-slippers` (fluffy cat-paw house slippers for cat lovers)
- **Definition:** Fluffy closed-toe slippers with a 3D cat-paw design. Passionate niche: "cat moms/dads". Extensions: matching cat-paw socks, his/hers sizes, "for you and the cat" gift sets.
- **Proposed target market:** US (AutoDS US listings, Walmart/Amazon/H&M presence). UK/JP cat-culture markets are hypotheses (Not verified).
- **Demand evidence:**
  - AutoDS winning `69d58dbf6c016d0001d1b3ca` (AliExpress `3256811353495600`): **600 orders**, engagement 80, saturation 40, cost $5.39–7.85 + $1.99, 13 days. AutoDS suggested sell $39.99 (AutoDS estimate). Added 2026-10-18.
  - AutoDS winning `68d7e7faf491a0000196ec58` (AliExpress `3256808077603513`): 73 orders. Shipping $23.44, which is uneconomic.
  - Amazon cat paw slipper with 4.6 stars and 3,000+ reviews per AOL (affiliate article): https://www.aol.com/articles/amazon-selling-super-cute-fuzzy-140000454.html
  - Mainstream retail presence: H&M https://www2.hm.com/en_us/productpage.1362578001.html ; Walmart https://www.walmart.com/ip/Cat-Paw-Slippers-Cute-Funny-3D-Cat-Paw-Cartoon-Slipper-Thickened-Anti-Slip-Fuzzy-Cat-Foot-Slippers/14735114029
  - Viral cat-slipper content: https://www.aol.com/custom-cat-slippers-dad-lead-220000491.html (21M views claimed, date unclear).
  - **TikTok Shop sales data: Not verified (not queried).**
- **Competitors found:** H&M; Walmart third-party sellers; Amazon sellers (names Not verified).
- **Main risks:** Shoe sizing. Low price anchor ($10–24 at retail) caps the price. Quality (sole grip). Bulky-ish parcel.

---

### P08 — `mens-fleece-lined-pants` (fleece-lined tactical/work pants, gift for him)
- **Definition:** Windproof, fleece-lined cargo/tactical pants for men. Niche: outdoor workers, hunters, dog walkers, "he's always cold at the game". Couples tie-in: "his fleece pants + her fleece tights" winter bundle (pairs with P02).
- **Proposed target market:** US northern states and Canada (cold-climate work wear). Canada is a hypothesis; Not verified.
- **Demand evidence:**
  - TT `939ebf735380733ab55050d935def96f` / `1731640525806539670` (HOMUG-DIRECT): **13,422 units 7d; 38,005 units 30d; 60d growth +137%**; $33.90; 105,555 all-time.
  - TT `e1e65366bbbff440f94729273cd1d314` / `1732655378951016644` (HOMUG-Tactical overalls): 3,714 units 7d, but 4,329 of the sales fell on a single day (2026-11-29). Spike, treat with caution.
  - Videos for HOMUG: Not pulled this phase.
- **Competitors found:** HOMUG-DIRECT and HOMUG-Tactical (TikTok Shop). Third competitor: Not verified.
- **AutoDS supplier candidates:**
  - AliExpress `1005007360043809` (`_id 692e45ac013a56000165104c`): fleece cargo joggers, $12.05–14.89, free shipping, 14 days. Different style from HOMUG tactical.
  - AliExpress `1005005941860672` (`_id 39a7cac3f4c9a9408e1b1b49`): fleece-lined waterproof softshell pants, $24.09–34.59, free shipping, 13 days.
- **Main risks:** Men's sizing (waist/inseam) returns. Brand-led competition. The exact tactical style is Not verified at AliExpress. Male buyers are less impulse-driven, though the gift buyer is often a partner.

---

### P09 — `custom-pet-face-socks` (personalized pet-photo socks/PJ pants, print-on-demand)
- **Definition:** Socks (and later pajama pants) printed with the customer's own pet's face. **This is a customized product (POD), not a stock supplier item.** Niche: dog/cat parents. Gift occasions: Christmas, Valentine's ("from the dog"), memorial gifts.
- **Proposed target market:** US primary (Chewy/Etsy-style personalized gifting). UK/AU are hypotheses (Not verified).
- **Demand evidence:**
  - Tribe Socks has many personalized pet-face variants on Chewy (e.g., https://www.chewy.com/tribe-socks-personalized-holiday-pet/dp/341141). Reviews praise print quality and complain about thinness and small "one size".
  - HGTV personalized-pet gift roundup: https://www.hgtv.com/design/packages/shopping/weekly-finds/products-with-your-pets-face
  - AutoDS winning "Pet Paw Socks, cat print knee-high" `b9a92422c4a5dac9e8979882` (Amazon `B0HSCFZDT9`): added 2026-11-30, engagement 100. This is a cat-print sock, **not personalized**.
  - POD vendor marketing (promotional source): https://printify.com/knowledge-hub/how-to-get-custom-pet-pajamas/
  - Etsy best-seller status: **Not verified.**
- **Competitors found:** Tribe Socks (Chewy); Footcardigan https://www.footcardigan.com/en-ca/products/custom-dog-face-socks ; custom face-sock sellers on Shop app (https://shop.app/products/10295866163503/custom-facesocks).
- **Supplier:** **AutoDS POD supplier for single-unit custom socks: Not verified.** A POD app (Printify/Printful-type) would be needed, which may sit outside the AutoDS flow. Unit cost, lead time and shipping: Not verified.
- **Main risks:** Operational (photo upload, cropping QA, proofing). Customer-supplied photo rights. Print-on-fabric quality variance. AI content is hard: the printed pet face must stay consistent across scenes. A better content approach is real-product photos plus AI-animated backgrounds.

---

### P10 — `cervical-neck-pillow` (ergonomic contour sleep pillow; non-niche, evergreen)
- **Definition:** A dual-height cervical/contour memory-foam pillow with arm-support wings. A non-niche opportunity with strong TikTok velocity. Couples angle (optional): "his & hers pillow set", "stop stealing my pillow".
- **Proposed target market:** US (TT data). Evergreen, with post-holiday "new year, better sleep" timing (January).
- **Demand evidence:**
  - TT `cdbc92d5ef6ebfbf004fb471d81dc1a2` / `1732769268941165521` (UFIST-Dreamland 2-pack): **26,620 units 7d**, 35,548 units 30d, $25.99. New listing, so growth % is inflated.
  - TT `85738c022da9c1c6964bae1b7c76b94f` / `1730261669388521504` (DeepAir contour): 13,488 units 7d; 275,581 all-time; $49.97.
  - TT `15d218239d31eeb372756c7320744c94` (UFIST sweet dream 2-pack): 9,918 units 7d.
  - TT `1466132949aa9b95614d947ffb6e828a` (VIPfree): 6,078 units 7d.
  - TT `6b6d31406004f2eb224decbcc257c9fa` (Mellow Sleep CloudAlign): 4,562 units 7d.
  - Multiple sellers show sustained demand, not one viral video.
- **Competitors found:** UFIST, DeepAir, VIPfree, Mellow Sleep (all TikTok Shop).
- **AutoDS supplier candidates:**
  - AliExpress `1005008604804705` (`_id e45d7df59fed278d126a6290`): $17.12, free shipping, 12 days.
  - AliExpress `3256806902166441` (`_id 69b8257c9411c900011ed0f4`): $29.89–42.29, free shipping, 14 days.
  - Private supplier `8423113392320` (`_id 696490078a9f911e851e435d`): $33.37, US warehouse, 13–17 days.
- **Main risks:** **Health claims** ("neck pain relief") need FTC-safe wording. Crowded with funded brands at $26–50. Bulky. Comfort is subjective, so returns. Off the core niche: it is a test of non-niche demand only.

---

## 5. Cross-cutting notes for deep dives and QC
1. **Trial deadline:** AutoDS Product Finding Hub and Orders Processor trials end **2026-12-02 12:04 UTC**. Run any TikTok Analytics deep dives (overview/videos) before then.
2. **Store currency is SAR** while targeting US/USD. Flag this to the user.
3. **Higgsfield budget:** 56 credits per 8 s 720p Seedance 2.5 clip (estimate). The 1,010-credit balance does not sustain 4 videos/day for more than about 2–3 days. Content cost must go into unit economics.
4. **AI content difficulty (initial view):**
   - Easy to medium: fabric drape and plush texture (P01, P03, P04, P05, P07, P08, P10).
   - Medium to hard: P02 (sheer-illusion legs, skin-tone realism), P09 (printed pet faces must stay consistent), P06 (small jewellery, touch/hand interactions, light effects).
5. **Seasonality:** P01–P05 and P07–P08 peak Oct–Feb. For Valentine's 2027, CN-shipped items need store and content live by early January 2027. P10 and P09 are evergreen or multi-occasion.
6. **Not done this phase (for deep dive):** variation-level costs and shipping (`get_product_by_id`), `get_product_regions` for non-US markets, landed-cost and margin calculations, scoring, the full report template, sample orders.
