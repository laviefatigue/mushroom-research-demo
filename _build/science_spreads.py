# Science & literature spreads for the 11-slide Mushroom Field Log deck (v004 Field Adventurer Voice).
# Loaded by build_book.py; registers peer-reviewed & extension SOURCES and provides
# airy visual builders for Slide 01 (4-step grow strip) and Slide 03 (Video vs. Research).

SOURCES.extend([
 ("P1", "El Sebaaly and others, \"Mixing oak and eucalyptus sawdusts improves shiitake yield\", PLOS ONE, Nov 2024 (peer-reviewed). Oak sawdust + 20% wheat bran, 2% seed grain, 60-70% water", "https://doi.org/10.1371/journal.pone.0309787", "P"),
 ("P2", "Jozífek and others, lion's mane on oak and beech sawdust with different add-ins, Agriculture (MDPI), 2025 (peer-reviewed). 20% add-in, 1% gypsum, 64% water, 4% seed grain, steamed 24 hours at 194 °F", "https://doi.org/10.3390/agriculture15050460", "P"),
 ("P3", "Rugolo and others, oyster mushrooms on pine and other sawdusts, Maderas, 2020 (peer-reviewed). Plain pine grew no mushrooms", "https://doi.org/10.4067/S0718-221X2020005000410", "P"),
 ("P5", "Chestnut mushroom (Pholiota adiposa) on oak sawdust + rice bran, Journal of Mushrooms, 2015 (peer-reviewed). 61-63% water", "https://doi.org/10.14480/JM.2015.13.1.21", "P"),
 ("OSU1", "Oregon State University Extension, EM 9364: growing mushrooms (mentions 5-pound hardwood sawdust and bran blocks)", "https://extension.oregonstate.edu/sites/default/files/catalog/auto/EM9364.pdf", "G"),
 ("LANE1", "Field science summary: the bag recipe (research-s1-substrate-recipe.md), with published tables and cross-checks", "https://github.com/laviefatigue/mushroom-research-demo/blob/main/research-s1-substrate-recipe.md", "A"),
 ("ORSARE", "Mountain Forage (Southern Oregon), USDA Western SARE farmer grant FW23-422, final report, with OSU Small Farms as advisor. 3-lb bags on oak sawdust pellets, first picking: blue oyster 358 g (no add-in) and 350 g (10% wheat bran), lion's mane 271 g. Food-grade oak pellets cost $0.60-0.75 a lb", "https://projects.sare.org/project-reports/fw23-422/", "G"),
 ("PRYOR", "Whitmore, Coon, Rodriguez, Fisher and Pryor (Oregon State University), oyster mushrooms: the growing mix changed yield by 77%, light color didn't change yield, Horticulturae, Nov 2025 (peer-reviewed)", "https://www.mdpi.com/2311-7524/11/12/1430", "P"),
 ("PNWMPN", "OSU Extension: the Pacific Northwest Mushroom Producers Network, started in 2022 by OSU Metro Small Farms (Heidi Noordijk); join at pnwmpn@gmail.com (Small Farm News, Fall 2025)", "https://extension.oregonstate.edu/impact/mushroom-producers-network-provides-mentorship-resource-sharing", "G"),
 ("LANE3", "Field summary of OSU and university researchers, programs, and grants (research-s3-osu-and-researchers.md), 31 sources", "https://github.com/laviefatigue/mushroom-research-demo/blob/main/research-s3-osu-and-researchers.md", "A"),
 ("CORNELL", "Cornell Small Farms Program, \"Seven Stages of Cultivation\": keep CO2 under 1,000 ppm (oysters 800), change the air every 5-10 minutes, about 21 days to fill a sawdust bag (14 days with seed mixed through, 24 days spread on top)", "https://smallfarms.cornell.edu/resources/methods-of-commercial-mushroom-cultivation-in-the-northeastern-united-states/2-seven-stages-of-cultivation/", "G"),
 ("GUELPH", "University of Guelph thesis: green mold (Trichoderma) survived 140 °F for 21 hours", "https://atrium.lib.uoguelph.ca/server/api/core/bitstreams/fc853756-3f05-40c0-9bc0-785eaeff22b2/content", "P"),
 ("CFR", "US food law 21 CFR 112.2: mushrooms are not on the \"rarely eaten raw\" list, so the federal produce-safety rule can apply", "https://www.law.cornell.edu/cfr/text/21/112.2", "G"),
 ("ODAPSR", "Oregon Department of Agriculture produce-safety brochure: lists mushrooms as covered produce", "https://www.oregon.gov/oda/Documents/Publications/MarketAccess/ProduceSafetyBrochure.pdf", "G"),
 ("HB66", "USDA Agriculture Handbook 66, mushroom chapter: store at 32-34 °F and 95% humidity", "https://permanent.fdlp.gov/gpo66112/www.ba.ars.usda.gov/hb66/mushroom.pdf", "G"),
 ("BELL", "Bellettini and others, \"Factors affecting mushroom Pleurotus\", Saudi Journal of Biological Sciences, 2017 (peer-reviewed): 80-85% humidity and 200-640 lux of light for 8-12 hours while fruiting", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6486501/", "P"),
 ("LIST", "Listeria in mushroom growing rooms: found in 14.3% of samples from king oyster farms (review in Frontiers in Microbiology, 2026); FDA: a 2020 enoki outbreak made 26 people sick", "https://pmc.ncbi.nlm.nih.gov/articles/PMC13111447/", "P"),
 ("LANE2", "Field summary of the growing process: sterilizing, climate, storage, and food safety (research-s2-process-and-climate.md), 28 sources", "https://github.com/laviefatigue/mushroom-research-demo/blob/main/research-s2-process-and-climate.md", "A"),
])
SRC_IDS.update({
 "P1", "P2", "P3", "P5", "OSU1", "LANE1", "ORSARE", "PRYOR", "PNWMPN", "LANE3",
 "CORNELL", "GUELPH", "CFR", "ODAPSR", "HB66", "BELL", "LIST", "LANE2"
})


def growing_workflow_html():
    steps = [
        ("01", "Steam", "194 °F core", "Probe bag centers overnight; green mold survives 140 °F."),
        ("02", "Colonize", "14 days dark", "Mixing grain spawn through cuts wait time from 24 days to 14."),
        ("03", "Fruit", "85% humidity", "Swap tent air every 5–10 minutes to keep CO2 low."),
        ("04", "Chill", "34 °F fridge", "Holds harvest 1–3 weeks; sanitize surfaces against Listeria."),
    ]
    cards = []
    for num_s, title, metric, desc in steps:
        cards.append(
            '<article class="wf-card">'
            '<span class="wf-step">%s &#183; Step</span>'
            '<h4>%s</h4>'
            '<div class="wf-metric">%s</div>'
            '<p>%s</p>'
            '</article>' % (num_s, E(title), E(metric), E(desc))
        )
    return (
        '<div class="band-lg">'
        '<div class="sec-head">'
        '<h3 class="sec-title">Inside the 4-stage grow cycle</h3>'
        '<span class="sec-note">Same rhythm for all five species &#8212; only fruiting temperature shifts.</span>'
        '</div>'
        '<div class="wf-grid">%s</div>'
        '</div>' % "".join(cards)
    )


def _metric_bars(rows, max_val):
    items = []
    for label, val, txt, cls in rows:
        pct = max(6.0, min(100.0, (val / max_val) * 100.0))
        items.append(
            '<div class="bar-row">'
            '<div class="bar-meta"><span class="bar-label">%s</span><span class="bar-val">%s</span></div>'
            '<div class="bar-track"><span class="bar-fill %s" style="width:%.1f%%"></span></div>'
            '</div>' % (E(label), E(txt), cls, pct)
        )
    return '<div class="bar-list">%s</div>' % "".join(items)


def research_corrections_body():
    c1_bars = _metric_bars([
        ("Wheat bran (20%)", 1.96, "1.96 lb", "rust"),
        ("Soy hulls (20%)", 2.82, "2.82 lb", "sage"),
    ], 3.2)

    c2_bars = _metric_bars([
        ("Video claim", 1.1, "1.1%", "rust"),
        ("Research target", 5.0, "5.0%", "sage"),
    ], 6.0)

    c3_bars = _metric_bars([
        ("Safe floor", 1.5, "1.5 lb", "amber"),
        ("OR Lion's mane", 2.0, "2.0 lb", "sage"),
        ("OR Blue oyster", 2.6, "2.6 lb", "sage"),
    ], 3.0)

    deltas = (
        '<div class="delta-grid">'
        '<article class="delta-card">'
        '<div class="delta-kicker"><span class="delta-tag">01 &#183; Protein add-in</span><span class="delta-badge">+44% yield</span></div>'
        '<div class="delta-shift"><span class="from">Oat pellets</span><span class="arr">&#8594;</span><strong class="to">20% soy hulls</strong></div>'
        '<p class="delta-desc">Soy hulls beat bran and oats by 44% across three flushes.</p>'
        + c1_bars +
        '</article>'

        '<article class="delta-card">'
        '<div class="delta-kicker"><span class="delta-tag">02 &#183; Seed rate</span><span class="delta-badge">beats mold</span></div>'
        '<div class="delta-shift"><span class="from">~1% spawn</span><span class="arr">&#8594;</span><strong class="to">5% spawn</strong></div>'
        '<p class="delta-desc">Higher spawn finishes colonization in 14 days before green mold spreads.</p>'
        + c2_bars +
        '</article>'

        '<article class="delta-card">'
        '<div class="delta-kicker"><span class="delta-tag">03 &#183; Safe yield</span><span class="delta-badge amber">safe budget</span></div>'
        '<div class="delta-shift"><span class="from">~2.0 lb/bag</span><span class="arr">&#8594;</span><strong class="to">1.5 lb floor</strong></div>'
        '<p class="delta-desc">Budget 1.5 lb/bag while learning; dialed-in Oregon farms reach 2.0&#8211;2.6 lb.</p>'
        + c3_bars +
        '</article>'
        '</div>'
    )

    formula = (
        '<div class="formula-band">'
        '<div class="sec-head">'
        '<h3 class="sec-title">10-lb Bag Formula</h3>'
        '<span class="sec-note">Dry mix: 79% oak pellets &#183; 20% soy hulls &#183; 1% gypsum</span>'
        '</div>'
        '<div class="formula-bar" role="img" aria-label="10-pound bag formula: 65 percent water (6.5 lb), 28 percent oak hardwood (2.8 lb), 7 percent soy hulls (0.7 lb)">'
        '<div class="fseg water" style="flex:65">Water 65% (6.5 lb)</div>'
        '<div class="fseg oak" style="flex:28">Oak 28% (2.8 lb)</div>'
        '<div class="fseg hulls" style="flex:7">7%</div>'
        '</div>'
        '<div class="formula-legend">'
        '<span><i class="fdot water"></i>Water 65% (6.5 lb)</span>'
        '<span><i class="fdot oak"></i>Oak 28% (2.8 lb)</span>'
        '<span><i class="fdot hulls"></i>Soy Hulls 7% (0.7 lb)</span>'
        '</div>'
        '<p class="formula-note"><b>12-bag batch:</b> 33 lb oak &#183; 8.4 lb hulls &#183; 9 gal water &#183; 6 lb spawn &#183; hardwood only (plain pine fruited zero).</p>'
        '</div>'
    )

    mentors = (
        '<div class="mentors-band">'
        '<div class="sec-head">'
        '<h3 class="sec-title">Oregon Labs, Mentors &amp; Grants</h3>'
        '<span class="sec-note">Field resources backing small Pacific Northwest growers</span>'
        '</div>'
        '<div class="osu-strip">'
        '<div class="osu-card">'
        '<b>OSU Metro Small Farms</b>'
        '<p>Heidi Noordijk leads the free Pacific Northwest Mushroom Producers Network in Washington County.</p>'
        '</div>'
        '<div class="osu-card">'
        '<b>OSU Mushroom Lab</b>'
        '<p>Prof. Barry Pryor&#39;s lab showed substrate mix shifts oyster yield by 77% while light color changed nothing.</p>'
        '</div>'
        '<div class="osu-card">'
        '<b>Western SARE Grants</b>'
        '<p>Two Oregon mushroom farms won $25k USDA SARE grants; Portland&#39;s Food Innovation Center backs dried products.</p>'
        '</div>'
        '</div>'
        '</div>'
    )

    return deltas + formula + mentors
