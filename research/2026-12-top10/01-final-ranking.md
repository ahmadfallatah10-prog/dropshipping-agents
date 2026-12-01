# Phase 3: Final Ranking (Top 10, December 2026)

- Date: 2026-12-01
- Author: Product Research agent (Phase 3: final ranking)
- Inputs: `00-discovery-shortlist.md` and the ten Phase 2 deep dives in `products/` (P01–P10). The product files were not changed.
- Status: **these are research recommendations for independent QC review. They are not final selections.** Nothing was imported, published, purchased, sourced or generated. No AutoDS or Higgsfield credits were spent, and no paid or credit-spending tool was called in this phase.
- New external checks in this phase: three. Each one resolved a specific inconsistency between files (Section 2.6).
  1. One WebSearch on the status of the US de minimis exemption.
  2. One WebSearch on whether Shopify Payments is available in Saudi Arabia.
  3. One WebFetch of help.shopify.com. It **failed** (host not resolvable in this session). To verify that page directly, the user has to allow the host in the session network settings.
- Labels: **VERIFIED** = confirmed by a tool or source in Phase 1–3. **ASSUMPTION** = a placeholder the user must confirm. **ESTIMATE** = calculated from the stated inputs. **Not verified** = unknown.

---

## 1. Executive summary

**After harmonized scoring, no product reaches the 70+ band ("requires further validation").** The best is **P01 His & Hers plush robe set at 69/100**, which is still a "weak candidate" (60–69). Six products score 60–64 and four score below 60.

**What this means for the business:**
- There is **no evidence-backed product to launch with confidence for Valentine's 2027.** Every candidate has at least one unresolved blocker. Common ones are:
  - unproven suppliers (low order counts, or a reseller with red flags)
  - 13–17-day China shipping, with US import duty exposure that has not been quantified
  - no sample seen
  - flammability documentation not verified for raised-pile fabrics
  - demand evidence for the *differentiated* version (couples pair, shade range) that is inferred rather than measured
- The defensible move is a **small, gated validation test of one product**, not a launch. That means one sample order, go/no-go gates, and kill criteria. The aim is to buy information cheaply: sample quality, real transit time and duty, and whether a new account's organic content converts. Profit is not the expected outcome of this window.
- **The single product to test first is P01 (His & Hers plush robe set),** gated. P05 (couples pajamas) and P02 (fleece-lined tights) are the next two, but each has a blocker that P01 does not.
- **Christmas 2026 is missed for every product.** There is no store, no sample and no content, and China shipping takes 13–17 days.
- **Content capacity is a hard constraint.**
  - The real Higgsfield balance is 1,010 credits. At the common hybrid workflow that is about 6–8 usable videos.
  - The business target of 4 original videos/day needs about 14,000–21,000 credits/month (Section 2.3). At the credit prices modelled (all unverified) that is roughly $420–$1,660 per month.
  - Within the current balance, the test plan supports about 2 original videos/day, made by remixing a small AI B-roll library with real sample footage.
- **Fees are probably understated.** The fee basis the user specified (Shopify Payments 2.9% + $0.30) **may not be available to this store.** Shopify staff told Saudi merchants that Shopify Payments is not offered in Saudi Arabia (community forum; the official page could not be fetched). If so, the real processor is MyFatoorah or another gateway (rate and US-card acceptance Not verified), and a Shopify third-party transaction fee may apply. A sensitivity line is in Section 2.5.

Final ranking (details in Section 4):

| Rank | Product | Score | Recommendation |
|---|---|---|---|
| 1 | P01 His & Hers plush robe set | 69 | WATCH → **gated TEST #1** |
| 2 | P05 Couples matching pajamas | 64 | WATCH (backup) |
| 3 | P02 Fleece-lined skin-illusion tights | 63 | WATCH |
| 4 | P03 Sherpa wearable poncho | 61 | WATCH (fulfillment override) |
| 5 | P08 Men's fleece-lined pants | 61 | WATCH (cross-sell only) |
| 6 | P07 Cat-paw slippers | 60 | WATCH |
| 7 | P10 Cervical contour pillow | 64 | **SKIP** (critical override) |
| 8 | P04 Oversized blanket hoodie | 56 | SKIP |
| 9 | P09 Custom pet-face socks | 56 | SKIP (changed from WATCH) |
| 10 | P06 Long-distance touch bracelets | 50 | SKIP (critical override) |

Ranking rule: products are ordered by recommendation tier first (WATCH before SKIP), then by score. P10 scores 64 but sits below the WATCH items because a critical override (health claims, brand misfit) makes it SKIP.

---

## 2. Normalized economics (one common basis)

### 2.1 Common basis (all items are ASSUMPTIONS unless marked VERIFIED)

| Input | Common value | Note |
|---|---|---|
| Currency | USD | **The store default currency is SAR (VERIFIED Phase 1, `list_stores_api`).** The figures assume the store presents and charges USD to US buyers. FX conversion costs are excluded from the base case and flagged in 2.5. |
| Selling price | Each deep dive's recommended main SKU | Not re-optimized. A 2-pack is shown only where it is the main SKU (P01, P04, P05 pairs). |
| Product cost | Variation-level cost from the deep dive | VERIFIED via AutoDS (P09: search snippet only). Worst-case or modal variant as stated per product. |
| Shipping | Listed supplier shipping per unit | VERIFIED listing data. Combined-shipping discounts are **not** assumed. |
| Payment fee | **Shopify Payments 2.9% + $0.30** of price | User-specified basis. **Availability for this store is doubtful (2.5).** |
| Refund/return allowance | % of price, set by risk class (2.2) | ASSUMPTION |
| Packaging, gift inserts, FX fees | **Excluded** from the base case | P05's $2 insert and 1.5% FX were removed so all ten match. No supplier offers verified gift packaging. |
| Import duty | **$0 in base**, with a sensitivity line (2.5) | Not verified. |
| Higgsfield credit price | **$0.05/credit base. Sensitivity at $0.03 and $0.08.** | **Not verified.** No Higgsfield price page was opened in any phase. P01, P02, P04 and P08 had used $0.06; P03, P05, P06, P07, P09 and P10 had used $0.05. |
| Credits per usable video | Hybrid workflow (real sample footage + AI B-roll), by difficulty tier (2.3) | Based on VERIFIED quotes: `seedance_2_5` 8 s 9:16 = 56 credits; `gpt_image_2_6` image = 1 credit. |
| Monthly content budget per product | **30 usable videos/month** (1 per day for the product under test) | It does not cover the 4/day store target (see 2.3). |
| Orders for amortization | **50 orders/month** | A conservative assumption for a new account with no followers. It is the same for all ten products. Content per order = monthly content budget ÷ 50. |
| Tools (fixed) | Shopify Basic $39 + AutoDS $26.90 + CapCut Pro $9.99 = **$75.89/month** | All prices Not verified (taken from P01/P04). This is a store-level cost, charged in full to each product's test so products can be compared. |
| Fixed test cost | Samples + 1 month of content + 1 month of tools | The existing 1,010 Higgsfield credits are **not** deducted. They are treated as shared and sunk. |
| Break-even orders | Fixed test cost ÷ contribution **before** content, rounded up | Content is already inside the fixed cost, so it is not deducted twice. |

### 2.2 Refund/return allowance by risk class (justified)

| Class | Allowance | Products | Justification |
|---|---|---|---|
| One-size apparel | 6% | P03, P04 | No size exchanges. Quality and expectation complaints remain (P03's Amazon unit is not full sherpa; P04 specs are contradictory). |
| Personalized POD | 8% | P09 | Personalized items are usually non-returnable. The allowance covers misprints and "too thin" disputes. |
| Single sized item with chart | 10% | P07, P10 | P07: paired EU sizes, "Smaller Than Usual", no men's size above about US 10.5. P10: comfort is subjective and the item is bulky, so refunds happen without a return. |
| Two-size bundle | 10% | P01, P05 | Chance that at least one of two sized items is wrong ≈ 1 − 0.92² ≈ 15%. Most of these are fixed by refunding or reshipping one item (about half the order value), which comes to about 7.7%. Add about 2% for quality and transit issues, giving about 10%. P01 and P05 had both used 8%. Raised for consistency with the P08 compounding logic. |
| Size + shade risk | 12% | P02 | VERIFIED creator captions say to size up 1–2 sizes and warn about shade mismatch. |
| Electronics | 12% | P06 | Pairing and app failures; the generic has 3.1★. |
| Men's waist/inseam with Asian charts, gift buyers | 15% | P08 | Asian kg-band charts, and gift buyers often guess the size. |

### 2.3 Content cost tiers (hybrid workflow, per usable 15–25 s video)

Formula: 1 AI 8 s clip × attempts × 56 credits + 5 stills × 1 credit. Everything else is real sample footage edited in CapCut.

| Tier | Attempts | Credits/video | Products | Reason (from the deep-dive AI assessments) |
|---|---|---|---|---|
| Easy | 2 | 117 | P04, P08 | Opaque, solid, simple silhouettes. Few hand or texture issues. |
| Medium | 2.5 | 145 | P01, P03, P05, P07, P10 | Plush pile, two consistent characters, feet or cats, head-on-pillow contact. |
| Hard | 3 | 173 | P02, P06, P09 | Sheer fabric over skin tone, a tiny LED device with hands, a printed pet face that must stay identical. |

Monthly content (30 videos) and content per order (÷ 50 orders):

| Tier | Credits/month | $/month at $0.03 / **$0.05** / $0.08 | $/order at $0.03 / **$0.05** / $0.08 |
|---|---|---|---|
| Easy | 3,510 | 105.30 / **175.50** / 280.80 | 2.11 / **3.51** / 5.62 |
| Medium | 4,350 | 130.50 / **217.50** / 348.00 | 2.61 / **4.35** / 6.96 |
| Hard | 5,190 | 155.70 / **259.50** / 415.20 | 3.11 / **5.19** / 8.30 |

**Reality check against the real budget (VERIFIED balance 1,010 credits, plan "plus"):**
- 1,010 credits ≈ 8.6 easy, 7.0 medium or 5.8 hard usable hybrid videos.
- Store target of 4 original videos/day:
  - 120 videos/month ≈ 14,040 (easy) to 20,760 (hard) credits/month.
  - In dollars: $421–$623 at $0.03, $702–$1,038 at $0.05, $1,123–$1,661 at $0.08.
  - **The current balance covers about 2 days of that target.** This matches the Phase 1 finding.

### 2.4 Normalized economics table (base: Shopify Payments, $0.05/credit, 50 orders/month, no duty)

| # | Product (main SKU) | Price | Product cost (verified?) | Shipping (verified?) | Landed | Fees | Refund allow. | Contribution before content | Content/order | **Contribution after content** | Margin % (after) | Fixed test cost | Break-even orders |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P01 | His & Hers robe pair | 119.00 | 42.52 (VERIFIED) | 28.36 (VERIFIED listing, per unit) | 70.88 | 3.75 | 11.90 (10%) | 32.47 | 4.35 | **28.12** | 23.6% | 364.27 | 12 |
| P02 | Tights, single pair | 29.99 | 10.39 (VERIFIED, worst case) | 1.99 (VERIFIED) | 12.38 | 1.17 | 3.60 (12%) | 12.84 | 5.19 | **7.65** | 25.5% | 409.67 | 32 |
| P03 | Poncho (PAVILIA, Amazon) | 44.99 | 24.99 (VERIFIED, worst case) | 0.00 (VERIFIED) | 24.99 | 1.60 | 2.70 (6%) | 15.70 | 4.35 | **11.35** | 25.2% | 318.38 | 21 |
| P04 | Blanket hoodie pair (AliExpress 6.1) | 99.00 | 66.92 (VERIFIED) | 0.00 (VERIFIED) | 66.92 | 3.17 | 5.94 (6%) | 22.97 | 3.51 | **19.46** | 19.7% | 318.31 | 14 |
| P05 | Couples PJ bundle (private supplier) | 119.00 | 54.95 (VERIFIED listing) | 17.98 (VERIFIED listing; US origin **Not verified**) | 72.93 | 3.75 | 11.90 (10%) | 30.42 | 4.35 | **26.07** | 21.9% | 366.32 | 13 |
| P06 | Touch bracelets (EAOYAO resale) | 99.00 | 69.99 (VERIFIED) | 0.00 (VERIFIED) | 69.99 | 3.17 | 11.88 (12%) | 13.96 | 5.19 | **8.77** | 8.9% | 405.38 | 30 |
| P07 | Cat-paw slippers, single pair | 29.99 | 13.65 (VERIFIED, modal; worst 17.25) | 0.00 (VERIFIED) | 13.65 | 1.17 | 3.00 (10%) | 12.17 | 4.35 | **7.82** | 26.1% | 320.69 | 27 |
| P08 | Men's fleece jogger (Route A) | 34.99 | 14.89 (VERIFIED, worst case) | 0.00 (VERIFIED) | 14.89 | 1.31 | 5.25 (15%) | 13.54 | 3.51 | **10.03** | 28.7% | 281.17 | 21 |
| P09 | Pet-face socks, single pair (Printify) | 24.99 | 7.25 (**SNIPPET only**) | 4.79 (**SNIPPET only**) | 12.04 | 1.02 | 2.00 (8%) | 9.93 | 5.19 | **4.74** | 19.0% | 375.39 | 38 |
| P10 | Contour pillow, single | 39.99 | 14.68 (VERIFIED, worst case) | 0.00 (VERIFIED; "US" with 11 days, origin Not verified) | 14.68 | 1.46 | 4.00 (10%) | 19.85 | 4.35 | **15.50** | 38.8% | 322.75 | 17 |

**Arithmetic, per product, so QC can check it.** Fee = 0.029 × price + 0.30. Before content = price − landed − fee − refund. After content = before − content/order. Fixed = samples + content month + $75.89 tools. Break-even = fixed ÷ before content, rounded up.

- **P01:**
  - Landed: 2 × 21.26 + 2 × 14.18 = 70.88.
  - Fee: 0.029 × 119 + 0.30 = 3.75. Refund: 0.10 × 119 = 11.90.
  - Before content: 119 − 70.88 − 3.75 − 11.90 = **32.47**. After content: 32.47 − 4.35 = **28.12**. Margin: 28.12 / 119 = 23.6%.
  - Fixed: sample pair 70.88 + 217.50 + 75.89 = **364.27**. Break-even: 364.27 / 32.47 = 11.2, so **12**.
- **P02:**
  - Landed: 10.39 + 1.99 = 12.38.
  - Fee: 0.87 + 0.30 = 1.17. Refund: 0.12 × 29.99 = 3.60.
  - Before content: 29.99 − 12.38 − 1.17 − 3.60 = **12.84**. After content: 12.84 − 5.19 = **7.65**.
  - Fixed: samples 74.28 (4 shades + 2 extra sizes × 12.38; the "Abderraouf Nouri" sample from the deep dive is dropped, see 6.1) + 259.50 + 75.89 = **409.67**. Break-even: 31.9, so **32**.
- **P03:**
  - Landed: 24.99. Fee: 1.30 + 0.30 = 1.60. Refund: 0.06 × 44.99 = 2.70.
  - Before content: 44.99 − 24.99 − 1.60 − 2.70 = **15.70**. After content: 15.70 − 4.35 = **11.35**.
  - Fixed: 24.99 + 217.50 + 75.89 = **318.38**. Break-even: 20.3, so **21**.
- **P04:**
  - Landed: 33.37 + 33.55 = 66.92. Fee: 2.87 + 0.30 = 3.17. Refund: 0.06 × 99 = 5.94.
  - Before content: 99 − 66.92 − 3.17 − 5.94 = **22.97**. After content: 22.97 − 3.51 = **19.46**.
  - Fixed: 66.92 + 175.50 + 75.89 = **318.31**. Break-even: 13.9, so **14**.
- **P05:**
  - Landed: 27.33 + 27.62 + 2 × 8.99 = 72.93. Fee: 3.75. Refund: 11.90.
  - Before content: 119 − 72.93 − 3.75 − 11.90 = **30.42**. After content: 30.42 − 4.35 = **26.07**.
  - Fixed: one couple set 72.93 + 217.50 + 75.89 = **366.32**. Break-even: 12.04, so **13**.
- **P06:**
  - Landed: 69.99. Fee: 3.17. Refund: 0.12 × 99 = 11.88.
  - Before content: 99 − 69.99 − 3.17 − 11.88 = **13.96**. After content: 13.96 − 5.19 = **8.77**.
  - Fixed: 69.99 + 259.50 + 75.89 = **405.38**. Break-even: 29.04, so **30**.
- **P07:**
  - Landed: 13.65. Fee: 1.17. Refund: 0.10 × 29.99 = 3.00.
  - Before content: 29.99 − 13.65 − 1.17 − 3.00 = **12.17**. After content: 12.17 − 4.35 = **7.82**.
  - Fixed: 2 sample pairs 27.30 + 217.50 + 75.89 = **320.69**. Break-even: 26.4, so **27**.
  - Stress case with the worst variant ($17.25): before content = 8.57.
- **P08:**
  - Landed: 14.89. Fee: 1.01 + 0.30 = 1.31. Refund: 0.15 × 34.99 = 5.25.
  - Before content: 34.99 − 14.89 − 1.31 − 5.25 = **13.54**. After content: 13.54 − 3.51 = **10.03**.
  - Fixed: 2 sizes TFXS 29.78 + 175.50 + 75.89 = **281.17**. Break-even: 20.8, so **21**.
- **P09:**
  - Landed: 7.25 + 4.79 = 12.04. Fee: 0.72 + 0.30 = 1.02. Refund: 0.08 × 24.99 = 2.00.
  - Before content: 24.99 − 12.04 − 1.02 − 2.00 = **9.93**. After content: 9.93 − 5.19 = **4.74**.
  - Fixed: about 40 samples + 259.50 + 75.89 = **375.39**. The Printify personalizer is $0 per SNIPPET. Break-even: 37.8, so **38**.
- **P10:**
  - Landed: 14.68. Fee: 1.16 + 0.30 = 1.46. Refund: 0.10 × 39.99 = 4.00.
  - Before content: 39.99 − 14.68 − 1.46 − 4.00 = **19.85**. After content: 19.85 − 4.35 = **15.50**.
  - Fixed: 2 samples 29.36 + 217.50 + 75.89 = **322.75**. Break-even: 16.3, so **17**.

### 2.5 Sensitivities

**(a) Credit price: contribution after content, and break-even orders, at $0.03 / $0.05 / $0.08 per credit**

| # | After content $0.03 | After content $0.05 | After content $0.08 | Break-even $0.03 | Break-even $0.05 | Break-even $0.08 |
|---|---|---|---|---|---|---|
| P01 | 29.86 | 28.12 | 25.51 | 9 | 12 | 16 |
| P02 | 9.73 | 7.65 | 4.54 | 24 | 32 | 45 |
| P03 | 13.09 | 11.35 | 8.74 | 15 | 21 | 29 |
| P04 | 20.86 | 19.46 | 17.35 | 11 | 14 | 19 |
| P05 | 27.81 | 26.07 | 23.46 | 10 | 13 | 17 |
| P06 | 10.85 | 8.77 | 5.66 | 22 | 30 | 41 |
| P07 | 9.56 | 7.82 | 5.21 | 20 | 27 | 38 |
| P08 | 11.43 | 10.03 | 7.92 | 16 | 21 | 29 |
| P09 | 6.82 | 4.74 | 1.63 | 28 | 38 | 54 |
| P10 | 17.24 | 15.50 | 12.89 | 12 | 17 | 23 |

How these were calculated: break-even fixed costs = (samples + $75.89) + content month at that rate. For example, P01 at $0.03: (70.88 + 75.89 + 130.50) / 32.47 = 8.5, so 9.

**(b) US import duty (Not verified). Sensitivity at 15% and 30% of product cost, for products likely shipped from China.**

Status found in this phase (resolves inconsistent wording across P01, P02 and P05):
- The de minimis suspension that began 2025-08-29 is still in force. CBP made it **indefinite** in June 2026 for non-postal shipments, with a separate postal-mail timeline ([Federal Register 2026-12670](https://www.federalregister.gov/documents/2026/06/24/2026-12670/indefinite-suspension-of-the-de-minimis-exemption-for-merchandise-arriving-through-all-modes-other); [Federal Register 2026-12669 (mail)](https://www.federalregister.gov/documents/2026/06/24/2026-12669/indefinite-suspension-of-the-de-minimis-exemption-for-mail-shipments-and-new-postal-informal-entry); [KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/06/cbp-suspends-de-minimis-exemption.html)).
- Secondary sources say the Supreme Court struck down the IEEPA tariffs and that a February 2026 executive order kept the suspension anyway ([Thomson Reuters](https://www.thomsonreuters.com/en-us/help/onesource-global-trade/regulatory-insights/2026/february-25th/de-min-suspension-means-global-trade-prof.html); [ST&R](https://www.strtrade.com/trade-news-resources/str-trade-report/february/de-minimis-suspension-remains-in-place)).
- The statutory exemption is reported to end on 2027-07-01 under the July 2025 budget act (search summary).
- **The actual duty rate on Chinese apparel and footwear after the IEEPA ruling, and whether AliExpress "Choice" prices include duty, are Not verified.** The 15% and 30% lines are illustrative bounds, not rates. Carrier brokerage or per-parcel fees are also Not verified.

| # | Origin | Duty at 15% | After content (15%) | Duty at 30% | After content (30%) |
|---|---|---|---|---|---|
| P01 | CN | 6.38 | 21.74 | 12.76 | 15.36 |
| P02 | CN | 1.56 | 6.09 | 3.12 | 4.53 |
| P03 | US (Amazon) | 0 | 11.35 | 0 | 11.35 |
| P04 | CN | 10.04 | 9.42 | 20.08 | **−0.62** |
| P05 | "US" claimed; likely CN (1688 assets) | 8.24 | 17.83 | 16.49 | 9.58 |
| P06 | US (Amazon) | 0 | 8.77 | 0 | 8.77 |
| P07 | CN (footwear rates may differ) | 2.05 | 5.77 | 4.10 | 3.72 |
| P08 | CN | 2.23 | 7.80 | 4.47 | 5.56 |
| P09 | US POD (duty assumed inside the base cost) | 0 | 4.74 | 0 | 4.74 |
| P10 | "US" with 11 days; origin Not verified | 2.20 | 13.30 | 4.40 | 11.10 |

**(c) Payment basis (resolves an inconsistency).** All ten files modelled Shopify Payments. The project stack names MyFatoorah, and the store currency is SAR.
- A Shopify staff reply on the Community forum says Shopify Payments is not offered for Saudi Arabia ([Shopify Community](https://community.shopify.com/t/when-will-shopify-payments-be-available-in-saudi-arabia/202988)). Shopify's official [supported-countries page](https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries) could not be fetched (host blocked).
- The country where the business is registered is unknown to me.
- If Shopify Payments is unavailable, the fee is the MyFatoorah rate (about 2.5–3%, fixed fee and US-card support Not verified) **plus** a possible Shopify third-party-gateway transaction fee. One third-party blog cites 0.5–2% for that fee (Not verified).
- Illustrative extra cost at +2% of price: P01 / P05 −2.38, P04 / P06 −1.98, P10 −0.80, P08 −0.70, P02 / P07 −0.60, P03 −0.90, P09 −0.50 per order.
- Any SAR↔USD conversion spread is extra (Not verified).

### 2.6 Inconsistencies found across the files, and how they were resolved

| # | Inconsistency | Resolution |
|---|---|---|
| 1 | Credit price $0.06 (P01, P02, P04, P08) vs $0.05 (others) | One base of $0.05, with $0.03/$0.08 sensitivity. All flagged unverified. |
| 2 | Amortization over 50 orders (P01, P04) vs 100 orders (others), and different monthly budgets ($150–$513) | One basis: 30 hybrid videos/month by difficulty tier, spread over 50 orders. |
| 3 | Refund rates of 5–15% with no common logic (P01 and P05 used 8% for two-size bundles; P08 argued that bundles compound) | Risk classes in 2.2. Two-size bundles raised to 10%. |
| 4 | P05 included a $2 gift insert and 1.5% FX; others did not | Both removed from the base. FX is handled in 2.5(c). |
| 5 | P02 and P08 deducted "apps" per order and also included apps in fixed cost | Apps are now only in fixed cost. |
| 6 | De minimis wording varied ("withdrawn during 2025", "suspended 2025-08-29") | Checked in this phase: indefinite suspension; statutory end reported for 2027-07-01; duty rate still Not verified. |
| 7 | Shopify Payments assumed everywhere, while the stack uses MyFatoorah and SAR | Flagged with a sensitivity (2.5c). User must verify. |
| 8 | P05 uses the "Abderraouf Nouri" private supplier as its *primary*. P01, P02 and P04 rejected the same account as high risk (identical multi-warehouse data, `tracking_number 0`, 1688 images, branded goods from other companies) | Harmonized in scoring (P05 supplier 4 → 3). Its "US 4–6 days" claim is **not** used for any timeline here. |
| 9 | Valentine's order cut-offs differed (Jan 20, 22, 25, 28) | One rule: cut-off = Feb 14 − (listed transit + 5 days processing + 2 days buffer). For P01 (16 days) that is **2027-01-22**. |
| 10 | P01 all-time units: 169,167 (Phase 1) vs 169,246 (Phase 2) | Different pull times on the same day. Immaterial. |

---

## 3. Scoring re-check (harmonized 100-point rubric)

### 3.1 Calibration anchors applied to all ten

- **Market demand (15):**
  - 14–15: several sellers above about 10k units/7d (VERIFIED).
  - 12–13: one listing or segment with large verified velocity across several months.
  - 10–11: category proven by brands or press, with no direct velocity for our version.
  - 7–8: only small or adjacent measured data.
  - Seller presence or press alone scores below any measured data.
- **Organic viral potential (15):**
  - Scaled by verified views, number of creators and engagement rate for the *same* product.
  - Proxy or adjacent-only evidence is capped at 10.
  - Article-reported adjacent evidence only (no measured video): 8.
- **AI content compatibility (15):** technical feasibility only, tied to the credit tiers in 2.3. Easy = 12; medium = 10–11; hard = 6–8. Commercial claim limits are scored under viral or competitive instead.
- **Profitability (15):** based on normalized contribution after content (2.4).
  - ≥$25 and ≥20% margin: 10.
  - $15–25 and ≥35% margin: 10.
  - $10–15 and ≥25%: 8.
  - $7–10 and ≥25%: 7.
  - Margin 15–25% with under $20, or $4–7: 5–6.
  - Below 10% margin: 3 or less.
  - Minus 1 if the 30% duty line cuts contribution by more than 40% (maximum −1, because duty is unverified).
- **Supplier reliability (10):**
  - Suppliers with dozens of ratings and tracked shipping: 5.
  - Single-digit orders or ratings: 4.
  - Red-flag reseller or Amazon arbitrage as the primary route: 3.
  - No viable supplier: 2.
- Passionate niche, competitive opportunity, creative scalability and longevity were checked for "same evidence → same score".

### 3.2 Score changes (each one documented)

| Product | Criterion | Phase 2 | Phase 3 | Reason |
|---|---|---|---|---|
| P01 | Profitability | 8 | 9 | Highest normalized contribution ($28.12, 23.6%). Band 10, minus 1 for duty exposure (30% line −45%). |
| P02 | Profitability | 10 | 6 | On the common basis contribution is $7.65 (P02 had $8.84 over 100 orders). Band 7, minus 1 for duty (−41%). The old 10 was out of line with P01 and P03 (8) at higher dollar profit. |
| P02 | Supplier | 5 | 4 | The only shade supplier has null ratings and orders and 3–17 units per variant. That is weaker evidence than P01's (6 orders), which scored 4. |
| P03 | Market demand | 13 | 12 | One seller at 15.7k/30d. P01 has 50.8k/30d on one seller and scores 13, so P03 sits one below. |
| P03 | Viral potential | 13 | 11 | Top video 8.8M, then 0.9–2.4M, ER 0.5–1.1%. Clearly below P01 (12.9M, 10M, 8.2M, 6.6M; ER up to 5%; 12) and P02 (26M, 24M, 15M; 13). Set above P08 (ER 0.3–0.8%; 9). |
| P03 | Competitive | 6 | 5 | The only verified supplier unit *is* the competitor's product (PAVILIA), so there is no product-level differentiation. |
| P04 | Passionate niche | 6 | 7 | Same "couples pair" hypothesis as P01 (7), with the same level of validation. |
| P04 | Viral potential | 10 | 8 | Evidence is a proxy only (Comfrt hoodies, not blanket hoodies, ER 0.13–0.62%). Under the proxy cap it cannot outscore P08's direct data (9). |
| P04 | Profitability | 6 | 5 | $19.46 at 19.7% (band 6), minus 1 because the 30% duty line turns contribution negative. |
| P05 | Market demand | 11 | 10 | No couples-PJ sales data. The adjacent TikTok listing is fading. Same tier as P04 (brand/press proof only). |
| P05 | Viral potential | 11 | 10 | Adjacent-only evidence (gag pajama pants), so the proxy cap applies. |
| P05 | Profitability | 8 | 9 | $26.07 at 21.9% (band 10), minus 1 for duty (−63%). |
| P05 | Supplier | 4 | 3 | The primary is the red-flag "Abderraouf Nouri" reseller, which P01 and P04 rated high risk. The fallback CN listing has 1 order. |
| P05 | Longevity & timing | 4 | 3 | The 4 relied on unverified US-speed delivery. On verified CN timing it has the same profile as P01 (3). |
| P07 | Profitability | 9 | 6 | $7.82 after content (26.1%), band 7, minus 1 for duty (−52%). |
| P07 | Supplier | 6 | 5 | Shevalues has 18 orders and 2 ratings; Comwarm 43 orders and 35 ratings. That is no stronger than P08's TFXS (60 orders, 79 ratings), which scores 5. |
| P08 | Market demand | 11 | 12 | Several verified sellers (HOMUG 38k/30d, ZUY 19.5k, Veldtholos 15.4k, Eddie Bauer 11k). Evidence at least equal to P03 (12). |
| P08 | AI content | 11 | 12 | Easy tier, same as P04 (opaque solid fabric, a single character). |
| P08 | Profitability | 8 | 7 | $10.03 at 28.7% (band 8), minus 1 for duty (−45%). |
| P09 | Market demand | 9 | 7 | No measured sales or trend data at all. It must score below P07 (8), which has measured adjacent data. |
| P09 | Viral potential | 10 | 8 | Only an article-reported adjacent video (cat slippers). No measured sock video. |
| P09 | Profitability | 8 | 5 | $4.74 after content (19.0%). Costs are snippet-only. |
| P10 | AI content | 9 | 11 | The deep dive mixed commercial claim limits into the AI score. Technically it is medium tier (bedroom scenes, foam contact). The claim limit is already reflected in viral (11) and competitive (3). |
| P10 | Profitability | 9 | 10 | $15.50 at 38.8% (band 10). The 30% duty line cuts it by 28%, so no deduction. |

Unchanged:
- P06 (50) had no changes.
- All other criteria kept their Phase 2 scores.
- **Critical-issue overrides were kept:** P06 (FCC, battery, app, branded sourcing), P10 (health claims, brand misfit), P03 (no verified non-Amazon supplier), P04 (design-patent and trademark exposure, plus a negative duty case).

### 3.3 Harmonized scores

| Criterion (max) | P01 | P02 | P03 | P04 | P05 | P06 | P07 | P08 | P09 | P10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Market demand (15) | 13 | 14 | 12 | 10 | 10 | 10 | 8 | 12 | 7 | 14 |
| Passionate niche (10) | 7 | 7 | 5 | 7 | 8 | 9 | 9 | 6 | 9 | 3 |
| Organic viral (15) | 12 | 13 | 11 | 8 | 10 | 11 | 9 | 9 | 8 | 11 |
| AI content (15) | 11 | 8 | 11 | 12 | 11 | 6 | 10 | 12 | 7 | 11 |
| Profitability (15) | 9 | 6 | 8 | 5 | 9 | 3 | 6 | 7 | 5 | 10 |
| Supplier reliability (10) | 4 | 4 | 3 | 4 | 3 | 2 | 5 | 5 | 6 | 5 |
| Competitive opportunity (10) | 6 | 4 | 5 | 3 | 6 | 3 | 6 | 4 | 6 | 3 |
| Creative scalability (5) | 4 | 4 | 4 | 4 | 4 | 3 | 4 | 3 | 4 | 3 |
| Longevity & timing (5) | 3 | 3 | 2 | 3 | 3 | 3 | 3 | 3 | 4 | 4 |
| **Total** | **69** | **63** | **61** | **56** | **64** | **50** | **60** | **61** | **56** | **64** |
| Phase 2 total | 68 | 68 | 65 | 58 | 67 | 50 | 64 | 60 | 63 | 61 |
| Change | +1 | −5 | −4 | −2 | −3 | 0 | −4 | +1 | −7 | +3 |

Scores are research assessments, not forecasts. The spread between ranks 2 and 6 (60–64) is within the uncertainty of the inputs. **Treat P05, P02, P03, P08 and P07 as roughly equal, each separated mainly by its specific blocker.**

---

## 4. Comparison table

| Rank | Product | Target niche | Recommended target market | Market demand | Organic viral potential | AI content compatibility | Competition level | Est. profit/order after content (normalized, $0.05) | Supplier reliability | Research confidence | Score /100 | Recommendation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | P01 His & Hers plush robe set | Couples, cozy-at-home, Valentine's gifting | US. UK is a hypothesis (shipping $5.53 / 12 days vs US $14.18 / 16 days; UK demand Not verified) | 13/15: 50.8k units/30d on the baseline listing, rising through November | 12/15 | 11/15 (medium) | High for the women's single robe; the couples pair is less contested (Not verified) | $28.12 (23.6%); $15.36 at 30% duty | 4/10: 6 orders, 3.7★ (3), CN 16 days, tracked | Medium | **69** | WATCH → **gated TEST #1** |
| 2 | P05 Couples matching pajamas | Couples, "stay-in Valentine's" | US | 10/15: category press; no couples-PJ sales data | 10/15 (adjacent only) | 11/15 | High at the low end; moderate mid-market | $26.07 (21.9%); $9.58 at 30% duty | 3/10: red-flag reseller primary | Medium-Low | **64** | WATCH (backup to P01) |
| 3 | P02 Fleece-lined skin-illusion tights | Women wanting a bare-leg look in winter; shade inclusion | US | 14/15: four sellers at 11.5k–27k/7d | 13/15 | 8/15 (hard) | Very high (10.8k videos, 4.6k affiliates); shade angle already used | $7.65 (25.5%) | 4/10: thin stock, stops at 1XL, no ratings | Medium | **63** | WATCH |
| 4 | P03 Sherpa wearable poncho | "Cold girls", outdoor events | US | 12/15: one seller, 15.7k/30d, +130% | 11/15 | 11/15 | Medium | $11.35 (25.2%), Amazon-sourced | 3/10: Amazon arbitrage, product mismatch | Medium | **61** | WATCH (fulfillment override) |
| 5 | P08 Men's fleece-lined pants | Partners buying for "always cold" men; blue-collar | US (northern states) | 12/15: HOMUG 38k/30d plus others | 9/15 (ER 0.3–0.8%) | 12/15 (easy) | Medium-high | $10.03 (28.7%) | 5/10: 79 ratings, CN 14 days, style mismatch | Medium-Low | **61** | WATCH (cross-sell only) |
| 6 | P07 Cat-paw slippers | Cat owners | US | 8/15: indirect | 9/15 | 10/15 | Medium | $7.82 (26.1%) | 5/10: brand stores, 18–43 orders | Low-Medium | **60** | WATCH |
| 7 | P10 Cervical contour pillow | None (general sleepers) | US | 14/15 | 11/15 (best hooks need health claims) | 11/15 | Very high (funded incumbents) | $15.50 (38.8%) | 5/10: 3,000 orders but 3–6 units stock | Medium | **64** | **SKIP**: health-claim and brand-fit override |
| 8 | P04 Oversized blanket hoodie (pair) | Couples, long-distance | US | 10/15: brand-proven; no TikTok data for the format | 8/15 (proxy) | 12/15 | High, brand-dominated | $19.46 (19.7%); −$0.62 at 30% duty | 4/10 | Low-Medium | **56** | SKIP (IP exposure + economics) |
| 9 | P09 Custom pet-face socks | Pet parents | US | 7/15: no measured data | 8/15 | 7/15 (hard) | Medium-high at about $20 | $4.74 (19.0%), snippet costs | 6/10: POD, unverified pages | Low-Medium | **56** | SKIP (changed from WATCH) |
| 10 | P06 Long-distance touch bracelets | LDR and military couples | US | 10/15: brand-owned, off-peak | 11/15 | 6/15 | Brand-concentrated | $8.77 (8.9%) | 2/10: branded resale only | Medium | **50** | SKIP: FCC/battery/app override |

No product earns an unconditional TEST. "Gated TEST" means P01 moves to TEST only if Gates 0–2 in Section 5.3 pass, QC returns APPROVED, and the user authorizes it.

---

## 5. Top three and the product to test first

### 5.1 Why P01, P05 and P02 rank above the rest

**1. P01 His & Hers plush robe set (69)**
- **Strongest *directly verified* demand for the baseline item that we would actually sell.**
  - The Siyue robe sold 20,142 / 50,793 / 91,698 units over 7 / 30 / 90 days, at a 4.7★ rating from 9,359 reviews.
  - November daily units rose to 5,500 on 2026-11-29.
  - There are 1M+ view videos from many creators in at least 8 different months (VERIFIED AutoDS, 2026-12-01).
- **It is the only couples product whose men's and women's versions come from one listing in matching colours** (AliExpress `4001308819622`, "Navy Blue Men B" / "Navy Blue Women B"), with tracked shipping. P05's pairing depends on two item numbers from a red-flag reseller, and P04's pairing is limited to pink/black/red.
- **Highest normalized profit per order** ($28.12 after content). It is the only product that stays above $15/order in the 30% duty case.
- It is on-niche for all three parts of the brief: cozy wearable, winter, couples.
- Weaknesses it does not escape:
  - The supplier has 6 orders and 3 ratings.
  - CN shipping takes 16 days, which makes size exchanges slow.
  - Asian sizes M/XL/XXXL cover heights of 150–185 cm only.
  - Raised-pile flammability documentation (16 CFR 1610) is not verified.
  - The top competitor video uses a premium-brand hashtag (IP adjacency).
  - **Couples-pair demand itself is not verified.** No couples content appeared among the top 12 videos.

**2. P05 Couples matching pajamas (64)**
- Matching pajamas are the most culturally established couples ritual on the list (Glossy: about half a billion TikTok views for matching Christmas PJs in 2024). The "coordinated, not identical" positioning answers a real objection.
- Its economics are close to P01's ($26.07).
- **Why it is below P01:**
  - Its winter-weight pair comes only from the "Abderraouf Nouri" reseller (Section 6.1).
  - There is no couples-PJ sales or video data.
  - Its timeline depends on a US-warehouse claim that is not verified.
- It shares P01's content mechanics (two characters, couple humour), so content made for P01 transfers if P01 passes.

**3. P02 Fleece-lined skin-illusion tights (63)**
- It has the strongest demand and viral evidence on the list (14 and 13), from four sellers.
- **Why it is third, not first:**
  - Normalized profit is only $7.65.
  - It is the hardest product for AI content: skin-tone realism is the whole promise.
  - The shade-inclusive differentiator is already claimed by incumbents.
  - The only shade supplier stops at 1XL with 3–17 units per variant.
- It is a good product with weak business-opportunity fit for an AI-content, new-account model.

**Why the rest fall behind:**
- P03 has no viable own supplier (only Amazon arbitrage of the competitor's unit).
- P08 is off-core for the niche and has low engagement.
- P07 has thin demand proof and a $10–19 price anchor.
- P10, P04 and P06 carry critical overrides.
- P09 has no measured demand, snippet-only costs and the lowest unit profit.

### 5.2 Single product to test first: **P01 His & Hers plush robe set**, gated

**Bundling decision:** **no bundle in the first test.**
- P09 would add a second fulfillment system (POD outside AutoDS), costs that are only verified from snippets, and a hard AI-content tier.
- P08 is men's workwear. The P08 file itself rejects it as a couples bundle (≈25% compounded return risk) and supports only a post-purchase cross-sell.
- P07 and P05 add a second unproven supplier.
- If P01 passes its gates, a later cross-sell test (P05 pajamas, or P07 Comwarm slippers in his and hers sizes) can reuse the couple characters and content assets. The files support this only as a hypothesis.

### 5.3 Gated test plan (each step needs QC review, and every purchase or spend needs the user's explicit authorization)

**Timeline: Valentine's Day 2027 is Sunday 2027-02-14.**

| Date | Step | Gate / owner |
|---|---|---|
| 2026-12-02 12:04 UTC | AutoDS Product Finding Hub and Orders Processor trials expire. TikTok Analytics re-checks after that need the add-on (cost Not verified). | User decision |
| 2026-12-02 → 12-03 | QC review of this ranking. **Gate 0 (authorizations):** sample order; supplier messaging; currency/payment resolution plan; credit use. | QC + user |
| **2026-12-04 (Fri)** | Order sample pair (requires authorization): AliExpress `4001308819622`, 1 × "Navy Blue Men B" XL + 1 × "Navy Blue Women B" M at $21.26 each + $14.18 shipping each = **$70.88 listed**. Optional: + 1 × men's XXXL ($35.44) to check the top of the size range. Record any duty or brokerage charged on arrival. This is the first real duty data point. | User authorization |
| 2026-12-04 | Message the supplier (requires authorization). Ask for: fabric gsm and fibre content; a 16 CFR 1610 test report or GCC; sewn-in fibre, origin and care labels; combined shipping for 2 units; men's sizes above XXXL; colour consistency between men's and women's lots. | User authorization |
| 2026-12-04 → 12-31 | Prepare with no product claims: hooks and storyboards (P01 file Section 5.3–5.4) to QC. US size chart in inches and lb. Site copy without "dupe", brand or "luxury hotel" claims. Store currency and payment setup (Gate 2 items). | Research + QC |
| ~2026-12-23 → 12-31 | Expected sample arrival: 16 days listed + 3–5 days processing, plus holiday buffer. | — |
| **2027-01-02 (Sat)** | **Gate 1: sample go/no-go.** If the sample has not arrived by this date, **cancel the Valentine's test** (no launch without a sample). | QC + user |
| 2027-01-02 → 01-04 | Wash test, measurements, real footage shoot, AI B-roll generation (credits only after authorization). | User + research |
| **2027-01-04 (Mon)** | **Gate 2: business readiness.** USD presentment on the SAR store; a payment processor that accepts US cards, confirmed by a test transaction; shipping policy stating 16–21 days; refund policy; cut-off date published. | QC + user |
| **2027-01-05 (Tue)** | Launch, if Gates 1–2 pass, QC returns APPROVED, and the user gives business authorization. | User |
| 2027-01-12 (Tue) | **Checkpoint A** (leading indicators). | QC |
| **2027-01-22 (Fri)** | **Valentine's order cut-off** (Feb 14 − 16 transit − 5 processing − 2 buffer). After this, either pause or sell as "cozy winter" with honest delivery dates. | — |
| 2027-01-23 | **Checkpoint B** (orders vs break-even). | QC + user |
| 2027-02-21 | Delivery audit: did every order placed by Jan 22 arrive by Feb 14? | QC |
| 2027-03-07 | Final review including refunds and complaints: scale for Oct 2027, iterate, or kill. | QC + user |

**Gate 1 go/no-go criteria (sample).** All must pass:
1. Arrived within 25 days of order, with tracking that worked end to end.
2. Double-sided plush with full length, within ±3 cm of the chart (120 / 130 / 140 cm). Chest measurement matches the chart.
3. Men's and women's pieces in the same colourway match in daylight.
4. After one wash at the stated care: no matting, heavy shedding or seam failure, and no strong chemical odour.
5. Fibre content, origin and care labels are present, or there is a feasible plan to add compliant labelling.
6. **Flammability:** either the supplier provides a 16 CFR 1610 test report or GCC, or the user authorizes a third-party lab test (cost Not verified). If neither, **no-go** (P01 file, Risk 2).
7. Duty and fees charged on the sample are recorded, and contribution is recomputed. **No-go if contribution after content falls below $15/order.**

**Content plan within the real Higgsfield budget (1,010 credits; spending them needs authorization):**
- **AI B-roll library:** 15 `seedance_2_5` 8 s generations × 56 = 840 credits, which should give about 7–8 usable clips at 2 attempts each.
  - Use: lifestyle scenes such as a cold living room, thermostat, snowy window, couch, balcony with tea, and a couple already *wearing* robes.
  - Avoid: belt-tying, hands sinking into the pile and hugs (high artifact risk, per the P01 file Section 5.1). Those moments are filmed for real.
  - Generate only after the sample arrives, using sample photos as the reference so the colour and collar are not misrepresented.
- **Stills:** 60 `gpt_image_2_6` images × 1 = 60 credits, for keyframes and thumbnails.
- **Reserve:** about 110 credits for regenerations. **Total: 1,010.**
- **Output:** about **2 original videos/day from 2027-01-05 to 01-22 (≈36 videos).** Each combines real sample footage (texture, try-on, wash test, unboxing) with 0–1 AI clips and a CapCut hook, text and voiceover, using the five hooks and three concepts in the P01 file. Each AI clip is reused in at most about 4–5 edits with different hooks, to limit repetitive-content risk.
- **4 originals/day is not achievable within 1,010 credits.** Reaching it for the 18-day window needs about 72 videos × 117–145 credits ≈ 8,400–10,400 credits: roughly an extra 7,400–9,400 credits, or about $220–$750 depending on the unverified credit price. That is a user decision. Alternatively, raise the share of real-footage-only videos.
- Real footage needs people on camera: the user and partner, or a paid creator (cost Not verified). AI-generated people must not be presented as real customers.

**Leading indicators at Checkpoint A (2027-01-12).** These are proposed thresholds for QC and the user to adjust; they are assumptions, not benchmarks.
- **Go:** at least 14 original videos posted, at least one video above 5,000 views, at least 150 store sessions from social, and at least 3 add-to-carts.
- **Stop:** fewer than 50 sessions and 0 add-to-carts. In that case, stop buying credits for P01 and post only zero-credit content until the cut-off.

**Kill criteria:**
- Any failed Gate 1 item, or the sample not received by 2027-01-02.
- Checkpoint B (2027-01-23):
  - **fewer than 5 orders** → kill P01 for this season and re-evaluate for October 2027.
  - 5–11 orders → continue as "cozy winter" only if the refund and complaint rate stays below 10%.
  - 12 or more orders (break-even at $0.05) → candidate to scale for the October 2027 season.
- **Immediate stop:** any burn or ignition complaint; more than 15% of orders raising a size issue; more than 20% of Valentine's orders delivered after Feb 14; or a trademark/IP complaint from the premium robe brand.

**Test cost summary (P01):**

| Item | Cost |
|---|---|
| Sample pair | $70.88 listed (optional XXXL +$35.44) |
| Duty and fees on the sample | Not verified |
| Flammability lab test, if needed | Not verified |
| Higgsfield | 1,010 credits already held; top-up optional |
| Tools for 1 month | $75.89 (ASSUMPTION) |
| **Minimum cash outlay before launch** | **≈ $147 plus any lab test and duty** |

---

## 6. Cross-cutting risks and blockers

1. **"Abderraouf Nouri" private-supplier red flags.** This account appears in P01 (alt), P02 (alt), P04 (alt) and **P05 (primary)**. The red flags:
   - identical price, stock and 4–6-day shipping across US, CN, CA and UK "warehouses"
   - `tracking_number 0`
   - 1688-hosted description images, with "special supply for cross-border export: No"
   - new listings with no ratings
   - the same account lists branded goods of other companies (STANLEY, Hismile, Mellow Sleep, HEYBO)

   **Recommendation:** do not use it as a primary supplier for any test unless a tracked sample proves US dispatch and the user accepts the brand-authenticity risk. Similar "US warehouse but 11–15 days" inconsistencies appear in P07 (EVA clog), P08 (ANIMAL GAME), P10 (both US options) and P03's Zeeba listing.
2. **Flammability (16 CFR 1610).** All raised-pile fleece and sherpa garments (P01, P02, P03, P04, P05, P08) need documentation. No supplier test report has been seen. **Never offer children's sizes** (children's sleepwear rules are stricter). Fibre, origin and care labelling is also unverified for every supplier.
3. **US import duty.** The de minimis exemption is indefinitely suspended (Section 2.5b), and the IEEPA tariff basis was reportedly struck down. The duty rate on CN apparel and footwear and AliExpress Choice duty handling are **Not verified**. At a 30% illustrative duty, P04 goes negative and P01, P05, P07 and P08 lose 40–63% of contribution. The first sample import should be used to measure it.
4. **SAR store currency.** The store is SAR (VERIFIED) while the target is US/USD. Price display, payouts, conversion spread and customer trust must be resolved before launch (Gate 2).
5. **Payment processing / MyFatoorah.**
   - US-card acceptance, fees and settlement for a US-targeted store are **Not verified**.
   - Shopify Payments is reportedly unavailable in Saudi Arabia (forum source).
   - If a third-party gateway is used, a Shopify transaction fee may apply (Not verified).
   - The economics use Shopify Payments as instructed; the real fee may be about 2% of price higher.
6. **Content budget vs 4 videos/day.** 1,010 credits ≈ 6–8 hybrid videos. The 4/day target needs about 14,000–21,000 credits/month (Section 2.3). The current budget supports about 2/day for one product with heavy reuse of real footage.
7. **Christmas 2026 is missed for every product** (no store, samples or content; 13–17-day CN shipping). The only US-speed options are Amazon arbitrage (P03, P06) or an unproven "US warehouse" (P05), and none is recommended.
8. **Access limitations** (all phases):
   - www.tiktok.com (including oEmbed), the Facebook/Meta Ad Library, trends.google.com and Instagram/Pinterest were unreachable or not accessed.
   - Also unreachable: brand sites (thecomfy.com, us.theoodie.com, totwoo.com, printify.com, printful.com, catcurio.com and others) and help.shopify.com (this phase).
   - **No video was watched and no comment text was read.** Every creative breakdown is from AutoDS API metadata (captions, durations, metrics, dates).
   - No Google Trends data exists, so every seasonality statement is reasoning, not data.
9. **Paid vs organic is unverified.** Only a few videos disclose "#ad" or "#sponsored" (P08 @twinn._1, P06 @raes4ngel). Every other high-view video may be paid, Spark-boosted or affiliate-driven. Several patterns suggest non-organic distribution: high reach with very low engagement (P02 W1, P04 W1, P10 UFIST with 0 comments on 1.36M views). **All competitor results came from accounts with existing audiences, affiliates or TikTok Shop placement. A new organic account will not inherit them.**
10. **TikTok Shop vs Shopify leakage.** Viewers of our content can buy similar items inside TikTok Shop at $20–50 with US shipping. Off-platform conversion from TikTok organic is weaker than from Instagram or Facebook. This is Not verified for our account.
11. **Data quality.**
    - AutoDS TikTok units and GMV are estimates.
    - Zero days between high days are likely refresh gaps.
    - Some series are artifacts: P06's 7,516 units on one day; P08 HOMUG-Tactical's 4,329 units on one day.
12. **IP.** Do not use brand names or "dupe" framing: the premium robe brand, Comfy/Oodie, PAVILIA, HOMUG, SWEET MAYHEM "Magic Skin"/"Original", Melanin Fleece Tights, TOTWOO/Bond Touch, Mellow Sleep. P04 has documented design-patent and Schedule-A litigation in its category.
13. **Single-test risk.** One sample, one account and one 18-day window cannot separate "bad product" from "new account with no distribution". Kill decisions at Checkpoint B are therefore about *this season's* opportunity, not a permanent verdict on the concept.

---

## 7. What the user must authorize or verify next

**Authorizations needed (nothing below has been done):**
1. P01 sample order on AliExpress `4001308819622` (1 men's XL + 1 women's M, Navy B, $70.88 listed; optional men's XXXL +$35.44). Order by **2026-12-04**.
2. Messaging the supplier (questions in 5.3) and accepting any lab-test cost for 16 CFR 1610 if the supplier cannot document compliance.
3. Spending the existing 1,010 Higgsfield credits on the P01 B-roll library (only after the sample arrives). Optionally, a credit top-up to reach 4 videos/day.
4. Whether to retain the AutoDS Product Finding Hub add-on after the 2026-12-02 trial expiry (needed for any later TikTok Analytics re-check; cost Not verified).
5. Optional: a parallel P05 sample ($72.93 listed) as a backup. **Not recommended** because of the reseller red flags.
6. Final go-live of P01 after Gates 1–2 pass and QC approves.

**Verifications needed:**
1. Store currency (SAR → USD presentment or change) and Shopify plan price.
2. Whether Shopify Payments is available to this business, or the MyFatoorah rate, fixed fee, US-card acceptance and settlement, plus any Shopify third-party transaction fee. Allow help.shopify.com in the session network settings if the agent should check it.
3. Higgsfield USD price per credit on the current "plus" plan or top-up packs.
4. AutoDS and CapCut Pro subscription prices.
5. US duty rate for CN-origin polyester robes (and for the other CN products), and whether AliExpress Choice collects duty.
6. Real transit time and tracking on the sample, and any fees charged at delivery.
7. Who appears on camera for real footage (user/partner or paid creator), and that creator's cost.
8. Domain allowances if deeper verification is wanted: www.tiktok.com, facebook.com/ads/library, trends.google.com, printify.com, printful.com.

---

## 8. Index of product files

| # | File | Phase 2 score → Phase 3 | Recommendation |
|---|---|---|---|
| P01 | [products/P01-plush-fleece-robe.md](products/P01-plush-fleece-robe.md) | 68 → 69 | WATCH → gated TEST #1 |
| P02 | [products/P02-fleece-lined-tights.md](products/P02-fleece-lined-tights.md) | 68 → 63 | WATCH |
| P03 | [products/P03-sherpa-wearable-poncho.md](products/P03-sherpa-wearable-poncho.md) | 65 → 61 | WATCH (override) |
| P04 | [products/P04-oversized-blanket-hoodie.md](products/P04-oversized-blanket-hoodie.md) | 58 → 56 | SKIP |
| P05 | [products/P05-couples-matching-pajamas.md](products/P05-couples-matching-pajamas.md) | 67 → 64 | WATCH (backup) |
| P06 | [products/P06-long-distance-touch-bracelets.md](products/P06-long-distance-touch-bracelets.md) | 50 → 50 | SKIP (override) |
| P07 | [products/P07-cat-paw-slippers.md](products/P07-cat-paw-slippers.md) | 64 → 60 | WATCH |
| P08 | [products/P08-mens-fleece-lined-pants.md](products/P08-mens-fleece-lined-pants.md) | 60 → 61 | WATCH (cross-sell only) |
| P09 | [products/P09-custom-pet-face-socks.md](products/P09-custom-pet-face-socks.md) | 63 → 56 | SKIP (was WATCH) |
| P10 | [products/P10-cervical-neck-pillow.md](products/P10-cervical-neck-pillow.md) | 61 → 64 | SKIP (override) |
| — | [00-discovery-shortlist.md](00-discovery-shortlist.md) | Phase 1 methodology, longlist and rejections | — |

## Sources added in Phase 3
- [Federal Register 2026-12670](https://www.federalregister.gov/documents/2026/06/24/2026-12670/indefinite-suspension-of-the-de-minimis-exemption-for-merchandise-arriving-through-all-modes-other): indefinite de minimis suspension (non-postal)
- [Federal Register 2026-12669](https://www.federalregister.gov/documents/2026/06/24/2026-12669/indefinite-suspension-of-the-de-minimis-exemption-for-mail-shipments-and-new-postal-informal-entry): postal shipments
- [KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/06/cbp-suspends-de-minimis-exemption.html), [Thomson Reuters (Feb 2026)](https://www.thomsonreuters.com/en-us/help/onesource-global-trade/regulatory-insights/2026/february-25th/de-min-suspension-means-global-trade-prof.html), [ST&R](https://www.strtrade.com/trade-news-resources/str-trade-report/february/de-minimis-suspension-remains-in-place) (search summaries; pages not opened)
- [Shopify Community: Shopify Payments in Saudi Arabia](https://community.shopify.com/t/when-will-shopify-payments-be-available-in-saudi-arabia/202988) (forum; official page [help.shopify.com supported countries](https://help.shopify.com/en/manual/payments/shopify-payments/supported-countries) was unreachable)
