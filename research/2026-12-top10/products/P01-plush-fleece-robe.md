# P01 — plush-fleece-robe (His & Hers double-sided plush robe set)

- Phase: 2 (deep dive). Research date: 2026-12-01. Author: Product Research agent.
- Status: research recommendation for QC review. Not a final selection. Nothing was imported, published, purchased, sourced or generated. No AutoDS or Higgsfield credits were spent (Higgsfield calls were cost quotes only).
- Evidence tags: **[V-AutoDS]** = verified via AutoDS tool on 2026-12-01; **[V-Web]** = from a web search result snippet (page itself not opened unless stated); **[EST]** = my estimate or calculation; **[ASSUMPTION]** = input I assumed; **Not verified** = not confirmed in this task.
- Positioning rule applied: no brand-dupe framing. The premium robe brand that appears in competitor hashtags is NOT named in any proposed copy, hook, tag or listing. See Risks.

---

## 0. Access log (what worked, what did not)
| Source | Result |
|---|---|
| AutoDS `get_tiktok_product_details`, `get_tiktok_product_videos` (play_count and created_at sorts), `get_tiktok_product_overview` (2026-11-01 to 2026-12-01) | Worked. Pulled 2026-12-01 (after 14:55 UTC, since the newest video in the pull is timestamped 14:55 UTC). Trial expires 2026-12-02 12:04 UTC. |
| AutoDS `get_product_by_id`, `get_product_regions`, `search_products` | Worked. |
| AutoDS `get_tiktok_products` (Bedroom, Women > Clothing, Men > Hoodies) | Worked. No men's robe or couples robe listing appeared in the top results of these categories, so couples-specific TikTok Shop velocity is **Not verified**. |
| tiktok.com (incl. oEmbed `https://www.tiktok.com/oembed?url=...`) | **Failed: host does not resolve in this session.** I did not watch any video or read comments. |
| facebook.com/ads/library | **Failed: host does not resolve.** Paid-ad status of any competitor is **Not verified**. |
| us.theoodie.com, finnegan.com, patentlyo.com, thecomfy.com | Failed (host not resolvable). Prices from those sites are Not verified. |
| WebSearch | Worked (snippets only). |
| Higgsfield `estimate_video_cost`, `estimate_image_cost` | Worked (quotes only). |

---

## 1. Required product research report

**Product Name:** "Sunday Robes" — His & Hers double-sided plush/coral-fleece robe set (working name, not a brand registration).

**Product Description:** Two full-length, double-sided plush (coral fleece/flannel, 100% polyester) shawl-collar robes with tie belt and pockets, sold as a coordinated pair (same colour family, his and hers cuts). Optional single-robe SKU. Planned presentation: "matching set" content and gift messaging for Valentine's Day 2027. **A branded gift box is NOT available from the verified supplier** (see Supplier) — any gift-box claim requires a 3PL/custom packaging step that is out of scope for single-order dropshipping.

**Baseline Product:** The women's double-sided plush robe that is selling on US TikTok Shop (Siyue Clothing Store, TT id `c7a1f69e24f1cabf5009c85039271a89` / internal `1731748247366767371`) [V-AutoDS].

**Target Market:** United States (primary). Secondary hypothesis: United Kingdom — the same AliExpress supplier quotes **$5.53 shipping / 12 days to the UK** versus **$14.18 / 16 days to the US** [V-AutoDS `get_product_regions`, UK data updated 2026-11-03], which makes the UK unit economics markedly better. UK demand is Not verified.

**Target Niche:** Couples (dating, engaged, newlyweds, "first Valentine's together", "our first home"), cozy-at-home lifestyle, winter self-care.

**Ideal Customer:** US woman 22–40 buying a Valentine's gift that she also gets to use ("one for him, one for me"); secondary: partner buying a "couple's gift" for the household; newlywed/housewarming gift givers.

**Consumer Pain Point or Desire:** Cold mornings/evenings at home; desire for a "spa at home" feeling; desire for visible couple rituals ("matching" = belonging/identity); gift that feels luxurious at a mid-price.

**Emotional Buying Triggers:** Belonging/coupledom (matching), comfort/warmth, small-luxury self-reward, ritual ("slow Sunday"), humour (partner stealing the robe), gift reciprocity.

**Why People Would Buy It:** The single women's robe already sells at volume on TikTok Shop at ~$50 with strong ratings; creators' captions emphasise softness, flattering fit and "still cozy after washing" [V-AutoDS video captions]. The pair format gives a gift reason and a higher order value.

**Market Demand Evidence:** see Section 2. Headline: baseline listing sold **20,142 units (7d), 50,793 (30d), 80,329 (60d), 91,698 (90d), 169,246 all-time**, GMV 30d $2,608,234, rating 4.7 from 9,359 reviews, 5,519 related videos, 2,276 affiliates [V-AutoDS, 2026-12-01; AutoDS/TikTok Shop estimates, not audited]. Couples-specific demand: **Not verified**.

**Competitor Accounts and Links:** see Section 3.

**Recent Social Media Performance:** see Section 4 (videos from Nov 2025 to Dec 2026, top 12.9M views; no single-video dependence).

**Product Differentiation Opportunities:** (1) Pair bundle (his+hers) rather than women-only; (2) colour-coordinated pairs (e.g., Navy+Navy, Burgundy+Gray) rather than identical; (3) "couple ritual" storytelling (Sunday coffee, movie night) rather than "luxury dupe"; (4) optional personalisation later (embroidered initials) — **supplier customisation Not verified** (listing text says "Welcome for processing custom of sample", item specifics say "Cutomized" support — supplier claim only); (5) UK as a second market because of the lower shipping cost.

**Supplier Links and Product IDs:** see Section 6. Best verified: AliExpress `4001308819622` (AutoDS `_id 6197d6d8bd7cd6f7dfa3a157`), store "Shang Hai Oriental Retro Show Store", CN warehouse, 16 days, tracked SF eParcel [V-AutoDS]. AutoDS link: https://platform.autods.com/marketplace/all-products/6197d6d8bd7cd6f7dfa3a157

**Product Cost:** $21.26 per robe ("B" colourways: Navy, Burgundy, Gray, Orange, Purple, men's and women's) or $24.97 ("A" colourways: Blue, Camel, Black, Yellow, Purple) or $17.82 ("C" short gray) [V-AutoDS, variation level]. Pair (B): **$42.52**.

**Shipping Cost and Delivery Time:** $14.18 per robe to US, 16 days, SF eParcel, tracked [V-AutoDS]. Pair: **$28.36** assuming per-unit shipping (combined-shipping discount **Not verified**). Landed pair cost: **$70.88** [EST from V-AutoDS inputs]. US import duty/tariff treatment on CN parcels: **Not verified** (US de minimis has, to my understanding, been withdrawn for low-value imports during 2025; the listing is tagged "choice: yes", which may or may not mean duties are prepaid — must be checked before launch).

**Recommended Selling Price:** **$119 for the pair, free shipping** (single robe $64). Rationale in Section 7.

**Estimated Profit Per Order:** **$24.59 contribution (20.7%) at $119** after product, shipping, Shopify Payments fee, 8% refund allowance and amortised AI content; **$34.85 (29.3%) before content cost** [EST]. At $129: $33.50 (26.0%). Full calculation in Section 7.

**AI Content Compatibility:** Medium-good. Plush texture and drape render well; two consistent human characters plus belt-tying and fabric-pile close-ups are the hard parts. ~285 credits per usable 15–25 s video [EST]. Section 5.

**Potential Marketing Angles:** couple ritual ("our Sunday uniform"); thermostat wars truce; "the gift that's secretly for you too"; first-home cozy; long winter nights; self-care for two; "he said robes weren't his thing" conversion humour.

**Potential Hooks:** see Section 5.3 (5 original hooks).

**Creative Scalability:** High: many settings (kitchen coffee, balcony snow, movie night, post-shower, Sunday pancakes), two characters, 10+ colourways, humour/gift/self-care/ASMR texture angles.

**Market Saturation:** Women's single robe: high and rising competition on TikTok Shop (2,276 affiliates; 965 affiliates and 2,229 new videos in November 2026 alone [V-AutoDS overview]). His & hers pair: less contested on TikTok Shop in the data I could see, but present at retail (Walmart, Target, Bolland & Branch) [V-Web]. Couples-segment saturation on social: **Not verified**.

**Seasonal or Evergreen Potential:** Recurring seasonal (Oct–Feb peak) with gifting spikes (Christmas, Valentine's). Off-season demand: Not verified (no Google Trends access).

**Risks and Weaknesses:** Section 8. Top three: (1) supplier reliability (6 orders, 3.7 stars from 3 ratings), (2) 16-day CN shipping + per-unit shipping that eats ~40% of pair COGS and creates a two-size exchange problem, (3) brand-adjacency/IP in the baseline's social ecosystem (#barefootdreams tag used by the top creator) plus flammability compliance for raised-pile fabric.

**Unverified Information:** Section 9.

**Research Confidence:** **Medium.** Baseline demand is strongly evidenced (multi-month, multi-creator AutoDS data). Couples-pair demand, supplier quality, duties and gift packaging are not verified, and no video or comment was actually viewed.

**Product Score:** **68/100 — Weak candidate (60–69)**. Breakdown in Section 10.

**Final Recommendation:** **WATCH** — convert to a time-boxed **TEST** for Valentine's 2027 only if (a) a sample pair ordered by ~2026-12-08 passes quality/fit and a burn/flammability documentation check, and (b) a supplier with stronger review history or US stock is confirmed. Final selection belongs to QC and the user.

---

## 2. Demand evidence (TikTok Shop via AutoDS, pulled 2026-12-01)

### 2.1 Baseline listing — Siyue Clothing Store
| Field | Value [V-AutoDS] |
|---|---|
| Title | "[Black Friday]Women's Casual Long Sleeve Double-Sided Fleece Robe, Cozy Thick Full-Length Loungewear…" |
| Seller / location | Siyue Clothing Store / US; seller all-time units 181,403 |
| Price | $50.06 |
| Units 7d / 30d / 60d / 90d / all-time | 20,142 / 50,793 / 80,329 / 91,698 / 169,246 |
| GMV 7d / 30d / all-time | $1,008,309 / $2,608,234 / $8,943,718 |
| Growth 7d / 30d / 60d / 90d | +13.8% / +44.07% / +93.7% / +123.32% |
| Rank | top_sales 48; #4 in Bedroom |
| Rating / reviews | 4.7 / 9,359 |
| Related videos / affiliates (all time) | 5,519 / 2,276 |
| Commission rate | 8% |
| In stock | 11,295 |
| Listing created | 2025-11-10 |
| viral_score / product_score_norm | 27 / 55 |
| AutoDS link | https://platform.autods.com/marketplace/tiktok-analytics/c7a1f69e24f1cabf5009c85039271a89/1731748247366767371 |

### 2.2 Daily trend, November 2026 (`get_tiktok_product_overview`, 2026-11-01 → 2026-12-01)
- Total units in series: **48,390**; daily average **1,613**; GMV $2,454,601 [V-AutoDS].
- Daily units: Nov 2–9 range 370–1,471; Nov 11–16 range 858–2,107; Nov 18–25 range 1,393–3,468; Nov 26 3,619; Nov 27 4,346; **Nov 29 5,500** (Black Friday weekend); Nov 30 2,000.
- Zero-unit days on Nov 1, 10, 17, 28 sit between high days and are very likely refresh gaps (Phase 1 caveat), not real zero-sales days.
- In November alone: 2,229 related videos published by 965 affiliates [V-AutoDS].
- **Reading:** demand was rising through November (week-on-week increase), with a Black Friday spike. This is a seasonal peak; December–January direction is Not verified. 7-day units are ~40% of 30-day units, consistent with acceleration into the holiday peak.

### 2.3 Couples-specific demand
- No men's robe or couples robe listing appeared in the AutoDS TikTok top lists I queried (Bedroom; Women > Clothing $35–75; Men > Hoodies & Sweatshirt $30–90). **Not verified**.
- Retail evidence that the couples format exists (not demand volume): Walmart "His & Hers" embroidered robes listed at $59.99 (was $99.99); Target fleece "matching couple robe" (1 piece) $39.99 sale / $59.99 list; Bolland & Branch "His & Hers Plush Robe Bundle" $298 [V-Web snippets, dates not stated].

---

## 3. Competitor research

| # | Competitor | Link | Designs / variations | Price & offers | Audience / positioning | Performing now vs fading | Strengths | Weaknesses | Opportunity for us |
|---|---|---|---|---|---|---|---|---|---|
| C1 | **Siyue Clothing Store** (TikTok Shop) | AutoDS TT link above | Women's full-length double-sided plush robe; colour count Not verified | $50.06 (TT Shop, 2026-12-01) [V-AutoDS]; Black Friday tag in title | Women 20–40, "affordable luxury" robe, giftable | **Currently performing**: 7d 20,142 vs 30d 50,793; +44% 30d; Nov daily units rising to 5,500 on Nov 29 [V-AutoDS] | 9,359 reviews at 4.7; 2,276 affiliates; huge UGC library | Women-only; heavily affiliate-driven so price/commission-dependent; creator tags associate it with a premium brand (IP/dupe exposure) | Men's + pair bundle; couple storytelling; no dupe language |
| C2 | **Bolland & Branch** His & Hers Plush Robe Bundle | https://www.bollandbranch.com/products/his-hers-plush-robe-bundle_ | Pair bundle | $298 [V-Web snippet; date not stated] | Premium couples/wedding gift | Not verified (no performance data) | Premium brand trust; bundle already framed as his & hers | Price | Validates the "pair bundle" concept at the premium end; we sit at ~40% of that price |
| C3 | **Kaufman / Walmart sellers** His & Hers embroidered robes | https://www.walmart.com/ip/Kaufman-Mr-and-Mrs-Embroidered-White-Shawl-Collar-Robe-Black-MRS/125868353 ; https://www.walmart.com/ip/236631932 | Cotton velour/waffle, monogram "Mr/Mrs", gift box (one listing) | $59.99, was $99.99 (one listing) [V-Web] | Wedding/anniversary gifting | Not verified | Monogram + gift box | Cotton terry/velour (less "plush" visual); a reviewer complained a "set" contained only one robe [V-Web] | Plush texture is more "scroll-stopping" on video; clear "2 robes in every set" messaging |
| C4 | **Target** fleece "matching couple robe" | https://www.target.com/p/-/A-1002930998 | Fleece robe sold per piece | $39.99 sale / $59.99 list [V-Web] | Mass retail | Not verified | Retail trust, low price | Sold as single pieces | Bundle convenience; content-led brand |
| C5 | **The Oodie** sherpa robe | https://us.theoodie.com/products/love-candy-sherpa-robe | Sherpa robe, prints | **Not verified** (site not reachable) | Wearable-blanket brand fans | Not verified | Brand awareness | Not verified | Do not copy prints/brand language |

Notes:
- Posting frequency and account growth of these brand accounts: **Not verified** (no TikTok/Instagram access).
- Buying-intent comments: **Not verified** (comments not accessible). Comment counts only are recorded in Section 4.

---

## 4. Creative and ad analysis (AutoDS video API; metadata only — no video was watched)

Source for every row: `get_tiktok_product_videos` for internal id `1731748247366767371`, pulled 2026-12-01. "Observed" = present in the API metadata (caption text, duration, metrics, date, creator nickname). "Inferred" = my reasoning; I did not see frames, audio, on-screen text or comments. `is_ai_generated` = false for all rows [V-AutoDS]. Paid/organic: the API carries no ad flag and the Meta Ad Library was unreachable, so **paid status is Not verified for every video**; all are treated as organic/affiliate content. Engagement is not sales.

### 4.1 Strongest videos (by views)
| # | Video (link) | Published | Duration | Views | Likes | Comments | ER | Caption (Observed) |
|---|---|---|---|---|---|---|---|---|
| S1 | https://www.tiktok.com/@sabinagilman1998/video/7602408810900163853 | 2026-02-04 | 47 s | 12,900,000 | 136,500 | 375 | 1.16% | "The cutest robe is back in stock!!!!! #plushrobe #[premium-robe-brand] #robe" (brand hashtag redacted here; it is the premium robe brand — IP flag) |
| S2 | https://www.tiktok.com/@tanamongeaulol/video/7668540120366140703 | 2026-07-31 | 109 s | 10,000,000 | 507,400 | 2,229 | 5.17% | "so concerned!!!!!!!!" (creator nickname "Tana Mongeau", a well-known personality) |
| S3 | https://www.tiktok.com/@sabinagilman1998/video/7585200610606058807 | 2026-01-09 | 24 s | 8,200,000 | 134,100 | 414 | 1.69% | "The robe passed the vibe check #robe #giftsforher #christmas" |
| S4 | https://www.tiktok.com/@emaniebony6/video/7597284102378671390 | 2026-01-29 | 68 s | 6,500,000 | 108,000 | 702 | 1.86% | "If you're still debating on getting this robe, just get it… still very cozy after washing it." |
| S5 | https://www.tiktok.com/@mial1cious/video/7570091977358740767 | 2025-11-11 | 39 s | 3,700,000 | 57,900 | 218 | 1.71% | "I have no idea how I found this for $50 when it's $100+ on Amazon!!! … so freaking soft and also so flattering… not many in stock" |

Other high-view rows recorded: @melleefrank 6.6M (2026-08-25, 10 s, ER 0.87%, "The softest robe you'll own"); @kellygracemae 4.8M (2026-03-16, 52 s, "this robe IS MY LIFE NOW"); @emaniebony6 4.53M (2026-09-25, 51 s); @creepyautumnn 4.0M (2026-08-08, 12 s, 930,300 likes, ER 23.5%, "i need to buy one asappppp"); @wifipayoutt 3.8M (2026-08-24, 7 s, "Post shower, getting ready, lounging"); @basicchicc 3.61M (2026-10-14, 11 s, empty caption); @leilasprivatestorie 3.42M (2026-10-19, 25 s, "i feel like a elegant baddie").

Per-creative breakdown (all Inferred unless noted):
- **S1** — Opening visual: Inferred try-on/reveal of robe. First 3 s / hook text: Not observable; caption hook "back in stock" (Observed) implies scarcity/restock framing. Bridge: Inferred try-on. Context: softness/fit. Payoff: Inferred "cute" full-length look. Music/edit/camera: Not observable. Why it may have worked (Inferred): scarcity + aesthetic + the creator's prior hit (S3) — her second success suggests account-level audience, not only product. Risk: premium-brand hashtag.
- **S2** — 109 s, celebrity creator, ER 5.17%. Caption does not mention the robe (Observed). Inferred: the robe may appear incidentally in personality-driven content; views are creator-driven, so this is **not** evidence of product-led virality. Separate product success from creator success.
- **S3** — 24 s, gift framing (#giftsforher #christmas, Observed). Inferred structure: gift/"vibe check" reveal → wear → reaction. Why it may have worked: holiday gifting intent in January carry-over; short, single-idea format.
- **S4** — 68 s testimonial; Observed claim "still very cozy after washing" — addresses the main objection for plush (pilling/matting after wash). Inferred: talking-head review with texture close-ups. Why: objection-handling builds purchase confidence; 702 comments (highest in this set apart from S2).
- **S5** — 39 s, price anchoring "$50 vs $100+ on Amazon" and scarcity (Observed). Inferred: haul/review. Why: value perception + urgency. We should not replicate the "same as expensive brand" framing.

### 4.2 Weaker videos
| # | Video | Published | Duration | Views | Likes | Comments | ER | Caption (Observed) | Why weaker (Inferred) |
|---|---|---|---|---|---|---|---|---|---|
| W1 | https://www.tiktok.com/@basicchicc/video/7695667390155083038 | 2026-10-14 | 11 s | 3,611,844 | 27,380 | 87 | 0.80% | (empty) | High reach, lowest like-rate among top rows; no caption/context — likely feed-pushed visual with little reason to engage. |
| W2 | https://www.tiktok.com/@melleefrank/video/7677296223920885006 | 2026-08-25 | 10 s | 6,600,000 | 50,300 | 131 | 0.87% | "The softest robe you'll own #TikTokShop #LuxuryRobe…" | Generic claim; short; low comment count suggests weak conversation. |
| W3 | https://www.tiktok.com/@kaseys.deals/video/7712686668620254478 | 2026-12-01 | 5 s | 25 | 0 | 0 | 0% | "cozy robe #discoveryourgift #tiktokshopcybermonday…" | Very short deal-account clip; **posted the same day as the pull, so performance is not yet measurable** — recorded as an early data point, not a verdict. |
| W4 | https://www.tiktok.com/@bellydtmw7p/video/7714243914928049438 | 2026-12-01 | 7 s | 0 | 0 | 0 | 0% | hashtags only, incl. the premium-brand tag | Same-day post; hashtag-only caption, brand-tag reliance. Not yet measurable. |

### 4.3 Strong vs weak — recurring patterns (Inferred from metadata)
1. Strong videos carry a **specific reason** in the caption (restock/scarcity, gift "vibe check", "still soft after washing", price anchor); weak ones are hashtag-only or generic ("softest robe").
2. Two durations work: **short single-idea clips (7–24 s)** and **longer testimonials (40–70 s)**; very short (5–7 s) deal clips without a story under-perform.
3. Repeat-hit creators (Sabina Gilman ×2, Emani Ebony ×2) indicate **account-level trust** matters; a new account will not inherit that.
4. Demand is **repeated across months** (Nov 2025, Jan, Feb, Mar, Jul, Aug, Sep, Oct 2026) and creators — not a one-video phenomenon.
5. **No couple/his-and-hers content appeared in the top 12** — this is both the gap (opportunity) and the unvalidated part (risk).

---

## 5. AI content compatibility (Higgsfield / Kie.ai)

### 5.1 Assessment
| Factor | Assessment |
|---|---|
| Consistency across scenes | Medium. Solid-colour plush robes are simple shapes; colour and collar shape must be locked with reference images of the actual sample. Shawl-collar edges and pocket placement may drift between clips (likely artifact). |
| Human-product interaction | Medium-hard. Tying the belt, hands sinking into pile, putting a robe on someone (fabric sliding over arms) are failure-prone (hand/finger artifacts, cloth clipping). Prefer: already wearing, walking, sitting, hugging. |
| Two characters | Harder than single-person content: identity consistency for both partners across 3–4 clips. Use a fixed character reference pair and keep shots mostly 1–2 people mid-shot. |
| Likely artifacts | Pile texture turning into fur/"melting"; belt knot morphing; extra hands during hugs; mug/coffee liquid physics; text on product (none — good). |
| Complexity | Medium. |
| UGC potential | High for real samples (texture ASMR, try-on). AI best for lifestyle B-roll (snowy window, couch scenes). Recommendation: hybrid — real phone footage of the sample for texture close-ups + AI lifestyle scenes. |
| Storytelling | Strong: couple rituals, humour, gift reveal. |
| Scalability / originality | High; many settings and dynamics; not dependent on copying competitor formats. |

### 5.2 Cost estimate [V-Higgsfield quotes 2026-12-01; rest EST/ASSUMPTION]
- `seedance_2_5`, 8 s, 9:16, 720p: **56 credits per generation** (quote ref quote:gFFAAYDWiOxk9yPM3nIggw) [V].
- `gpt_image_2_6` image, 9:16, medium, 1k: **1 credit** (quote ref quote:kSFzeFQLC-YDaiEy3wVe_g) [V].
- Per usable 15–25 s video [EST]: ~2.5 usable 8 s clips × ~2 generations each = 280 credits + ~5 reference/keyframe images = **~285 credits**.
- USD per credit: **[ASSUMPTION] $0.06** (Higgsfield top-up pricing was not opened in this task). → ~$17.10 per usable video.
- Test month for this product, 1 video/day: 30 × 285 = **8,550 credits ≈ $513** [EST]. Current balance 1,010 credits covers ~3–4 videos.
- Cheaper path: hybrid with real sample footage, 1 AI clip per video → ~117 credits (~$7) per video [EST].

### 5.3 Five original hooks (not copied from competitors; no brand references)
1. "We finally ended the thermostat war."
2. "He said robes 'aren't his thing.' Day three:"
3. "The Valentine's gift that's secretly for both of you."
4. "Our Sunday dress code is non-negotiable."
5. "I bought him his own so he'd stop stealing mine."

### 5.4 Three video concepts (Hook → Bridge → Context → Payoff), ~20 s each
**Concept A — "Thermostat truce" (humour, couples) ~20 s**
| Time | Shot | Purpose |
|---|---|---|
| 0–2 s | Close-up of a hand turning a thermostat up; a second hand turns it back down. On-screen: "We finally ended the thermostat war." | Hook |
| 2–5 s | Wide: partners in standoff in a cold living room, both in T-shirts, breath faintly visible (AI). | Bridge |
| 5–13 s | Cut: both now in coordinated plush robes (navy/burgundy), sitting on the couch; slow push-in on the pile texture; she pulls the collar up to her chin; he puts hands in the pockets. On-screen: "double-sided plush, full length, his + hers." | Context |
| 13–20 s | Thermostat close-up stays low; they clink mugs; text: "Peace treaty signed. Set of 2." | Payoff |

**Concept B — "Day three" conversion (identity flip) ~22 s**
| Time | Shot | Purpose |
|---|---|---|
| 0–3 s | Man holding robe at arm's length, sceptical face. Text: "He said robes 'aren't his thing.'" | Hook |
| 3–6 s | Title cards "Day 1 / Day 2 / Day 3" with quick cuts: robe draped on a chair, then on his shoulders, then he's wearing it making pancakes. | Bridge |
| 6–16 s | Real-sample B-roll: hand pressing into the fabric (real footage), full-length walk-by, collar fold; she enters wearing hers. | Context |
| 16–22 s | He refuses to take it off to answer the door (comic). Text: "His and hers. Because now he gets it." | Payoff |

**Concept C — "Gift for both of you" (Valentine's) ~18 s**
| Time | Shot | Purpose |
|---|---|---|
| 0–2 s | Two wrapped parcels on a bed labelled "his" and "hers". Text: "The Valentine's gift that's secretly for both of you." | Hook |
| 2–5 s | Hands untie ribbon (keep it simple: one pull — avoid complex hand work). | Bridge |
| 5–13 s | Both robes laid side by side, then worn; mirror shot together; soft window light, snow outside. | Context |
| 13–18 s | Couple on balcony with tea, foreheads together. Text: "Order by [cut-off date] for Valentine's." | Payoff (urgency) |
Note: do not show a branded gift box unless a packaging solution is actually sourced.

---

## 6. Supplier research (AutoDS, 2026-12-01)

### 6.1 Primary — AliExpress `4001308819622` (AutoDS `_id 6197d6d8bd7cd6f7dfa3a157`) [V-AutoDS]
- Title: "Autumn Winter Double-Sided Coral Fleece Men Long Robe Couple Kimono Bathrobe…"; store "Shang Hai Oriental Retro Show Store"; listing brand field "YZYOUTHZING".
- **Men's and women's versions in matching colours from the same listing** (e.g., "Navy Blue Men B"/"Navy Blue Women B") — this is what makes the pair bundle operable.
- Variations: colour groups A (Purple, Blue, Camel, Yellow, Black — $24.97), B (Navy Blue, Burgundy, Gray, Orange, Purple — $21.26), C (Gray Short — $17.82); sizes **M (150–165 cm, chest 108 cm, length 120 cm), XL (165–175 cm, chest 118 cm, length 130 cm), XXXL (175–185 cm, chest 128 cm, length 140 cm)**. In-stock ~497–500 per variation.
- Shipping US: $14.18, 16 days, SF eParcel, tracked. Warehouse: CN only.
- Material per item specifics: polyester flannel, "Thick" (gsm Not verified).
- Reliability signals: **rating 3.7 from 3 ratings; 6 orders**; listing created in AutoDS 2025-03-02; updated 2026-11-12. Return policy field: CN, return window 75 days, paid_by=1 (meaning of code Not verified). **Weak reliability evidence.**
- Other regions (`get_product_regions`): UK $5.53 shipping / 12 days (price $21.38–29.96); CA $13.82 / 16 days; FR $8.23 / 16 days; IT $7.82 / 19 days. Region data dated 2026-11-03 (older than the US data of 2026-11-12).
- MOQ: 1 (AliExpress single-unit) [V-AutoDS listing type]; customisation: supplier text claims "custom" and "processing custom of sample" — **Not verified**.

### 6.2 Alternative A — private supplier `15786001498184` (AutoDS `_id 6af036a4313d87438e74633e`), supplier name "Abderraouf Nouri" [V-AutoDS]
- "Winter Women's Thickened Coral Fleece… Mid-Length Plush Winter Nightgown"; flannel 301–350 gsm (supplier description); **women only, one colour (Off-white), mid-length** — does not cover the "his" half.
- $26.44 + $8.99 shipping, stated 4–6 days from "US" warehouse; sizes M/L/XL/2XL by weight (40–80 kg).
- White-label invoice allowed. Supplier policy: 7-day returns, not for orders under $25.
- **Red flags:** identical price, stock and 4–6-day time listed for US, CN, CA and UK warehouses; shipping entries show tracking_number 0; product description images hosted on 1688 (Chinese wholesale) CDN and states "special supply for cross-border export: No"; no rating or order history; created 2026-11-08. The same supplier account also lists branded goods from other companies (e.g., STANLEY tumbler, Hismile, Mellow Sleep pillow, HEYBO feeder) [V-AutoDS `get_similar_products`], which suggests a reseller rather than a manufacturer. **US-warehouse claim Not verified; treat as high risk.**

### 6.3 Alternative B — AliExpress `3256805962447153` (AutoDS `_id 993b37015b3396fcfa848a58`)
- Couple flannel robe, $21.98 + $16.20 shipping, CN, 21 days (Phase 1 listing-level data). Variation-level data **Not verified** in this phase.

### 6.4 Not recommended — Walmart `5172529585` (TMOYZQ, `_id 68daf994a86f580001406279`) and Target PAVILIA (`_id 69acc8f8dc82650001f4f739`)
- Retail arbitrage: branded packaging, retailer policies, no control. Listed for completeness only.

### 6.5 Customisation options
- Embroidered initials / custom labels / gift box: **Not verified** with any AutoDS supplier. Would require supplier messaging (AliExpress) or a POD/embroidery provider outside AutoDS.

---

## 7. Financials (USD) — store currency flag
**Flag: the Shopify store's default currency is SAR while the target market is US/USD (Phase 1, `list_stores_api`). Price display, payouts and FX conversion must be resolved before launch; MyFatoorah suitability for US buyers is Not verified.**

### 7.1 Price justification
- Single women's robe anchor on TikTok Shop: $50.06 [V-AutoDS]. Walmart his & hers cotton set $59.99 (was $99.99) [V-Web]; Target fleece couple robe $39.99–59.99 per piece [V-Web]; Bolland & Branch pair $298 [V-Web].
- $119 per pair = $59.50 per robe: ~19% above the TikTok single-robe anchor, justified by bundle convenience and matched men's version; still ~60% below the premium pair. Single robe at $64 to make the pair look like the better deal.

### 7.2 Unit economics — pair, "B" colourways (e.g., Navy M + Navy XL)
| Line | $119 price | $129 price | Source |
|---|---|---|---|
| Revenue | 119.00 | 129.00 | [EST] |
| Product cost (2 × $21.26) | 42.52 | 42.52 | [V-AutoDS] |
| Shipping (2 × $14.18, per-unit assumed) | 28.36 | 28.36 | [V-AutoDS]; combined-ship [ASSUMPTION] |
| Duties/tariffs | 0.00 (Not verified) | 0.00 | **Not verified — could be material** |
| Landed cost | 70.88 | 70.88 | [EST] |
| Shopify Payments 2.9% + $0.30 | 3.75 | 4.04 | [ASSUMPTION rate] |
| (Alt.) MyFatoorah ~2.5–3% | 2.98–3.57 | 3.23–3.87 | [ASSUMPTION] |
| Refund/return allowance 8% of revenue | 9.52 | 10.32 | [ASSUMPTION: two sizes per order; 16-day transit makes exchanges slow] |
| **Contribution before content** | **34.85 (29.3%)** | **43.76 (33.9%)** | [EST] |
| Amortised AI content ($513 test month / 50 orders) | 10.26 | 10.26 | [EST/ASSUMPTION] |
| **Contribution after content** | **24.59 (20.7%)** | **33.50 (26.0%)** | [EST] |
- "A" colourways (+$7.42 per pair): contribution after content at $119 = $17.17 (14.4%).
- Not included: Shopify apps beyond plan, chargebacks, customer-service time, FX loss on SAR store, any paid ads.

### 7.3 Fixed test cost and break-even [EST/ASSUMPTION — itemised]
| Item | Cost |
|---|---|
| 1 sample pair (B), landed | $70.88 [V-AutoDS inputs] |
| AI content, 30 videos × 285 credits = 8,550 credits @ $0.06 | $513.00 [ASSUMPTION] |
| Shopify Basic, 1 month | $39.00 [ASSUMPTION, not verified] |
| AutoDS plan, 1 month | $26.90 [ASSUMPTION, not verified] |
| CapCut Pro, 1 month | $9.99 [ASSUMPTION, not verified] |
| **Total fixed test cost** | **$659.77** |
- Break-even orders (fixed ÷ contribution before content): **19 pairs at $119** (659.77 / 34.85 = 18.9); **16 pairs at $129** (659.77 / 43.76 = 15.1).
- Refund/return risk: high-ish. Two sizes per order; only three Asian-cut sizes (M/XL/XXXL) for heights 150–185 cm; US men above 185 cm or chest >128 cm are not covered; 16-day CN transit makes size exchanges slow and expensive (return shipping to CN likely uneconomic → refund-and-keep risk).

---

## 8. Competitive opportunity and risks

### 8.1 Opportunity
- Why potential: proven baseline with multi-month, multi-creator demand and November acceleration [V-AutoDS]; couples bundle doubles AOV; Valentine's gives a second gifting peak after Christmas.
- What competitors do well: texture/softness demonstration, restock/scarcity, gift framing, post-wash durability testimonials.
- What they do poorly / gaps: women-only on TikTok Shop; heavy reliance on brand-dupe language; no couple storytelling in the top videos.
- Differentiation: pair bundle + couple-ritual content + colour coordination; later personalisation if a supplier is verified.
- Saturation: women's single robe saturated (2,276 affiliates); couples segment less visible (Not verified).
- Demand trend: **growing** into the holiday peak (Nov daily units rising; +44% 30d) [V-AutoDS]; post-holiday direction Not verified.
- Seasonality: recurring seasonal (Oct–Feb). Brand path: "couple's cozy home" lifestyle brand (robes → matching loungewear → slippers), but only after supplier quality is proven.

### 8.2 Risks
1. **IP / brand adjacency:** the top video (12.9M) and same-day affiliate posts use the premium robe brand's hashtag. Using that name or "dupe" framing in titles, tags, hooks or ads risks trademark complaints and platform takedowns. Rule: no brand names, no "dupe/same as" claims, no copying its colour names or packaging. Also avoid any franchise/character prints.
2. **Flammability (safety/legal):** adult robes fall under the US general clothing-textile flammability standard (16 CFR 1610, raised-fibre surfaces need testing). CPSC has recalled adult robes for failing the clothing-textile standard (e.g., RH "Turkish" robes, 2019) [V-Web: https://cpsc.gov/Recalls/2019/RH-Recalls-Turkish-Robes-Due-to-Violation-of-Federal-Flammability-Standard]. Children's robes are a separate, stricter sleepwear standard — **do not offer kids' sizes** (many CPSC children's robe recalls, e.g., https://www.cpsc.gov/Recalls/2026/Bellabu-Bear-Recalls-Childrens-Robes-Due-to-Burn-Hazard-Violates-Mandatory-Standards-for-Childrens-Sleepwear). Supplier test report: **Not verified**. Also US labelling (fibre content, country of origin, care) is required — supplier labels Not verified.
3. **Supplier reliability:** 6 orders and 3 ratings (3.7) on the primary listing; the US-warehouse alternative shows reseller red flags.
4. **Shipping vs season:** CN 16 days + ~3–5 days processing. **Christmas 2026 is missed** (store not yet built; orders after ~Dec 3 arrive after Dec 25). **Valentine's 2027:** content and store live by ~2027-01-05; customer order cut-off ~2027-01-22 to 01-25 for CN shipping (must be stated on site).
5. **Sizing/returns:** two sizes per order, limited size range, slow exchanges.
6. **Tariffs/duties:** CN-origin parcels may incur US duties; not quantified. Could erase margin.
7. **Platform policy:** TikTok/Meta penalise misleading "dupe" claims and unverifiable "luxury" claims; avoid "hotel-grade"/"luxury brand quality" claims.
8. **Content credits:** 1,010-credit balance covers ~3–4 videos at the base workflow.

---

## 9. Unverified items and access limits
- Couples/his-and-hers robe demand volume on TikTok Shop, Etsy, Amazon: Not verified.
- Paid-ad status of any competitor (Meta Ad Library unreachable; TikTok API has no ad flag): Not verified.
- Video content (frames, hook text, audio, comments, buying-intent comments): Not verified — metadata only.
- The Oodie robe price; competitor posting frequency and follower growth: Not verified.
- Supplier fabric weight, flammability test reports, labels, packaging, combined shipping, duties: Not verified.
- Higgsfield USD per credit: assumption ($0.06).
- Shopify, AutoDS, CapCut subscription prices: assumptions.
- MyFatoorah fees and US-card acceptance: assumption.
- Google Trends: not accessible (Phase 1).

---

## 10. Product score (100-point system)
| Criterion | Max | Score | Justification |
|---|---|---|---|
| Market demand | 15 | 13 | 50,793 units/30d on one US listing, rising in Nov; repeated across months [V-AutoDS]; couples-specific demand unverified. |
| Passionate niche compatibility | 10 | 7 | Couples gifting fits Valentine's; "matching" identity is strong, but robes are less identity-laden than niche merch. |
| Organic viral potential | 15 | 12 | 5,519 related videos, many 3–13M-view posts by different creators; strong texture/gift hooks; some views are creator-driven (S2). |
| AI content compatibility | 15 | 11 | Simple shapes and texture; two consistent characters and belt/hand interactions raise artifact risk. |
| Profitability | 15 | 8 | 20.7% contribution after content at $119; per-unit CN shipping = 40% of landed cost; duties unknown. |
| Supplier & fulfilment reliability | 10 | 4 | Matched men/women SKUs exist, tracked shipping; but 6 orders, 3.7★ (3), 16 days, no verified US stock. |
| Competitive opportunity | 10 | 6 | Women's robe crowded; pair/couples angle under-served in the TikTok data seen. |
| Creative scalability | 5 | 4 | Many settings and story angles. |
| Longevity & timing | 5 | 3 | Recurring seasonal; Christmas missed; Valentine's feasible with early-January launch. |
| **Total** | **100** | **68** | **Weak candidate (60–69).** |

Overrides: none critical yet, but flammability documentation and IP-safe copy are **launch blockers** if unmet.

**Final Recommendation: WATCH** (conditional TEST for Valentine's 2027 if a sample pair ordered by ~2026-12-08 passes quality, fit and labelling checks, and duties are confirmed). Subject to QC review and user authorisation.

---

## Sources
- AutoDS TikTok Analytics (pulled 2026-12-01): https://platform.autods.com/marketplace/tiktok-analytics/c7a1f69e24f1cabf5009c85039271a89/1731748247366767371
- AutoDS supplier pages: https://platform.autods.com/marketplace/all-products/6197d6d8bd7cd6f7dfa3a157 ; https://platform.autods.com/marketplace/all-products/6af036a4313d87438e74633e
- Bolland & Branch his & hers bundle: https://www.bollandbranch.com/products/his-hers-plush-robe-bundle_
- Walmart his & hers robes: https://www.walmart.com/ip/236631932 ; https://www.walmart.com/ip/Kaufman-Mr-and-Mrs-Embroidered-White-Shawl-Collar-Robe-Black-MRS/125868353 ; https://www.walmart.com/c/kp/couple-bathrobe
- Target couple robe: https://www.target.com/p/-/A-1002930998
- CPSC adult robe flammability recall (RH, 2019): https://cpsc.gov/Recalls/2019/RH-Recalls-Turkish-Robes-Due-to-Violation-of-Federal-Flammability-Standard
- CPSC children's robe recall (Bellabu Bear): https://www.cpsc.gov/Recalls/2026/Bellabu-Bear-Recalls-Childrens-Robes-Due-to-Burn-Hazard-Violates-Mandatory-Standards-for-Childrens-Sleepwear
- CPSC clothing recalls index: https://www.cpsc.gov/Recall-Products/Clothing
