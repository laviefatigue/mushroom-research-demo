# Supplemented hardwood sawdust for a 10-lb block: what the research says, and how close Chesed's recipe is

## Question

What is the best-documented supplemented hardwood sawdust recipe for a 10-lb block, with numbers for supplement type and rate, hardwood species, moisture, pH and gypsum, spawn rate, and expected yield? And how close is the Chesed Farms recipe from the UpFlip video (oak sawdust pellets + oat pellets + water, ~10 lb per bag, one grain bag reported to make 60 blocks, ~2 lb of mushrooms per block) to what the research supports?

## Method

Searched for peer-reviewed and university sources on supplemented sawdust for *Pleurotus ostreatus* / *P. pulmonarius*, *Hericium erinaceus*, *Pholiota adiposa*, and *Lentinula edodes*. Search tools: the OpenAlex API (open-access filter) for paper discovery, then direct PDF download with Node fetch and text extraction with pypdf. The general web search tool returned mostly noise and is not relied on here.

Priority order followed: Oregon State University first, then other universities, then journals. OSU Extension material was located (EM9364 and the Mushroom Producers Network pages) and read where it had usable content.

**Read in full (text extracted from the PDF):** S1 (PLOS ONE shiitake, 15 pp), S2 (MDPI Agriculture lion's mane, 21 pp), S3 (Maderas oyster on pine, 10 pp), S5 (Journal of Mushrooms, chestnut, 5 pp), S4 (IntechOpen chapter, 22 pp, partially read), S6 (OSU Extension EM9364, 6 pp), S7 (Mushroom Research 2024, 10 pp, abstract and results only).

**Not read:** S8 (PeerJ 2025 shiitake nano-supplement) — the publisher blocked both fetch paths with a Cloudflare challenge; abstract only via OpenAlex, no numbers used. Several PDFs failed to download (hrpub.org unreachable from this network; PeerJ 403).

**Evidence labels:** [P] peer-reviewed paper or book chapter, [G] university extension or government, [D] dataset, [C] commercial/self-reported, [M] media, [A] anecdote/video/forum.

**Capture date for every source: 2026-11-25.**

**Not found in this lane:** any peer-reviewed study of pelletized ("fuel pellet") hardwood as mushroom substrate; any peer-reviewed alder (*Alnus rubra*) sawdust substrate trial; any Oregon or Pacific Northwest sawdust-recipe trial with measured biological efficiency; a clean 0/5/10/15/20/30% supplement dose-response on oak sawdust for oyster mushroom. Searched terms are listed at the end of the Findings.

## Findings

Worst news first.

### 1. Nothing peer-reviewed matches "oak pellets plus oat pellets", so the recipe cannot be checked against research — only adapted to it [P]

Every supplemented-sawdust study I read used loose sawdust plus a milled agricultural supplement, not compressed fuel pellets and not livestock oat pellets:

- Oak, maple, and eucalyptus sawdust, milled, plus wheat bran at 20% of the dry mix (S1, Materials and methods, p. 5–6; Table 3, p. 7).
- Oak plus beech sawdust at 79% of dry weight, 20% supplement, 1% gypsum (S2, Table 2 notes, p. 4).
- *Pinus ponderosa* sawdust plus 40% spent beer grain by weight (S3, Materials and methods, p. 3).
- Oak sawdust plus rice bran at 8:2 by volume (S5, Table 1, p. 23).

So there is no published number for "does an oak pellet rehydrate and colonize like loose oak sawdust". The recipe is plausible but unverified. The pellet question is a gap in the literature, not a solved problem.

### 2. The video's spawn claim works out to 0.5–1.7% spawn, which is 3–10× below what the studies used [A vs P]

From the video: one grain bag makes 60 substrate bags at ~10 lb each, so 600 lb of wet substrate.

| Grain bag size | Spawn as % of wet substrate weight | Spawn per 10-lb block |
|---|---|---|
| 3 lb | 0.50% | 0.05 lb (about 23 g) |
| 5 lb | 0.83% | 0.08 lb (about 38 g) |
| 10 lb | 1.67% | 0.17 lb (about 75 g) |

What the papers used:

| Source | Spawn rate | Basis | Species |
|---|---|---|---|
| S1 | 2% (20 g per 1 kg bag) | wet weight | shiitake |
| S2 | 4% grain spawn | not stated as wet or dry in the sentence read | lion's mane |
| S3 | 5% | wet weight | oyster |

Low spawn rate is exactly the condition that makes slow colonization and contamination more likely, and the same video says a contaminated batch gets thrown out entirely. Treat the "one bag makes 60 blocks" line as a claim to test, not a target to copy. To hit 5% on 10-lb blocks you need 0.5 lb of spawn per block, which is 30 lb of spawn for 60 blocks — ten 3-lb bags.

### 3. Fuel pellets are undocumented as substrate; the papers give no guidance on binders or additives [P: absence of evidence]

I found no peer-reviewed test of compressed wood fuel pellets for mushroom substrate. Pellet manufacturing standards and additive limits were not verified in this lane. What the research does say is that sawdust moisture content is measured and adjusted deliberately (S1: oak sawdust arrived at 8.73% moisture, Table 1, p. 6), which is the kind of number a pellet supplier does not give you. This is a control you lose by buying pellets, not a fatal flaw.

### 4. Supplement rate: 20% of dry weight is the research standard, and supplement *type* mattered more than anything else measured [P]

Four independent papers landed on 20% supplement of the dry mix:

| Source | Supplement | Rate | Substrate base | Result |
|---|---|---|---|---|
| S2 | wheat bran | 20% dry wt | 79% oak+beech sawdust, 1% gypsum | BE 56.1 ± 3.1% |
| S2 | soybean hulls | 20% dry wt | same base | BE 80.6 ± 3.7% |
| S1 | wheat bran | 20% dry wt (800 g : 200 g) | 100% oak sawdust | BE 59.7 ± 9.3% |
| S5 | rice bran | 8:2 by volume | oak sawdust | control for a +33% yield gain from a beet-pulp/cottonseed blend |
| S3 | spent beer grain | 40% w/w | pine sawdust | BE 17.86 ± 3.74% (best of two strains) |

The largest single effect in any source I read is S2's supplement comparison in lion's mane: soybean hulls gave **80.6% BE versus 56.1% for wheat bran**, a 24.5-point gap, on the same sawdust base, same strain (MFTCCB134), same 20% rate and 64% moisture (S2, Table 8, p. 13, and text p. 13). Soybean hulls also carry much more nitrogen: 4.67% N and C/N 9.84, against wheat bran 2.91% N and C/N 14.38, and oak/beech sawdust 0.23% N and C/N 197.43 (S2, Table 2, p. 4). S2 found only a weak negative correlation (r = −0.29) between substrate C/N and BE across all flushes, so nitrogen alone does not explain the result.

Wheat bran at 20% is the safe baseline: it is the most-replicated rate and it is what both hardwood papers used.

**The "Master's Mix" 50:50 sawdust-to-soybean-hull formula is commercial practice [C], not what these papers used.** The closest peer-reviewed test I found is 20% soybean hulls (S2), not 50%. I found no peer-reviewed dose-response on soybean hulls for oyster mushroom. Treat 50:50 as untested here.

**Dose-response (0, 5, 10, 15, 20, 30%): not found** for oak sawdust. No paper I read varied supplement rate on a hardwood base for oyster, lion's mane, chestnut, or shiitake. The general textbook split does bracket the practice: bulk materials 60–85% of substrate volume, concentrates 15–35% of volume, calcium conditioners 5–10% of volume (S4, p. 2 of chapter, citing multiple researchers). That is volume, not dry weight, which is one reason amateur recipes and papers disagree.

### 5. Hardwood species: oak is fine and is the standard; conifer is measurably bad; no alder study exists [P]

| Base material | Species tested | BE | Source |
|---|---|---|---|
| Oak sawdust + 20% wheat bran | shiitake | 59.7 ± 9.3% | S1, Table 3 |
| Eucalyptus + oak (40:40) + 20% wheat bran | shiitake | 74.1 ± 3.7% (best of 6) | S1, Table 3 |
| Maple + 20% wheat bran | shiitake | 45.1 ± 0.8% (worst of 6) | S1, Table 3 |
| *Pinus ponderosa* + 40% spent beer grain | oyster | 17.86 ± 3.74% (native strain); 7.15 ± 3.14% (commercial strain) | S3, Figure 1 |
| *Pinus ponderosa*, no supplement | oyster | mycelium fully colonized in 30–40 days, **no mushrooms formed** | S3, Results |
| White poplar + 40% spent beer grain | oyster | 88.5 ± 12.9% (commercial strain) | S3, Figure 1 |
| Southern beech + 40% spent beer grain | oyster | 29.92 ± 6.96% (commercial strain) | S3, Figure 1 |

Oyster mushroom is not helpless on pine, but it is close: at 40% supplement the best pine result was under 18% BE, and unsupplemented pine produced zero mushrooms. S3 identified terpenes in the pine material, including α-limonene, 4-carvomenthenol, δ-3-carene, β-citronellol and ρ-cymen-8-ol (S3, p. 4), which is the mechanism behind the usual advice to avoid conifer.

Oak sawdust measured 0.48% N, C/N 109.8, lignin 29.20%, cellulose 38.84%, and pH 5.4 (S1, Table 1, p. 6). That is a low-nitrogen, high-C/N base that needs a supplement — the same conclusion the 20% rate reflects.

**Oregon-specific work: not found.** No peer-reviewed or OSU Extension trial of red alder (*Alnus rubra*) sawdust for mushrooms was located. OSU Extension's EM9364 describes the general practice — "5-pound blocks made with hardwood sawdust and bran, which get sterilized and then inoculated with grain spawn" (S6, p. 1) — without species or rate detail. That is the limit of what OSU Extension material states in what I could read. Alder remains the obvious local test, and it is untested ground.

### 6. Moisture: 60–70% wet basis, with 64% the single best-documented point [P]

| Source | Target moisture | Notes |
|---|---|---|
| S1 | 60–70% | "wetted to a 60–70% moisture level when the squeezed substrate expanded slowly and no dampness appeared on the hand" (S1, p. 5) — a squeeze test, not an oven test |
| S2 | 64% | adjusted to 64% before bagging (S2, p. 5) |
| S5 | 61–63% | oak sawdust + rice bran (S5, p. 22, Korean text) |
| S3 | 75% w/w | pine + 40% spent beer grain (S3, p. 3) |

The papers state targets but none of them describes the drying protocol, so the measurement method is inferred. The arithmetic is simple and needs no citation: moisture content on a wet basis is (wet weight − oven-dry weight) ÷ wet weight × 100. Dry a weighed sample until it stops losing weight.

Water to add per 10-lb wet block, assuming pellets arrive at about 8% moisture (S1 measured oak sawdust at 8.73%, Table 1):

| Target moisture (wet basis) | Dry matter in block | Total water | Water already in dry mix (~8%) | Water to add | Water : dry ratio |
|---|---|---|---|---|---|
| 60% | 4.00 lb | 6.00 lb | 0.32 lb | 5.68 lb | 1.50 : 1 |
| 63% | 3.70 lb | 6.30 lb | 0.30 lb | 6.00 lb | 1.70 : 1 |
| 65% | 3.50 lb | 6.50 lb | 0.28 lb | 6.22 lb | 1.86 : 1 |
| 68% | 3.20 lb | 6.80 lb | 0.26 lb | 6.54 lb | 2.13 : 1 |
| 70% | 3.00 lb | 7.00 lb | 0.24 lb | 6.76 lb | 2.33 : 1 |

So a 10-lb block at 65% is about 3.5 lb of dry mix and 6.2 lb of added water — roughly 1.8 lb water per 1 lb dry. For the video's 12-block batch: about 42 lb dry mix and 75 lb water.

### 7. pH and gypsum: gypsum at 1% is standard; the pH numbers are measured, the "optimum" is not established here [P]

Gypsum appears at **1% of dry weight** in the substrate (S2, Table 2 notes) and at **2.5% dry weight** in that paper's grain spawn preparation (S2, p. 4). S, the textbook classification, puts calcium conditioners at 5–10% of substrate volume (S4). Those two ranges are not the same unit and should not be mixed.

Measured substrate pH values, all 1:5 or water-extract measurements:

| Material | pH | Source |
|---|---|---|
| Oak sawdust | 5.4 | S1, Table 1 |
| Eucalyptus sawdust | 4.2 | S1, Table 1 |
| Maple sawdust | 6.6 | S1, Table 1 |
| Oak + rice bran 8:2 (chestnut control) | 5.6 | S5, Table 2 |
| Oak + beet pulp + cottonseed meal (6:2:2) | 5.2 | S5, Table 2 |
| Poplar + rice bran 8:2 | 5.8 | S5, Table 2 |

Note the direction in S5: adding high-nitrogen supplements dropped pH from 5.6 to 5.2 and C/N from 71 to about 21. **A specific optimum pH for supplemented hardwood was not found** in the sources read; what exists is a band of measured starting values between 5.2 and 5.8 for hardwood mixes. Do not treat 5.5 as a researched target — it is the middle of an observed range.

### 8. Expected yield: 45–81% BE on hardwood, which converts to 1.6–2.8 lb per 10-lb block [P]

Biological efficiency (BE): pounds of fresh mushrooms per pound of dry substrate, as a percent.

The math for a 10-lb wet block at 65% moisture: 10 lb × (1 − 0.65) = 3.5 lb dry. Then 3.5 lb × BE = fresh pounds.

| Recipe | BE | Fresh lb per 10-lb block at 65% MC |
|---|---|---|
| Shiitake, oak + 20% wheat bran (S1) | 59.7% | 2.09 lb |
| Shiitake, eucalyptus + oak + 20% wheat bran (S1) | 74.1% | 2.59 lb |
| Shiitake, maple + 20% wheat bran (S1) | 45.1% | 1.58 lb |
| Lion's mane, 79% oak/beech + 20% soybean hulls (S2) | 80.6% | 2.82 lb |
| Lion's mane, 79% oak/beech + 20% wheat bran (S2) | 56.1% | 1.96 lb |
| Oyster, pine + 40% spent beer grain (S3) | 17.9% | 0.63 lb |

**The video's ~2 lb per block is consistent with BE of about 50–67%**, depending on the block's actual moisture: at 60% moisture, 2 lb ÷ 4.0 lb dry = 50% BE; at 65%, 2 lb ÷ 3.5 lb = 57% BE; at 70%, 2 lb ÷ 3.0 lb = 67% BE. That sits squarely in the wheat-bran band (56–60%) and well below the soybean-hull result (81%). So the video's number is credible and not inflated — but it is also not the ceiling. If the owner reproduces 2 lb per block, the recipe is matching bran-level research and leaving perhaps 0.8 lb per block on the table by not testing soybean hulls.

One caution on BE: values above 100% do occur, but on agricultural residues, not hardwood. S7 recorded 101.2% BE for oyster on a maize + sorghum + soybean stack and 5.2% on soybean alone (S7, Abstract, p. 189). Do not use 100% as a planning figure for sawdust.

### 9. Timing: hardwood blocks are slow, and shiitake is much slower than oyster [P]

S1 shiitake on 1-kg bags ran 72–88 days after spawning to complete mycelial run, 75–92 days to fruiting, and 79–92 days to harvest, depending on formula (S1, Table 2, p. 6). That is slower than the video's ~6 weeks for lion's mane and chestnut but is a different species. Nothing in the sources read contradicts the video's oyster at ~3 weeks, but no source I read states a start-to-finish time for oyster on supplemented hardwood.

### 10. Not found

Searched and not located, with terms: "red alder Alnus rubra sawdust mushroom cultivation" (OpenAlex); "Douglas-fir sawdust mushroom cultivation substrate western Oregon" (OpenAlex); "wood pellets as substrate for mushroom cultivation" (OpenAlex); "Douglas fir sawdust Pleurotus" (OpenAlex). Also not found: peer-reviewed fuel-pellet binder data; an oyster dose-response on oak; any OSU Extension publication with substrate recipes or rates. OSU Extension's mushroom material located was EM9364 (reishi/outdoor, general practice only), the "Mushroom Producers Network" article, and the "Cultivating Shiitake Mushrooms" podcast episode — the latter two were not read in full and no numbers from them are used.

## Recommendation

### Baseline recipe for the first trial (one 10-lb block)

All percentages are of dry weight unless noted. Ranges are the acceptable test window; the point value is the middle of what the sources support.

| Component | Point value | Test range | Evidence | Why |
|---|---|---|---|---|
| Oak (or hardwood) sawdust, dry basis | 79% | 75–85% | [P] S2 Table 2 notes (79%); S1 (80%) | Base material; oak measured at 0.48% N, C/N 109.8 (S1 Table 1) |
| Supplement, dry basis | 20% | 15–25% | [P] S1 20%; S2 20%; S5 8:2 by volume | 20% is the only rate replicated across hardwood papers |
| Supplement choice for trial 1 | Wheat bran | Wheat bran vs soybean hulls vs ground oat pellet | [P] S2 (80.6% vs 56.1% BE); [C] oat pellet untested | Biggest measured lever; oat pellets are the owner's actual material |
| Gypsum, dry basis | 1% | 0.5–2% | [P] S2 Table 2 notes (1%) | Standard calcium conditioner; 5–10% by volume in S4 is a different unit |
| Moisture, wet basis | 65% | 63–68% | [P] S2 64%; S5 61–63%; S1 60–70% | Three papers overlap at 63–64% |
| Water to add per 10-lb block | 6.2 lb | 6.0–6.5 lb | arithmetic from above | Assumes ~8% moisture in pellets (S1 measured 8.73%) |
| Spawn rate, wet weight | 5% (0.5 lb per block) | 2–5% | [P] S3 5%; S2 4%; S1 2% | Video's 0.5–1.7% is below all three |
| Sterilization | Not specified by any source read | — | — | The video does not state it and neither did the papers I read in usable detail |
| Incubation temperature | 20–23 °C | — | [P] S1 20–22 °C; S3 23 °C | Video's 81 °F (27 °C) is warmer than these; warm blocks self-heat |
| Fruiting temperature | 16–18 °C | — | [P] S1 16 °C; S2 17–18 °C; S5 15–16 °C | Consistent across three papers |

For 12 blocks (the video's batch size): about 42 lb of dry mix in total — 33 lb sawdust, 8.4 lb supplement, and 0.42 lb (about 7 oz) gypsum at 1% — plus about 75 lb of water, and 6 lb of spawn at 5% of wet weight.

### Test one thing first: supplement type at a fixed 20%

Run three arms of 10 blocks each, same spawn lot, same moisture, same room: (a) 20% wheat bran, (b) 20% ground oat pellets, (c) 20% soybean hulls. Weigh every flush separately and compute BE per block.

Why this one: it is the only variable in the whole lane with a measured 24-point spread (S2), it directly tests the owner's actual material (oat pellets) against a researched one, and it carries the contamination trade-off — higher nitrogen feeds *Trichoderma* as readily as it feeds the mushroom. Record every tossed bag against its arm, because a supplement that yields 80% on surviving blocks and loses 1 in 3 to contamination is worse than a 56% supplement that loses none.

Do not test spawn rate, moisture, or hardwood species in the same round. Change one variable at a time, and hold the recipe above fixed until the supplement question is answered.

### What this means for the Chesed recipe

The Chesed mix is directionally right: hardwood sawdust plus a nitrogen supplement at roughly a fifth of the mix, wet to about two-thirds water, is what the papers describe. The two places it departs from documented practice are the spawn rate (much lower, if the "one bag makes 60 blocks" line is taken literally) and the pelletized ingredients (no literature at all). Neither is disqualifying; both are worth measuring before scaling.

## Verification (lead check, 2026-11-25)

The lead re-opened the extracted text of S1 and S2 (extracted PDF text of S1 and S2) and checked the numbers this lane leans on.

| Claim in this lane | Checked against | Result |
|---|---|---|
| Lion's mane BE 80.6% (soybean hulls) vs 56.1% (wheat bran) | S2 Table 8 | VERIFIED |
| S2 moisture 64%, spawn 4% | S2 p. 5 | VERIFIED |
| S1 BE 59.7% oak + 20% wheat bran; spawn 2% (20 g per kg) | S1 Table 3; p. 5 | VERIFIED |
| S2 BE is per block | S2 Table 8 | CORRECTED: S2's BE is the **total of three flushes**. First flush only: soybean hulls 295.7 g, wheat bran 205.7 g per 2 kg bag at 64% moisture (0.72 kg dry), which is **41% and 29% BE**. Chesed harvests one flush (video 11:21), so for a one-flush business the per-block yields in Finding 8 are too high. At 65% moisture a 10-lb block holds 3.5 lb dry, so the first flush alone is about **1.0 lb (wheat bran) to 1.4 lb (soybean hulls)** on S2's lion's mane numbers. The video's ~2 lb from one flush is therefore at or above the first-flush research numbers, not below them. Either their strain or conditions beat S2, or "potentially 120 pounds" (36:01) includes later flushes. Measure it in the trial. |
| "Sterilization: not specified by any source read" | S2 p. 5 | CORRECTED: S2 treated its 2 kg bags with **steam for 24 h at 90 °C** in a pasteurization chamber, then inoculated in a flow hood. That is a long, hot pasteurization, not 121 °C sterilization. It is the closest research-backed method to a low-cost garage steam drum, and it feeds lane S2. |

## Sources

| id | label | citation | link | what was read |
|---|---|---|---|---|
| S1 | [P] | El Sebaaly Z, Nabhan S, Outayek J, Nedelin T, Sassine YN. Mixing oak and eucalyptus sawdusts improves shiitake (Lentinula edodes) yield and nutritional value. PLOS ONE 19(11): e0309787, 19 Nov 2024. doi:10.1371/journal.pone.0309787 | https://doi.org/10.1371/journal.pone.0309787 | Full text, 15 pp: Tables 1, 2, 3; methods (1-kg bags, 60–70% moisture, 2% spawn, 16 °C fruiting) |
| S2 | [P] | Jozífek M, Praus L, Matějka J, Jablonský I, Koudela M. Selenium Uptake by Hericium erinaceus Basidiocarps on Various Substrates and Their Effect on Growth and Yield. Agriculture (MDPI) 2025, 15, 460. doi:10.3390/agriculture15050460 | https://doi.org/10.3390/agriculture15050460 | Full text, 21 pp: Table 2 (substrate composition, N, C/N), Table 8 (yield and BE by supplement), methods (64% moisture, 4% spawn, 1% gypsum) |
| S3 | [P] | Rugolo M, Lechner B, Mansilla R, Mata G, Rajchenberg M. Evaluation of Pleurotus ostreatus basidiomes production on Pinus sawdust and other agricultural and forestry wastes from Patagonia, Argentina. Maderas. Ciencia y tecnología 22(4): 517–526, 2020. doi:10.4067/S0718-221X2020005000410 | https://doi.org/10.4067/S0718-221X2020005000410 | Full text, 10 pp: methods (40% spent beer grain, 75% moisture, 5% wet-weight spawn), Figure 1 BE values, terpene list, unsupplemented pine result |
| S4 | [P] (book chapter) | Zied DC, Savoie J-M, Pardo-Giménez A. Soybean the Main Nitrogen Source in Cultivation Substrates of Edible and Medicinal Mushrooms. In: Soybean and Nutrition, IntechOpen, 2011. doi:10.5772/17692 | https://doi.org/10.5772/17692 | Partial, 22 pp: substrate-material classification (bulky 60–85% volume, concentrates 15–35%, conditioners 5–10%); soybean discussion is mostly Agaricus compost, not sawdust blocks |
| S5 | [P] | Cultural characteristics of Pholiota adiposa according to substrates composition of sawdust medium by bottle cultivation. Journal of Mushrooms 13(1): 21–25, March 2015. doi:10.14480/JM.2015.13.1.21 | https://doi.org/10.14480/JM.2015.13.1.21 | Full text, 5 pp (Korean, with English abstract and tables): Table 1 media ratios, Table 2 pH and C/N, 61–63% moisture, +33% and +12% yield vs oak+rice bran control. Author names not captured from the extraction |
| S6 | [G] | Oregon State University Extension Service. EM9364 (mushroom cultivation, outdoor/reishi). OSU Extension catalog | https://extension.oregonstate.edu/sites/default/files/catalog/auto/EM9364.pdf | Full text, 6 pp: "5-pound blocks made with hardwood sawdust and bran" (p. 1); no species, rate, or moisture numbers |
| S7 | [P] | Milkias E, Dobo B, Ayele S. The effect of substrate and substrate formulation on the yield of Oyster mushroom (Pleurotus ostreatus). Mushroom Research 33(2): 189–198, 2024. doi:10.36036/MR.33.2.2024.155349 | https://doi.org/10.36036/MR.33.2.2024.155349 | Abstract and results (10 pp): BE 101.2% best (maize+sorghum+soybean), 5.2% worst (soybean alone). Agricultural residues, not hardwood |
| S8 | [P] (abstract only) | A first trial to supplement local hardwood sawdust at the first soaking for the cultivation of Shiitake (Lentinula edodes). PeerJ, 2025. doi:10.7717/peerj.18622 | https://doi.org/10.7717/peerj.18622 | Abstract only via OpenAlex — publisher returned a Cloudflare challenge on both fetch paths. Nano-sized supplement (Lithovit-Amino25); no numbers used |
| S9 | [A] | UpFlip. How Much Can You Make Growing Mushrooms?! (Chesed Farms, Walla Walla WA). YouTube | https://www.youtube.com/watch?v=JBvXkwtBWqw | Not re-watched in this lane; figures taken from the breadcrumb list supplied with the task (timestamps 03:05–03:52, 05:09–05:56, 11:21, 18:12–19:11, 23:05–23:18, 25:31, 35:25–36:07) |
