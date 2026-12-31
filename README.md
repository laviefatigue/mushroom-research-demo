# Mushroom Field Log No. 01 — From One YouTube Line to a No-Excuse Playbook

**One throwaway line in a YouTube video, chased with targeted OrcForge agentic search and DUP visual polish into a verified, ready-to-run field kit.**

[![Open Live Field Log](https://img.shields.io/badge/Open_Live_Field_Log-11_Spreads-c9622f?style=for-the-badge)](https://laviefatigue.github.io/mushroom-research-demo/)
&nbsp;
**[→ Explore the Interactive Field Log on GitHub Pages](https://laviefatigue.github.io/mushroom-research-demo/)**

![Cover — One YouTube Line, Chased Into a No-Excuse Playbook](docs/assets/slide-00-cover.png)

---

## The Story: One Throwaway Line at 07:33

This project started the way most late-night rabbit holes start: watching an UpFlip YouTube interview with a small mushroom grower at Chesed Farms in Walla Walla, WA ([`JBvXkwtBWqw`](https://www.youtube.com/watch?v=JBvXkwtBWqw)). Most of the video is the usual farm tour — racks, bags, and revenue talk. Then, at **07:33–07:46** ([`source/transcript-JBvXkwtBWqw.txt`](source/transcript-JBvXkwtBWqw.txt)), the grower drops one tiny, practical line:

> *"Read their menu first... go through their website and social media, and look for statements that say they value local products. Those are gonna be easier customers to connect with."*

I paused the video and got curious. Not "let's quit my job tomorrow" curious — just genuinely wondering how far you could push a single clue before spending a dollar:

1. **Who near me actually says they value local products?** Could we turn that 07:33 tip into code and find every matching kitchen within driving distance?
2. **How hard is it really to grow gourmet mushrooms in a garage?** What does the actual biology, climate, and weekly workflow look like?
3. **What did a 40-minute YouTube interview leave out that peer-reviewed science knows?** Where do real mycology papers and Oregon farm trials disagree with the video?
4. **Can we source every single bag, burner, rule, and spreadsheet formula so there are zero excuses left?**

That became the real experiment: a proof-of-concept for **"no-excuse playbooks."** Instead of bookmarking an inspiring video and forgetting it by Tuesday, what happens when you point disciplined agentic research at a casual spark until every recipe, local lead, county rule, spreadsheet formula, and starter part is verified — leaving the only thing stopping you from trying it as *you*?

---

## How We Approach Research & Creation (OrcForge + DUP Process)

Rather than firing off one giant chat prompt and trusting a wall of unverified text, this field log was produced using a repeatable five-stage workflow combining **OrcForge** (parallel, evidence-gated agentic search) and **DUP (Design Unit Process)** (sighted visual craft):

1. **Claim Extraction From the Spark**  
   Archive the full timestamped transcript ([`source/transcript-JBvXkwtBWqw.txt`](source/transcript-JBvXkwtBWqw.txt)) and strip out six falsifiable claims — bag recipe, grain spawn rate, yield per block, cycle time, pricing, and space — into [`01-video-clues.md`](01-video-clues.md) and [`02-plan-rebuilt-from-video.md`](02-plan-rebuilt-from-video.md) instead of taking YouTube numbers at face value.

2. **Targeted Multi-Lane Agentic Search (OrcForge)**  
   Split the unknowns into parallel, narrow research lanes where every lane must ground its answers in primary sources:
   - *Lane 1 — Substrate & Biology* ([`research-s1-substrate-recipe.md`](research-s1-substrate-recipe.md)): peer-reviewed mycology papers + Oregon USDA SARE grower trials.
   - *Lane 2 — Sterilization, Process & Local Climate* ([`research-s2-process-and-climate.md`](research-s2-process-and-climate.md)): Cornell/Guelph/USDA protocols + 35 years of NW Portland monthly weather normals ([`source/data/nw-portland-monthly-normals.csv`](source/data/nw-portland-monthly-normals.csv)).
   - *Lane 3 — Mentors, Grants, Markets & Law* ([`research-s3-osu-and-researchers.md`](research-s3-osu-and-researchers.md), [`research/portland-market-research.md`](research/portland-market-research.md)): OSU Extension, Oregon ODA rules, Washington County home-occupation codes, and 9 local farmers-market handbooks.
   - *Source Discipline:* Every factual claim links to a primary URL (**56 verified sources** total) or carries an explicit `unverified` / *"price not confirmed"* flag — no silent guessing.

3. **Code-Driven Field Recon**  
   Turn the 07:33 tip into code ([`_build/crawl-clues.mjs`](_build/crawl-clues.mjs)): pull **5,080** OpenStreetMap food businesses within 25 km of a generalized NW Portland study center → crawl **1,735** live websites (homepage + up to 3 menu pages each) → score **384** clue-matched kitchens → rank **39 Tier-A** prospects in [`accounts-near-garage.csv`](accounts-near-garage.csv).

4. **Formula-Checked Economics & "No-Excuse" Gear List**  
   Model startup costs, homemade vs. bought block margins, and rack capacity across three formula-verified Excel workbooks ([`04-trial-log-template.xlsx`](04-trial-log-template.xlsx), [`05-budget-and-unit-economics.xlsx`](05-budget-and-unit-economics.xlsx), [`06-scaling-capacity-calculator.xlsx`](06-scaling-capacity-calculator.xlsx), audited by [`_build/check_workbooks.py`](_build/check_workbooks.py)), paired with a 36-item Step 0/1/2 starter cart ([`research/shopping-list.json`](research/shopping-list.json)) linking every vendor.

5. **Sighted Visual Polish via DUP (Design Unit Process)**  
   Convert the 56-source research dump into a calm, readable 11-spread editorial deck governed by an explicit visual contract ([`art-bible.md`](art-bible.md), [`world-grammar.json`](world-grammar.json)), headless Playwright renders across 5 viewports, blind cross-vendor sighted reviews ([`units/mushroom-deck/04-reviews/`](units/mushroom-deck/04-reviews/)), and iterative human-readability passes (`v001` → `v005`).

---

## What the Field Research Uncovered

### 1. Three Catches Where Science Corrected the Video

The YouTube tour offered a solid garage workflow, but peer-reviewed papers and Oregon field trials caught three gaps that dramatically change contamination risk and real margins:

| Operational Lever | What the Video Showed | Peer-Reviewed & Oregon Field Catch | Why It Matters |
|---|---|---|---|
| **Protein add-in** | Unmeasured oat pellets mixed into oak sawdust | **20% soy hulls** (79% oak pellets · 20% soy hulls · 1% gypsum, hydrated to 65%) | **+44% yield** across three flushes vs. wheat bran/oats (2.82 lb vs. 1.96 lb) |
| **Grain spawn rate** | ~1% spawn by wet weight | **5% spawn** (0.5 lb grain spawn per 10-lb wet bag) | Finishes colonization in ~14 days, outrunning green mold (*Trichoderma*) |
| **Yield floor** | ~2.0 lb per 10-lb bag | **1.5 lb/bag safe modeling floor** while dialing in | Avoids over-promising early chef orders; dialed-in OR farms reach 2.0–2.6 lb |

![Science Corrections](docs/assets/slide-03-corrections.png)

### 2. Turning the 07:33 Tip Into a 1,735-Site Menu Crawl

Instead of cold-calling restaurants blind, [`_build/crawl-clues.mjs`](_build/crawl-clues.mjs) operationalized the 07:33 advice across every food venue within 16 miles of the NW Portland study center:

- **5,080** named OpenStreetMap food venues within 25 km (15.5 mi) → **3,690** independent spots
- **1,915** venues with websites → **1,735** reachable sites crawled (homepage + up to 3 menu pages each)
- **384** scored leads with verified culinary, seasonal, or mushroom menu clues (exported in [`accounts-near-garage.csv`](accounts-near-garage.csv))
- **39 Tier-A** standout leads + **80 Tier-B** gourmet leads (**119** high-fit kitchens within 25 km; **32** within 15 km)
- **4 nearby farmers markets** with zero fresh mushroom booths (plus audited stall fees and handbooks in [`research/portland-market-research.md`](research/portland-market-research.md))

![Menu Recon Map](docs/assets/slide-05-lead-map.png)

### 3. The Real Math, Workbooks & No-Excuse Kit

| Step | Stage | Output | Bags / wk | Weekly Net | Space Needed | Est. Startup |
|---|---|---|---:|---:|---:|---:|
| **T0** | Starter experiment *(Months 0–3)* | 8 lb/wk | 6 bought | -$179 *(trial & samples)* | 52 sq ft | ~$1,090 |
| **T1** | Small home setup *(Months 3–9)* | 30 lb/wk | 23 homemade | +$98 *(~$7.40/hr)* | 148 sq ft | ~$2,145 |
| **T2** | Full bay capacity *(Year 2)* | 80 lb/wk | 60 homemade | +$344 *(~$13.80/hr)* | 172 sq ft | ~$2,641 |
| **T3** | Leased warehouse *(Only after proof)* | 135 lb/wk | 100 homemade | -$189 *(until volume clears lease)* | 220+ sq ft | Lease-gated |

*Field finding:* Shipped ready-to-fruit blocks (~$30–$40 with freight) are great for a low-risk 90-day curiosity test, but real margins only flip positive once you make bags from scratch (~$5.24–$6.32 in materials per 10-lb bag) and focus on higher-value chestnut ($16/lb) and lion's mane rather than crowded blue oysters.

- [`04-trial-log-template.xlsx`](04-trial-log-template.xlsx) — Batch-level substrate, spawn rate, contamination, and biological efficiency tracker
- [`05-budget-and-unit-economics.xlsx`](05-budget-and-unit-economics.xlsx) — Field kit budget, homemade vs. shipped block unit economics, and break-even math
- [`06-scaling-capacity-calculator.xlsx`](06-scaling-capacity-calculator.xlsx) — Species-mix target pounds → weekly bags, incubation/fruiting racks, steam runs, floor space, and hours
- **36-Item Step 0 / 1 / 2 No-Excuse Kit** — Structured vendor breakdown in [`research/shopping-list.json`](research/shopping-list.json) and [`research/research-shopping-list.md`](research/research-shopping-list.md) (13 Step 0, 19 Step 1, 4 Step 2 items), surfaced interactively on Spread 09 of the field log.

![Math & Simulator](docs/assets/slide-07-money-calc.png)

> **Pricing & Date Disclaimer:** All vendor prices in the workbooks, field kit list, and interactive deck reflect **November 2026** spot checks (primarily November 26, 2026). Supplier pricing and availability change frequently. The 14 items without confirmed vendor quotes (such as used cold-storage fridges, local steel drums, and bulk feed-store pellets) are explicitly tagged **"price not confirmed"** / `unverified` in the data and UI.

---

## Single-File Deck Architecture & Local Rebuild

The interactive field log ([open live on GitHub Pages](https://laviefatigue.github.io/mushroom-research-demo/)) compiles into one self-contained HTML file ([`docs/index.html`](docs/index.html), mirrored byte-identically from [`book/index.html`](book/index.html)):

- **11 Visual-First Spreads** — Field Log Cover (`00`) + **Part 1: The Biology** (`01–03`) + **Part 2: The Territory** (`04–06`) + **Part 3: The Reality Check** (`07–09`) + **56 Trail Sources** (`10`).
- **Zero Runtime Dependencies** — Vanilla HTML, CSS, and JS with inline SVG charts/maps; works offline straight from disk or on any static host.
- **Zero CSS Zoom Shrinkage** — Fluid editorial typography and natural vertical rhythm across desktop (`1920px`, `1440px`, `1280px`), tablet (`1024px`), and mobile (`390px`) viewports (see [mobile menu-recon render](docs/assets/slide-05-mobile.png)).
- **Interactive Spreads** — Filterable radial menu-recon map & table (`s05`), interactive unit-economics simulator (`s07`), and configurable Step 0/1/2 field kit (`s09`).

### Local Rebuild & Verification Commands

Requires Python 3.10+ (plus `openpyxl` and workbook formula-check dependencies if rebuilding the `.xlsx` files). From the repository root:

```bash
# Rebuild the 11-spread field log (writes byte-identical book/index.html and docs/index.html)
py _build/build_book.py

# Rebuild all three Excel workbooks from source assumptions
py _build/build_workbooks.py

# Verify all workbook formulas evaluate cleanly with zero errors
py _build/check_workbooks.py
```

---

## Repository Map

| Path | Description |
|---|---|
| [`docs/index.html`](docs/index.html) | GitHub Pages mirror of the compiled 11-spread interactive field log |
| [`docs/assets/`](docs/assets/) | Web-optimized PNG showcase captures used in this README |
| [`book/index.html`](book/index.html) | Primary compiled single-file interactive field log & [`book/data/book-numbers.json`](book/data/book-numbers.json) |
| [`_build/build_book.py`](_build/build_book.py) | Deck compiler, data ledger, hygiene checks, and `docs/` mirror script |
| [`_build/book.css`](_build/book.css) & [`_build/book.js`](_build/book.js) | Visual design system and interactive map/simulator/navigation engine |
| [`_build/science_spreads.py`](_build/science_spreads.py) | Spread 01–03 species, climate, and video-vs-science comparison generator |
| [`_build/crawl-clues.mjs`](_build/crawl-clues.mjs) | Automated local restaurant & grocery website menu crawler |
| [`_build/build_workbooks.py`](_build/build_workbooks.py) & [`_build/check_workbooks.py`](_build/check_workbooks.py) | Excel workbook generator and formula verification harness |
| [`01-video-clues.md`](01-video-clues.md) & [`02-plan-rebuilt-from-video.md`](02-plan-rebuilt-from-video.md) | Timestamped video claim audit and baseline rebuilt plan |
| [`03-process-SOP-draft.md`](03-process-SOP-draft.md) | Step-by-step garage production SOP draft |
| [`04-trial-log-template.xlsx`](04-trial-log-template.xlsx) | Batch trial log and biological efficiency workbook |
| [`05-budget-and-unit-economics.xlsx`](05-budget-and-unit-economics.xlsx) | Field kit budget, per-block margins, and break-even workbook |
| [`06-scaling-capacity-calculator.xlsx`](06-scaling-capacity-calculator.xlsx) | Multi-species capacity, rack, steam-run, and labor calculator |
| [`research-s1-substrate-recipe.md`](research-s1-substrate-recipe.md) | Lane 1: substrate formulation and soy-hull supplementation literature review |
| [`research-s2-process-and-climate.md`](research-s2-process-and-climate.md) | Lane 2: sterilization, spawn rate, and NW Portland seasonal climate analysis |
| [`research-s3-osu-and-researchers.md`](research-s3-osu-and-researchers.md) | Lane 3: Oregon State University Extension & regional grower network notes |
| [`research-garage-feasibility.md`](research-garage-feasibility.md) | Integrated garage feasibility synthesis and walk-away signals |
| [`research/portland-market-research.md`](research/portland-market-research.md) | Portland-area competitors, farmers markets, pricing, and Oregon ODA/county rules |
| [`research/research-shopping-list.md`](research/research-shopping-list.md) & [`research/shopping-list.json`](research/shopping-list.json) | 36-item Step 0/1/2 no-excuse kit list with November 2026 vendor checks |
| [`accounts-near-garage.csv`](accounts-near-garage.csv) | 384 scored local restaurant, grocer, and market leads |
| [`source/`](source/) | Raw transcript ([`transcript-JBvXkwtBWqw.txt`](source/transcript-JBvXkwtBWqw.txt)) and structured datasets in [`source/data/`](source/data/) |
| [`art-bible.md`](art-bible.md) & [`world-grammar.json`](world-grammar.json) | DUP visual contract, typography tokens, and layout grammar for the deck |
| [`units/mushroom-deck/04-reviews/`](units/mushroom-deck/04-reviews/) | Blind cross-vendor sighted DUP visual review logs and ratings |

---

## Disclaimer

This repository is a **research-workflow demonstration and feasibility study**, not legal, zoning, food-safety, tax, or financial advice. Verify current Oregon Department of Agriculture (ODA) food-safety rules, weights-and-measures scale licensing, county home-occupation zoning ordinances, and supplier pricing before making any commercial commitment. All distance calculations and local market maps use a **generalized NW Portland metro study center** rather than any private residential address.
