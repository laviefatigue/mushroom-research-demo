# Mushroom File No. 01 — NW Portland Metro

**From one YouTube video to a peer-reviewed business plan, 1,735-site local lead crawl, formula-checked Excel workbooks, and a single-file interactive deck.**  
Built as an open proof-of-concept showing how structured verification turns an internet side-hustle claim into an auditable 90-day field test.

[![Open Live Interactive Deck](https://img.shields.io/badge/Open_Live_Interactive_Deck-11_Spreads-c9622f?style=for-the-badge)](https://laviefatigue.github.io/mushroom-research-demo/)
&nbsp;
**[→ Launch the Interactive Deck on GitHub Pages](https://laviefatigue.github.io/mushroom-research-demo/)**

![Cover — From One YouTube Video to a Verified Business Plan](docs/assets/slide-00-cover.png)

---

## What This Proof of Concept Demonstrates

Most business ideas start as an inspiring video—and fail on unverified assumptions. Starting from a single UpFlip YouTube interview with Chesed Farms in Walla Walla, WA ([`JBvXkwtBWqw`](https://www.youtube.com/watch?v=JBvXkwtBWqw)), this repository runs a complete end-to-end verification pipeline:

1. **Claim Extraction** — Decoded the interview transcript into six concrete operational claims (recipe, spawn rate, yield, cycle time, pricing, and space) in [`01-video-clues.md`](01-video-clues.md) and [`02-plan-rebuilt-from-video.md`](02-plan-rebuilt-from-video.md).
2. **Peer-Reviewed & Extension Science Audit** — Stress-tested every biological and climate claim against university mycology papers, Oregon SARE farm trials, OSU Extension guidance, and 35 years of NW Portland monthly climate normals (1991–2025).
3. **Automated Local Market Discovery** — Pulled every food business within 25 km of a generalized NW Portland metro study centroid from OpenStreetMap, crawled live menus and websites, scored chef demand signals, and audited west-side farmers markets.
4. **Formula-Verified Financial & Capacity Modeling** — Built three cross-checked Excel workbooks covering startup budgets, homemade vs. bought block margins, batch trial logging, and rack/steamer scaling math.
5. **Visual-First Editorial Delivery** — Compiled every verified number, map, calculator, and shopping item into a zero-dependency, single-file HTML presentation backed by 56 linked sources.

---

## 1. Where Peer-Reviewed Science Corrected the Video

The interview supplied a solid garage workflow, but university trials and Oregon field studies exposed three gaps that materially change contamination risk and unit economics:

| Operational Lever | What the Video Showed | Peer-Reviewed & Oregon Field Correction | Why It Matters |
|---|---|---|---|
| **Protein add-in** | Unmeasured oat pellets mixed into oak sawdust | **20% soy hulls** (79% oak pellets · 20% soy hulls · 1% gypsum, hydrated to 65%) | **+44% yield** across three flushes vs. wheat bran/oats (2.82 lb vs. 1.96 lb) |
| **Grain spawn rate** | ~1% spawn by wet weight | **5% spawn** (0.5 lb grain spawn per 10-lb wet bag) | Finishes colonization in ~14 days, outrunning green mold (*Trichoderma*) |
| **Yield budget** | ~2.0 lb per 10-lb bag | **1.5 lb/bag safe modeling floor** until dialed in | Prevents over-promising early chef orders; dialed-in OR farms reach 2.0–2.6 lb |

![Peer-Reviewed Corrections](docs/assets/slide-03-corrections.png)

---

## 2. Local Market & 1,735-Site Automated Lead Crawl

Rather than guessing whether local kitchens buy specialty mushrooms, [`_build/crawl-clues.mjs`](_build/crawl-clues.mjs) automated local discovery around the NW Portland metro centroid:

- **5,080** named OpenStreetMap food businesses within 25 km (15.5 mi) → **3,690** independent venues
- **1,915** venues with websites → **1,735** reachable sites crawled (homepage + up to 3 menu pages each)
- **384** scored leads with verified culinary, seasonal, or mushroom menu signals (exported in [`accounts-near-garage.csv`](accounts-near-garage.csv))
- **39 Tier-A** best chef prospects + **80 Tier-B** strong prospects (**119** high-fit accounts within 25 km; **32** within 15 km)
- **4 open west-side farmers markets** with clear specialty mushroom openings (plus audited weekly stall fees and vendor requirements in [`research/portland-market-research.md`](research/portland-market-research.md))

![Map-First Lead Finder](docs/assets/slide-05-lead-map.png)

---

## 3. Unit Economics, Excel Workbooks & Interactive Buy List

### 4-Step Scaling Ladder

| Step | Stage | Output | Bags / wk | Weekly Contribution | Space Needed | Est. Startup |
|---|---|---|---:|---:|---:|---:|
| **T0** | Grow for ourselves *(Months 0–3)* | 8 lb/wk | 6 bought | -$179 *(R&D / samples)* | 52 sq ft | ~$1,090 |
| **T1** | Small garage farm *(Months 3–9)* | 30 lb/wk | 23 homemade | +$98 *(~$7.40/hr)* | 148 sq ft | ~$2,145 |
| **T2** | Full garage *(Year 2)* | 80 lb/wk | 60 homemade | +$344 *(~$13.80/hr)* | 172 sq ft | ~$2,641 |
| **T3** | Leased warehouse *(Only after proof)* | 135 lb/wk | 100 homemade | -$189 *(until volume clears lease)* | 220+ sq ft | Lease-gated |

*Key finding:* Bought ready-to-fruit blocks (~$30–$40 shipped) work for a low-risk 90-day test, but positive weekly cash flow requires making blocks in-house (~$5.24–$6.32 in materials per 10-lb bag) before expanding capacity.

### Verified Excel Workbooks & Starter Cart

- [`04-trial-log-template.xlsx`](04-trial-log-template.xlsx) — Batch-level substrate, spawn rate, contamination, and biological efficiency tracker
- [`05-budget-and-unit-economics.xlsx`](05-budget-and-unit-economics.xlsx) — Startup equipment budget, homemade vs. shipped block unit economics, and monthly break-even model
- [`06-scaling-capacity-calculator.xlsx`](06-scaling-capacity-calculator.xlsx) — Species-mix target pounds → weekly bags, incubation/fruiting racks, steam runs, square footage, and hours
- **36-Item Step 0 / 1 / 2 Starter Cart** — Structured vendor list in [`research/shopping-list.json`](research/shopping-list.json) and [`research/research-shopping-list.md`](research/research-shopping-list.md) (13 Step 0, 19 Step 1, 4 Step 2 items), surfaced interactively on Spread 09 of the deck.

![Money, Margins & Live Calculator](docs/assets/slide-07-money-calc.png)

> **Pricing & Date Disclaimer:** All vendor prices in the workbooks, shopping list, and interactive deck reflect **November 2026** spot checks (primarily November 26, 2026). Supplier pricing and availability change frequently. The 14 items without confirmed vendor quotes (such as used cold-storage fridges, local steel drums, and bulk feed-store pellets) are explicitly tagged **"price not confirmed"** / `unverified` in the data and UI.

---

## 4. Single-File Interactive Deck Architecture

The interactive presentation ([live here](https://laviefatigue.github.io/mushroom-research-demo/)) compiles into one self-contained HTML file ([`docs/index.html`](docs/index.html), mirrored byte-identically from [`book/index.html`](book/index.html)):

- **11 Visual-First Spreads** — Cover (`00`) + **Part 1: How They Grow** (`01–03`) + **Part 2: Who Would Buy** (`04–06`) + **Part 3: The Plan** (`07–09`) + **56 Verified Sources** (`10`).
- **Zero Runtime Dependencies** — Vanilla HTML, CSS, and JS with inline SVG charts/maps; works offline straight from disk or on static hosts like GitHub Pages.
- **No CSS Zoom Shrinkage** — Fluid editorial typography and natural vertical rhythm across desktop (`1920px`, `1440px`, `1280px`), tablet (`1024px`), and mobile (`390px`) viewports (see [mobile lead-finder render](docs/assets/slide-05-mobile.png)).
- **Interactive Spreads** — Filterable radial lead map & table (`s05`), live unit-economics & scaling slider calculator (`s07`), and interactive Step 0/1/2 equipment buy list (`s09`).

### Local Rebuild & Verification Commands

Requires Python 3.10+ (plus `openpyxl` and workbook formula-check dependencies if rebuilding the `.xlsx` files). From the repository root:

```bash
# Rebuild the 11-spread deck (writes byte-identical book/index.html and docs/index.html)
py _build/build_book.py

# Rebuild all three Excel workbooks from source assumptions
py _build/build_workbooks.py

# Verify all workbook formulas evaluate cleanly with zero errors
py _build/check_workbooks.py
```

---

## 5. Repository Map

| Path | Description |
|---|---|
| [`docs/index.html`](docs/index.html) | GitHub Pages mirror of the compiled 11-spread interactive deck |
| [`docs/assets/`](docs/assets/) | Web-optimized PNG showcase captures used in this README |
| [`book/index.html`](book/index.html) | Primary compiled single-file interactive deck & [`book/data/book-numbers.json`](book/data/book-numbers.json) |
| [`_build/build_book.py`](_build/build_book.py) | Deck compiler, data ledger, hygiene checks, and `docs/` mirror script |
| [`_build/book.css`](_build/book.css) & [`_build/book.js`](_build/book.js) | Deck visual design system and interactive map/calculator/navigation engine |
| [`_build/science_spreads.py`](_build/science_spreads.py) | Spread 01–03 species, climate, and peer-reviewed science comparison generator |
| [`_build/crawl-clues.mjs`](_build/crawl-clues.mjs) | Automated local restaurant & grocery website menu crawler |
| [`_build/build_workbooks.py`](_build/build_workbooks.py) & [`_build/check_workbooks.py`](_build/check_workbooks.py) | Excel workbook generator and formula verification harness |
| [`01-video-clues.md`](01-video-clues.md) & [`02-plan-rebuilt-from-video.md`](02-plan-rebuilt-from-video.md) | Timestamped video claim audit and baseline rebuilt plan |
| [`03-process-SOP-draft.md`](03-process-SOP-draft.md) | Step-by-step garage production SOP draft |
| [`04-trial-log-template.xlsx`](04-trial-log-template.xlsx) | Batch trial log and biological efficiency workbook |
| [`05-budget-and-unit-economics.xlsx`](05-budget-and-unit-economics.xlsx) | Startup budget, per-block margins, and break-even workbook |
| [`06-scaling-capacity-calculator.xlsx`](06-scaling-capacity-calculator.xlsx) | Multi-species capacity, rack, steam-run, and labor calculator |
| [`research-s1-substrate-recipe.md`](research-s1-substrate-recipe.md) | Substrate formulation and soy-hull supplementation literature review |
| [`research-s2-process-and-climate.md`](research-s2-process-and-climate.md) | Sterilization, spawn rate, and NW Portland garage climate analysis |
| [`research-s3-osu-and-researchers.md`](research-s3-osu-and-researchers.md) | Oregon State University Extension & regional grower network notes |
| [`research-garage-feasibility.md`](research-garage-feasibility.md) | Integrated garage feasibility synthesis and go/no-go guardrails |
| [`research/portland-market-research.md`](research/portland-market-research.md) | Portland-area competitors, farmers markets, pricing, and Oregon ODA/county rules |
| [`research/research-shopping-list.md`](research/research-shopping-list.md) & [`research/shopping-list.json`](research/shopping-list.json) | 36-item Step 0/1/2 starter equipment list with November 2026 vendor checks |
| [`accounts-near-garage.csv`](accounts-near-garage.csv) | 384 scored local restaurant, grocer, and market prospects |
| [`source/`](source/) | Raw transcript ([`transcript-JBvXkwtBWqw.txt`](source/transcript-JBvXkwtBWqw.txt)) and structured datasets in [`source/data/`](source/data/) |
| [`art-bible.md`](art-bible.md) & [`world-grammar.json`](world-grammar.json) | Visual tokens, editorial typography spec, and layout grammar for the deck |

---

## Disclaimer

This repository is a **research-workflow demonstration and feasibility study**, not legal, zoning, food-safety, tax, or financial advice. Verify current Oregon Department of Agriculture (ODA) food-safety rules, weights-and-measures scale licensing, county home-occupation zoning ordinances, and supplier pricing before making any commercial commitment. All distance calculations and local market maps use a **generalized NW Portland metro study centroid** rather than any private residential address.
