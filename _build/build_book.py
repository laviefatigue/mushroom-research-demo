# Builds the 11-spread "Mushroom Field Log" deck (v004 Field Adventurer Voice).
# Run from repo root:  py _build/build_book.py
# Inputs: source/data/accounts-scored.json, source/data/nw-portland-monthly-normals.csv,
#         research/shopping-list.json, research/portland-market-research.md
import json, math, os, re, csv, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "source", "data")
OUT = os.path.join(ROOT, "book")
os.makedirs(os.path.join(OUT, "data"), exist_ok=True)
E = lambda s: html.escape(str(s), quote=True)

# ------------------------------------------------------------------ sources
SOURCES = [
 ("V", "The Chesed Farms interview (benchmark farm, Walla Walla, WA): UpFlip video with owner Sundown Hazen, \"How Much Can You Make Growing Mushrooms?!\", May 21, 2024. Archived transcript in source/transcript-JBvXkwtBWqw.txt", "https://www.youtube.com/watch?v=JBvXkwtBWqw", "A"),
 ("BWW", "Be Walla Walla article about Chesed Farms, \"Finding Balance in Growth\", April 28, 2025", "https://www.bewallawalla.com/blog/chesed-farms-article", "M"),
 ("OSM", "OpenStreetMap, a free public map: every food business within 16 miles and every market within 25 miles of the NW Portland study hub. Archived copy in source/data/osm-businesses.json", "https://www.openstreetmap.org/", "D"),
 ("CRAWL", "Menu-crawler script that scanned 1,915 local business websites (home page plus up to 3 menu pages each), November 24, 2026. Script: _build/crawl-clues.mjs. Results: source/data/", "https://github.com/laviefatigue/mushroom-research-demo/blob/main/source/data/accounts-scored.json", "D"),
 ("CLIM", "Open-Meteo weather history for NW Portland metro, OR, 1991-2025, monthly averages. Copy in source/data/nw-portland-monthly-normals.csv", "https://open-meteo.com/", "D"),
 ("POP", "Portland metro area population: 2,512,859 people (2020 census), via Wikipedia", "https://en.wikipedia.org/wiki/Portland_metropolitan_area", "G"),
 ("USPOP", "US population: 331,449,281 people (2020 census)", "https://en.wikipedia.org/wiki/2020_United_States_census", "G"),
 ("NASS", "US Department of Agriculture yearly mushroom report (Aug 21, 2025): US farms sold $95 million of gourmet mushrooms, 16.3 million pounds, at $5.83 a pound on average. Only six states are counted; Oregon isn't one", "https://esmis.nal.usda.gov/sites/default/release-files/r781wg03d/cn69p2568/x633h081v/mush0825.txt", "D"),
 ("TERM", "US Department of Agriculture wholesale mushroom prices at big city produce markets, Nov 24, 2026", "https://us.harmanapps.com/crops/mushrooms", "D"),
 ("R", "Portland market field notes (competitors, markets, prices, rules, grow-bag sellers), Nov 24, 2026: research/portland-market-research.md, with 61 sources", "https://github.com/laviefatigue/mushroom-research-demo/blob/main/research/portland-market-research.md", "C"),
 ("BT", "Bridgetown Mushrooms online shop: blue oyster $10-12 a lb, lion's mane $12-14 a lb", "https://bridgetown-mushrooms.com/shop", "C"),
 ("HM", "Harvest Moon Mushrooms price list: chestnut $16, lion's mane $14, pink and yellow oyster $12 a lb", "https://marketspread.com/vendor/43607/harvest-moon-mushrooms/", "C"),
 ("BB", "Brown Bottle Farm, selling to restaurants: 5-lb trays, 10-lb minimum order", "https://www.brownbottlefarm.com/wholesale", "C"),
 ("KJ", "Zupan's grocery page on Kjelsrud (KJ) Mushrooms, and the Portland farmers market directory listing them at Hillsboro and Orenco", "https://www.zupans.com/kjelsrud-mushrooms/", "C"),
 ("HFM", "Hillsboro farmers markets 2026 seller handbook: Orenco $45 a week, downtown $43, Tamarack free if you come every date, $1 million insurance", "https://hillsboromarkets.org/s/2026-Vendor-Handbook.pdf", "C"),
 ("ADL", "Adelante Farmers Market (Forest Grove) seller application: “especially looking for” mushroom sellers (March 2026)", "https://www.adelantefarmersmarket.org/vendorapplication", "C"),
 ("TFM", "Tigard Farmers Market 2026 seller handbook: $45 a week", "https://www.tigardfarmersmarket.org/vendor-info/", "C"),
 ("CMFM", "Cedar Mill Farmers Market 2026 seller list and handbook: $45 a week", "https://cedar-mill-farmers-market.squarespace.com/2026-vendors", "C"),
 ("BFM", "Beaverton Farmers Market seller information: $55-65 a week", "https://www.beavertonfarmersmarket.com/market-vendor-information", "C"),
 ("PFM", "Portland Farmers Market 2026 seller handbook: PSU $60-65 a week; full for 2026", "https://www.portlandfarmersmarket.org/become-a-vendor/", "C"),
 ("WCHO", "Washington County rules for running a business from home (code section 430-63)", "https://www.washingtoncountyor.gov/current-planning/documents/home-occupation-community-development-code-430-63/download?inline", "G"),
 ("WCFEE", "Washington County fee list 2025-26: home business permit $2,188, then $302 a year", "https://washingtoncounty.civicweb.net/document/312257/", "G"),
 ("ODA", "Oregon Department of Agriculture: \"What Can I Do Without a License?\"", "https://www.oregon.gov/oda/food-safety/fs-licensing/Pages/without-license.aspx", "G"),
 ("OSUX", "Oregon State University Extension answer #912998, \"Mushroom Farming From My Home\" (Aug 7, 2025)", "https://ask.extension.org/kb/faq.php?id=912998", "G"),
 ("ORS", "Oregon law ORS 616.683 on farms selling direct to buyers (mushrooms aren't named)", "https://oregon.public.law/statutes/ors_616.683", "G"),
 ("WM", "Oregon scale-license fees: $52 a year for a scale up to 400 lb, from July 2026", "https://www.oregon.gov/oda/agriculture/Documents/Rulemaking/weights_measures_fee_proposed_rules.pdf", "G"),
 ("OSUN", "Oregon State University Extension article on the Pacific Northwest Mushroom Producers Network (Feb 2024)", "https://extension.oregonstate.edu/impact/mushroom-producers-network-provides-mentorship-resource-sharing", "G"),
 ("ST", "Shroom Traders: 10-lb ready-to-grow bag, $30", "https://shroomtraders.com/", "C"),
 ("MMT", "Mushroom Man Tan (Alabama): 10-lb ready-to-grow bag, $40", "https://www.mushroommantan.com/products/10lb-ready-to-fruit-mushroom-block", "C"),
 ("MIDAM", "MidAm Mushrooms (Ohio): 10-lb lion's mane ready-to-grow bag, $20", "https://midammushrooms.myshopify.com/products/10lb-lions-mane-farmer-block", "C"),
 ("NS", "New Seasons Market on Instacart (zip 97229): organic oyster mushrooms $11.99-14.99 a lb", "https://www.instacart.com/store/new-seasons-market/s?k=oyster%20mushrooms", "C"),
 ("ZUP", "Zupan's on Instacart: oyster mushrooms $21.99 a lb", "https://www.instacart.com/store/zupans-markets/s?k=mushrooms", "C"),
 ("DMT", "Dr. MycoTek oyster growing guide: blue 50-64 °F, pearl 59-75 °F, pink 70-86 °F, golden 70-84 °F", "https://drmycotek.com/grow/oyster", "C"),
 ("MGK", "Midwest Grow Kits lion's mane guide: grows best at 60-75 °F", "https://www.midwestgrowkits.com/blogs/growing-tips/how-to-grow-lions-mane-mushrooms-complete-guide", "C"),
 ("EPIC", "Epic Gardening chestnut mushroom guide: 60-70 °F", "https://www.epicgardening.com/chestnut-mushrooms/", "C"),
 ("OG", "Out-Grow guide to grow tents: $150-300 or more", "https://www.out-grow.com/blogs/growing-mushrooms/martha-grow-tent-vs-monotub", "C"),
 ("WB", "Study spreadsheet (05-budget-and-unit-economics.xlsx): materials for one homemade 10-lb bag cost about $5.24", "https://github.com/laviefatigue/mushroom-research-demo/blob/main/05-budget-and-unit-economics.xlsx", "A"),
 ("SHOP", "Field kit shopping list: 36 items with prices and links, checked Nov 26, 2026 (research/research-shopping-list.md; data in research/shopping-list.json). Prices change; items marked unconfirmed are estimates", "https://github.com/laviefatigue/mushroom-research-demo/blob/main/research/research-shopping-list.md", "A"),
]
SRC_IDS = {s[0] for s in SOURCES}

def slide_sources(*refs):
    links = []
    for r in refs:
        if isinstance(r, tuple):
            sid, label = r
        else:
            sid, label = r, r
        assert sid in SRC_IDS, sid
        links.append('<a class="cite" href="#src-%s">%s</a>' % (sid, E(label)))
    return (
        '<footer class="slide-sources">'
        '<span class="src-label">Sources</span>'
        '<span class="src-list">' + '<span class="src-dot" aria-hidden="true">&#183;</span>'.join(links) + '</span>'
        '</footer>'
    )

# ------------------------------------------------------------------ data
acc = json.load(open(os.path.join(DATA, "accounts-scored.json"), encoding="utf-8"))
F = acc["funnel"]; BANDS = acc["bands"]; MARKETS_OSM = acc["markets"]; ACCOUNTS = acc["accounts"]
home = acc["home"]
normals = []
with open(os.path.join(DATA, "nw-portland-monthly-normals.csv"), encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        normals.append({"m": int(row["month"]), "tmax": float(row["tmax_c_mean"]), "tmin": float(row["tmin_c_mean"]), "tmean": float(row["tmean_c_mean"])})

# ------------------------------------------------------------------ ledger
L = {
 "yield": (1.5, ["V", "P2"], "lb per 10-lb bag, first picking only: research gives 1.0-1.4 lb (P2, lion's mane), the video claims ~2 lb (36:01); plan on 1.5 and measure"),
 "contam": (0.10, [], "assumption: share of blocks lost while learning"),
 "own_block": (6.32, ["ORSARE", "WB"], "materials for one homemade 10-lb bag: 2.77 lb oak pellets at $0.675 (ORSARE) = $1.87, 0.70 lb add-in at $1.25 = $0.88, 0.5 lb seed grain at $5 = $2.50, bag $0.58, steam fuel $0.50"),
 "rtf_block": (30.0, ["ST"], "cheapest shipped 10-lb ready-to-fruit block found"),
 "rtf_ship": (10.0, [], "assumption: freight per block; no local supplier found"),
 "chef_price": (9.0, ["TERM", "BT"], "assumption between USDA terminal ~$6/lb and local direct $12/lb; no local wholesale list is published"),
 "direct_price": (13.0, ["BT", "HM"], "blend of local direct prices: oyster $12, lion's mane $14, chestnut $16"),
 "pack": (0.40, [], "assumption: bags, labels per lb"),
 "deliver": (1.00, [], "assumption: fuel and time cost per lb delivered"),
 "stall": (45.0, ["HFM", "TFM", "CMFM"], "weekly 10x10 stall at Orenco, Tigard, Cedar Mill"),
 "market_hours": (6.0, [], "assumption: hours per market day incl. setup"),
 "min_per_lb": (3.0, [], "assumption: harvest, grade, pack minutes per lb"),
 "min_own": (15.0, [], "assumption: hands-on minutes to make one block"),
 "min_rtf": (5.0, [], "assumption: minutes to receive, cut and place one bought block"),
 "fruit_weeks": (1.5, ["V"], "average weeks in the tent (oyster ~1, lion's mane/chestnut ~2; totals 3 and 6 weeks at 25:31)"),
 "inc_weeks": (3.0, ["V"], "average weeks incubating (assumed split of the 3-6 week totals)"),
 "per_tent": (30, [], "assumption: blocks per Martha-style fruiting rack (5 shelves x 6)"),
 "per_rack": (60, [], "assumption: blocks per incubation rack (5 shelves x 12)"),
 "per_run": (8, [], "assumption: 10-lb blocks per steam-drum run"),
 "sqft_rack": (12, [], "assumption: floor per rack incl. aisle"),
 "sqft_work": (100, [], "assumption: mixing, steaming, packing area"),
 "cap_sqft": (600, ["WCHO"], "county home-occupation cap: 600 sq ft or 25% of the dwelling, attached garage counts"),
 "lease_week": (808.0, ["V"], "video's warehouse overhead ~$3,500/month (04:20) / 4.33"),
 "permit_typeI": (2188, ["WCFEE"], "Type I home occupation fee FY2025-26"),
 "permit_renew": (302, ["WCFEE"], "annual renewal"),
 "scale_lic": (52, ["WM"], "ODA scale license, 0-400 lb device, per year"),
 "pop_msa": (2512859, ["POP"], "Portland MSA 2020"),
 "pop_us": (331449281, ["USPOP"], "US 2020"),
 "nass_sales": (95.0e6, ["NASS"], "US specialty mushroom grower sales 2024-25"),
 "nass_price": (5.83, ["NASS"], "US specialty average grower price per lb"),
}
V = lambda k: L[k][0]

def calc(lb, own, chef_share, lease=False):
    y = V("yield") * (1 - V("contam"))
    blocks = math.ceil(lb / y)
    direct = 1 - chef_share
    revenue = lb * (chef_share * V("chef_price") + direct * V("direct_price"))
    bcost = blocks * (V("own_block") if own else V("rtf_block") + V("rtf_ship"))
    stall = V("stall") if direct > 0 else 0
    costs = bcost + lb * (V("pack") + V("deliver")) + stall + (V("lease_week") if lease else 0)
    contrib = revenue - costs
    hours = blocks * (V("min_own") if own else V("min_rtf")) / 60 + lb * V("min_per_lb") / 60 + (V("market_hours") if direct > 0 else 0)
    tents = math.ceil(blocks * V("fruit_weeks") / V("per_tent"))
    racks = math.ceil(blocks * V("inc_weeks") / V("per_rack")) if own else 0
    runs = math.ceil(blocks / V("per_run")) if own else 0
    sqft = (tents + racks) * V("sqft_rack") + (V("sqft_work") if own else 40)
    return dict(lb=lb, blocks=blocks, revenue=revenue, bcost=bcost, costs=costs, contrib=contrib, hours=hours, per_hour=(contrib / hours if hours else 0), tents=tents, racks=racks, runs=runs, sqft=sqft)

# ------------------------------------------------------------------ what to buy (prices checked 2026-11-26)
SHOP = json.load(open(os.path.join(ROOT, "research", "shopping-list.json"), encoding="utf-8"))
SHOP_SKIP = {"pressure-canner", "extra-tents", "extra-racks", "second-drum"}
SHOP_PER = {"per_tent": "tents", "per_rack": "racks", "per_drum": "drums"}
SHOP_FIX = {
 "rtf-blocks": dict(item="First 10 ready-to-grow bags (one 8-pack + 2 single bags)", qty=1, price=144 + 2 * 34.99, per="fixed",
                    note="North Spore lion's mane; other kinds from the second link. Check the bag weight before ordering"),
}
BUY = []
for it in SHOP:
    if it["id"] in SHOP_SKIP:
        continue
    row = dict(id=it["id"], step=it["step"], group=it["group"], item=it["item"], why=it.get("why", ""), qty=it["qty"], per=SHOP_PER.get(it["qty_rule"], "fixed"),
               price=it["unit_price_usd"], vendor=it["vendor"], url=it["url"], alt_url=it.get("alt_url", ""), note=it.get("notes", ""), checked=it.get("price_checked", ""))
    row.update(SHOP_FIX.get(it["id"], {}))
    if it["id"] == "steel-drum":
        canner = next(x for x in SHOP if x["id"] == "pressure-canner")
        row["note"] = "Or skip the drum and burner and buy a pressure canner (Presto 23-qt about $186, All American 925 $500)"
        row["alt_url"] = canner.get("alt_url") or canner["url"]
    BUY.append(row)
BUY.append(dict(id="rtf-freight", step=0, group="spawn", item="Shipping for the ready-to-grow bags", why="No local seller found; the bags ship from out of state",
                qty=1, per="fixed", price=80, vendor="", url="", alt_url="", note="Estimate: $60-100", checked="unverified"))

TIERS = [
 ("T0", "Starter experiment", "Months 0–3", 8, False, 1.0, False, "One tent, bought bags for home trials and chef samples.", ["V"]),
 ("T1", "Small home setup", "Months 3–9", 30, True, 0.5, False, "Homemade bags, one steam drum. Matches Chesed's Year 1.", ["BWW"]),
 ("T2", "Full bay capacity", "Year 2", 80, True, 0.5, False, "Two drums, three tents — still under the 600 sq ft cap.", ["WCHO"]),
 ("T3", "Leased warehouse", "Only after proof", 135, True, 0.5, True, "Chesed's scale today in a $3,500/month building.", ["V"]),
]
STEPNUM = {"T0": "Step 0", "T1": "Step 1", "T2": "Step 2", "T3": "Step 3"}

def _sens(yield_, chef_price):
    old = (L["yield"], L["chef_price"])
    L["yield"] = (yield_,) + old[0][1:]; L["chef_price"] = (chef_price,) + old[1][1:]
    r_ = calc(30, True, 0.5, False)
    L["yield"], L["chef_price"] = old
    return r_
SENS = {"y2": _sens(2.0, 9.0), "p12": _sens(1.5, 12.0), "both": _sens(2.0, 12.0)}

def buy_total(step, counts):
    return sum(r["price"] * (r["qty"] if r["per"] == "fixed" else math.ceil(r["qty"] * counts.get(r["per"], 0))) for r in BUY if r["step"] <= step)

STEP_COUNTS = {}
for key, name, when, lb, own, chef, lease, blurb, src in TIERS[:3]:
    c_ = calc(lb, own, chef, lease)
    STEP_COUNTS[key] = {"tents": c_["tents"], "racks": c_["racks"], "drums": (0 if not own else (1 if key == "T1" else 2))}
cum = {"T0": buy_total(0, STEP_COUNTS["T0"]), "T1": buy_total(1, STEP_COUNTS["T1"]), "T2": buy_total(2, STEP_COUNTS["T2"])}
cost = {"T0": cum["T0"], "T1": cum["T1"] - cum["T0"], "T2": cum["T2"] - cum["T1"]}
EQUIP = {k: [r for r in BUY if r["step"] == i] for i, k in enumerate(["T0", "T1", "T2"])}
tier_rows = []
for key, name, when, lb, own, chef, lease, blurb, src in TIERS:
    r = calc(lb, own, chef, lease)
    r.update(key=key, name=name, when=when, own=own, chef=chef, lease=lease, blurb=blurb, src=src, startup=cum.get(key))
    tier_rows.append(r)

# TAM / SAM / SOM
tam_value = V("nass_sales") / V("pop_us") * V("pop_msa")
tam_lb_week = tam_value / V("nass_price") / 52
indep_rest = 1755
sam25 = BANDS["A"]["25"] + BANDS["B"]["25"]
sam15 = BANDS["A"]["15"] + BANDS["B"]["15"]
som_low_lb = 3 * 5
som_low_rev = som_low_lb * 52 * V("chef_price")
som_high_chef = 5 * 6
som_high_mkt = 20
som_high_lb = som_high_chef + som_high_mkt
som_high_rev = som_high_chef * 52 * V("chef_price") + som_high_mkt * 26 * V("direct_price")

json.dump({"generated": "2026-11-24", "ledger": {k: {"value": v[0], "sources": v[1], "note": v[2]} for k, v in L.items()}, "tiers": tier_rows, "equipment": EQUIP, "tam": {"value": tam_value, "lb_week": tam_lb_week, "sam25": sam25, "sam15": sam15, "som": [som_low_lb, som_high_lb, som_low_rev, som_high_rev]}}, open(os.path.join(OUT, "data", "book-numbers.json"), "w", encoding="utf-8"), indent=1)

money = lambda x: ("-$" if x < 0 else "$") + format(abs(round(x)), ",")
num = lambda x: format(round(x), ",")
MI = lambda km: km * 0.621371
F_ = lambda c: c * 9 / 5 + 32

# ------------------------------------------------------------------ helpers
def window(snip, pat, before=30, after=60):
    s = html.unescape(snip or "").replace("\n", " ")
    m = re.search(pat, s, re.I)
    if not m:
        return s[:140]
    a = max(0, m.start() - before); b = min(len(s), m.end() + after)
    return ("..." if a > 0 else "") + s[a:b].strip() + ("..." if b < len(s) else "")

LOCAL_PAT = r"locally[- ]sourced|local (farms?|growers?|producers?|purveyors|foragers?|ingredients)|farm[- ]to[- ]table|sourced? from (local|nearby|oregon)|oregon[- ]grown|our farmers|partner farms|foraged"
MUSH_PAT = r"mushrooms?|shiitake|maitake|chanterelles?|oyster mushrooms?|lion'?s mane|king trumpet|fungi|morel|porcini"

# ------------------------------------------------------------------ SVG: radial lead map
def svg_map():
    lat0, lon0 = home["lat"], home["lon"]
    kx = 111.32 * math.cos(math.radians(lat0)); ky = 110.57
    S_ = 10.0
    P = lambda la, lo: ((lo - lon0) * kx * S_, -(la - lat0) * ky * S_)
    parts = [
        '<svg class="map" role="img" aria-label="Map of clue-matched food businesses within 16 miles of the NW Portland study center, colored by match tier" viewBox="-270 -270 540 540">',
        '<title>Leads within 16 miles of the study center</title>',
        '<rect x="-270" y="-270" width="540" height="540" class="map-bg"/>'
    ]
    for km, label in ((5, "3 mi"), (10, "6 mi"), (15, "9 mi"), (25, "16 mi")):
        rs = km * S_
        parts.append('<circle cx="0" cy="0" r="%.0f" class="ring"/>' % rs)
        parts.append('<text x="0" y="%.1f" text-anchor="middle" class="ring-l">%s</text>' % (-rs - 5, label))
    towns = [("Hillsboro", 45.530, -122.916), ("Portland", 45.522, -122.659), ("Beaverton", 45.488, -122.812), ("Forest Grove", 45.520, -123.108), ("Tigard", 45.432, -122.769), ("Lake Oswego", 45.417, -122.718), ("Vancouver WA", 45.638, -122.660), ("Sherwood", 45.366, -122.842)]
    for t, cls in (("D", "d"), ("C", "c"), ("B", "b"), ("A", "a")):
        for a in ACCOUNTS:
            if a["tier"] != t or a["lat"] is None or a["km"] > 25.5:
                continue
            x, y = P(a["lat"], a["lon"])
            rr = {"A": 5.5, "B": 4.2, "C": 3.5, "D": 2.6}[t]
            parts.append('<circle cx="%.1f" cy="%.1f" r="%.1f" class="pt %s"><title>%s (%.1f mi, tier %s)</title></circle>' % (x, y, rr, cls, E(a["name"]), MI(a["km"]), t))
    osm = json.load(open(os.path.join(DATA, "osm-businesses.json"), encoding="utf-8"))
    for e in osm["all"]:
        if e["kind"] == "marketplace" and e["km"] is not None and e["km"] <= 25.5 and re.search(r"farm|market", e["name"], re.I) and not re.search(r"Asian|Saigon|Latino|Ethiopian|Europa|Skidmore|Saturday Market|Pulga|Variety", e["name"]):
            x, y = P(e["lat"], e["lon"])
            parts.append('<rect x="%.1f" y="%.1f" width="10" height="10" class="mk" transform="rotate(45 %.1f %.1f)"><title>%s (%.1f mi)</title></rect>' % (x - 5.0, y - 5.0, x, y, E(e["name"]), MI(e["km"])))
    for name, la, lo in towns:
        x, y = P(la, lo)
        if abs(x) < 250 and abs(y) < 250:
            tx = max(-225.0, min(225.0, x))
            parts.append('<text x="%.1f" y="%.1f" class="town">%s</text>' % (tx, y - 10.0, E(name)))
    parts.append('<circle cx="0" cy="0" r="8" class="home"/><text x="13" y="5" class="home-l">CENTER</text>')
    parts.append('<g class="north"><path d="M235 -235 l8 20 l-8 -6 l-8 6z"/><text x="235" y="-242">N</text></g>')
    parts.append('</svg>')
    return "".join(parts)

# ------------------------------------------------------------------ SVG: climate bands
SPECIES_T = [
    ("Blue oyster", 50, 64, "cool"),
    ("Pearl oyster", 59, 75, "pearl"),
    ("Lion's mane", 60, 75, "lm"),
    ("Chestnut", 60, 70, "ch"),
    ("Pink / golden", 70, 86, "hot"),
]
def svg_climate():
    W, H = 820, 360; x0, y0 = 54, 16; pw, ph = 520, 304
    tmin, tmax = 28, 90
    Y = lambda t: y0 + ph - (t - tmin) / (tmax - tmin) * ph
    X = lambda i: x0 + (i + 0.5) * pw / 12
    p = ['<svg class="clim" role="img" aria-label="NW Portland metro monthly outdoor temperatures compared with each mushroom fruiting temperature band" viewBox="0 0 %d %d"><title>Which mushrooms fit which months</title>' % (W, H)]
    for t in range(30, 91, 10):
        p.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" class="grid"/><text x="%d" y="%d" class="ax">%d&#176;F</text>' % (x0, x0 + pw, Y(t), Y(t), x0 - 10, round(Y(t) + 5), t))
    for name, lo, hi, cls in SPECIES_T:
        p.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" class="band %s"/>' % (x0, Y(hi), pw, Y(lo) - Y(hi), cls))
    for n in normals:
        i = n["m"] - 1
        p.append('<line x1="%.1f" x2="%.1f" y1="%.1f" y2="%.1f" class="mm"/>' % (X(i), X(i), Y(F_(n["tmax"])), Y(F_(n["tmin"]))))
        p.append('<circle cx="%.1f" cy="%.1f" r="4.5" class="mean"/>' % (X(i), Y(F_(n["tmean"]))))
        p.append('<text x="%.1f" y="%d" class="ax mid">%s</text>' % (X(i), y0 + ph + 24, "JFMAMJJASOND"[i]))
    ly = 22; lx = x0 + pw + 28
    for name, lo, hi, cls in SPECIES_T:
        p.append('<rect x="%d" y="%d" width="13" height="13" rx="2" class="band %s solid"/><text x="%d" y="%d" class="lg">%s</text><text x="%d" y="%d" class="lg2">%d&#8211;%d&#176;F</text>' % (lx, ly, cls, lx + 20, ly + 11, E(name), lx + 20, ly + 28, lo, hi))
        ly += 46
    p.append('<line x1="%d" x2="%d" y1="%d" y2="%d" class="mm"/><text x="%d" y="%d" class="lg">Avg low to high</text>' % (lx + 6, lx + 6, ly + 4, ly + 18, lx + 20, ly + 15))
    p.append('<circle cx="%d" cy="%d" r="4.5" class="mean"/><text x="%d" y="%d" class="lg">Monthly mean</text>' % (lx + 6, ly + 38, lx + 20, ly + 43))
    p.append("</svg>")
    return "".join(p)

# ------------------------------------------------------------------ SVG: crawl funnel
def svg_funnel():
    steps = [
        ("Food sites within 16 mi", F["namedFood"]),
        ("Independent (no chains)", F["independent"]),
        ("Has a food website", F["withWebsite"]),
        ("Website readable", F["reachable"]),
        ("Matched a clue", F["A"] + F["B"] + F["C"] + F["D"]),
        ("Tier A: local + mushrooms", F["A"]),
    ]
    W = 600; rowh = 46; mx = steps[0][1]
    p = ['<svg class="funnel" role="img" aria-label="Search funnel from 5,080 food businesses down to 39 Tier A leads" viewBox="0 0 %d %d"><title>From every food business to the 39 best leads</title>' % (W, rowh * len(steps) + 8)]
    for i, (lab, v) in enumerate(steps):
        w = max(8, (math.log10(v) / math.log10(mx)) * 235)
        y = i * rowh + 4
        p.append('<rect x="0" y="%d" width="%.1f" height="30" rx="4" class="%s"/><text x="%.1f" y="%d" class="fv">%s</text><text x="%.1f" y="%d" class="fl">%s</text>' % (y, w, "fa" if i == len(steps) - 1 else "fb", w + 12, y + 21, num(v), w + 80, y + 21, E(lab)))
    p.append("</svg>")
    return "".join(p)

# ------------------------------------------------------------------ SVG: crowding bars
CROWD = [
    ("Lion's mane", 6, "absent on grocery shelves"),
    ("Blue / grey oyster", 5, "crowded; grocery $12–22/lb"),
    ("Chestnut", 3, "top local price: $16/lb"),
    ("Golden oyster", 3, ""),
    ("King trumpet", 3, "imported at grocery"),
    ("Pioppino", 3, ""),
    ("Shiitake", 3, "cheap in stores: $8/lb"),
    ("Pink oyster", 2, "summer heat pick"),
    ("Maitake", 2, ""),
]
def svg_crowd():
    W = 610; rh = 38
    p = ['<svg class="crowd" role="img" aria-label="Number of Portland-area growers listing each mushroom species" viewBox="0 0 %d %d"><title>Local grower crowding by species</title>' % (W, rh * len(CROWD) + 8)]
    for i, (name, n, note) in enumerate(CROWD):
        y = i * rh + 4
        w = n * 28
        cls = "hot" if n >= 5 else ("cool" if n <= 2 else "mid")
        p.append('<text x="156" y="%d" class="cl">%s</text><rect x="168" y="%d" width="%d" height="22" rx="4" class="cb %s"/><text x="%d" y="%d" class="cv">%d</text><text x="%d" y="%d" class="cn">%s</text>' % (y + 16, E(name), y, w, cls, 178 + w, y + 16, n, 202 + w, y + 16, E(note)))
    p.append("</svg>")
    return "".join(p)

# ------------------------------------------------------------------ SVG: cost per lb
def svg_cost():
    rows = [
        ("Shroom Traders ($30 + ship)", (V("rtf_block") + V("rtf_ship")) / (V("yield") * (1 - V("contam"))), "hot"),
        ("Mushroom Man Tan ($40 + ship)", (40 + V("rtf_ship")) / (V("yield") * (1 - V("contam"))), "hot"),
        ("MidAm ($20 + ship)", (20 + V("rtf_ship")) / (V("yield") * (1 - V("contam"))), "hot"),
        ("Homemade bag (materials)", V("own_block") / (V("yield") * (1 - V("contam"))), "cool"),
        ("Chef wholesale (modeled)", V("chef_price"), "price"),
        ("Farmers market blend", V("direct_price"), "price"),
        ("Chestnut at market", 16.0, "price"),
    ]
    W = 580; bx = 248; rh = 38; scale = (W - bx - 104) / max(v for _, v, _ in rows)
    p = ['<svg class="costsvg" role="img" aria-label="Cost per pound of mushrooms from bought bags versus homemade bags, compared with selling prices" viewBox="0 0 %d %d"><title>What a pound costs vs what it sells for</title>' % (W, rh * len(rows) + 8)]
    for i, (lab, v, cls) in enumerate(rows):
        y = i * rh + 4
        p.append('<text x="0" y="%d" class="cl2">%s</text><rect x="%d" y="%d" width="%.1f" height="22" rx="4" class="cb %s"/><text x="%.1f" y="%d" class="cv">$%.2f/lb</text>' % (y + 16, E(lab), bx, y, v * scale, cls, bx + 10 + v * scale, y + 16, v))
    p.append("</svg>")
    return "".join(p)

# ------------------------------------------------------------------ load science spreads & sources
exec(open(os.path.join(ROOT, "_build", "science_spreads.py"), encoding="utf-8").read())

# ------------------------------------------------------------------ reusable components
def views(name, panes, label="Show"):
    btns = "".join('<button type="button" role="tab" class="vbtn" aria-selected="%s" data-view="%s" data-key="%s">%s</button>' % ("true" if i == 0 else "false", name, k, E(t)) for i, (k, t, _) in enumerate(panes))
    body = "".join('<div class="vpane" role="tabpanel" data-view="%s" data-key="%s"%s>%s</div>' % (name, k, "" if i == 0 else " hidden", h) for i, (k, _, h) in enumerate(panes))
    return '<div class="views"><div class="vbar" role="tablist" aria-label="%s"><span class="vlab">%s</span>%s</div>%s</div>' % (E(label), E(label), btns, body)

def spread(sid, num_, nav_title, kicker, title, body):
    return (
        '<section class="spread" id="%s" aria-labelledby="%s-h" data-title="%s">'
        '<div class="inner">'
        '<header class="sh"><span class="eyebrow"><span class="ey-num">%02d</span> &#183; %s</span></header>'
        '<h2 id="%s-h">%s</h2>%s'
        '</div></section>'
    ) % (sid, sid, E(nav_title), num_, E(kicker), sid, title, body)

SPECIES_CARDS = [
 ("Blue oyster", "$10–12/lb", 69, "5 growers + grocery", "Nov–Apr (50–64 °F)", "~3 wk", "Easiest to learn, most crowded. Great first trial, tough to stand out.", "cool"),
 ("Pearl oyster", "$10–12/lb", 69, "Crowded oyster tier", "Spring & fall (59–75 °F)", "~3 wk", "Chesed's Year-1 staple; reliable shoulder-season producer.", "pearl"),
 ("Pink / golden", "$12/lb", 75, "2–3 growers", "Jul–Aug (70–86 °F)", "~3 wk", "Heat-tolerant summer pick; sell within 48 hours.", "hot"),
 ("Lion's mane", "$12–14/lb", 84, "6 growers · 0 grocery", "Spring & fall (60–75 °F)", "~6 wk", "Chef favorite, surprisingly absent from local grocery shelves.", "lm"),
 ("Chestnut", "$16/lb", 100, "3 growers (least crowded)", "Spring & fall (60–70 °F)", "~6 wk", "Top price, fewest rivals—tight 6–8 hr harvest window.", "ch"),
]
def species_cards():
    out = []
    for n, pr, pct, co, se, cyc, take, cls in SPECIES_CARDS:
        out.append(
            '<article class="sp %s">'
            '<div class="sp-head"><h3>%s</h3><span class="sp-cycle">%s</span></div>'
            '<div class="sp-price">%s</div>'
            '<div class="pbar-track"><span class="pbar-fill" style="width:%d%%"></span></div>'
            '<div class="sp-meta">'
            '<div><span class="ml">Competition</span><span class="mv">%s</span></div>'
            '<div><span class="ml">Local Season</span><span class="mv">%s</span></div>'
            '</div>'
            '<p class="take">%s</p>'
            '</article>' % (cls, E(n), E(cyc), E(pr), pct, E(co), E(se), E(take))
        )
    return "".join(out)

MKT = [
 ("Orenco Station (Hillsboro)", "2.9", "Sun, Apr–Oct", "$45/wk + $32 app", "KJ Mushrooms (closest rival)", "no", ""),
 ("Tamarack Park (South Hillsboro)", "4.9", "1st Wed, May–Oct", "$0 stall fee if all dates", "No fresh grower", "yes", "First Wednesday evenings May–Oct with zero stall fee if you attend every date."),
 ("Beaverton", "~6", "Sat, Feb–Nov", "$55–65/wk + $25 app", "The Mushroomery (~80 mi away)", "maybe", ""),
 ("Downtown Hillsboro", "6.4", "Sat, Apr–Oct", "$43/wk + $32 app", "KJ Mushrooms, Irie Farm", "no", ""),
 ("Cedar Mill", "Near", "Sat, May–Oct", "$45/wk + $30 app", "Packaged food only (no fresh)", "yes", "Saturday mornings on the west side; no fresh mushroom farm holds a booth."),
 ("Tigard", "10.3", "Sun, May–Oct", "$45/wk + $35 app", "No fresh grower", "yes", "Sunday west-side crowd May–Oct with zero mushroom vendors listed."),
 ("Forest Grove (Adelante)", "~12", "Wed eve, May–Oct", "Fee on application", "Actively seeking mushrooms", "yes", "Wednesday evening market that explicitly asked for mushroom growers in 2026."),
 ("Portland Farmers Market (PSU)", "9.3", "Sat, year-round", "$60–65/wk + fees", "Brown Bottle, Farm & Wild, Mindful", "full 2026", ""),
 ("Hillsdale / Lake Oswego", "10–14", "Sun / Sat", "$43–58/wk", "Harvest Moon / Bridgetown", "waitlist", ""),
]
def mkt_cards():
    out = []
    for n, d_, w, f, v, o, blurb in MKT:
        if o != "yes":
            continue
        dist = ("%s mi drive" % d_) if d_[0].isdigit() or d_[0] == "~" else "West-side hub"
        fee_short = f.split(" + ")[0]
        out.append(
            '<article class="mkc">'
            '<h3>%s</h3>'
            '<div class="mkc-pills">'
            '<span class="pill">%s</span>'
            '<span class="pill amber">%s</span>'
            '<span class="pill sage">Open Slot</span>'
            '</div>'
            '<p>%s</p>'
            '</article>' % (E(n), E(dist), E(fee_short), E(blurb))
        )
    return "".join(out)

def mkt_rows():
    return "".join(
        '<tr class="%s"><th scope="row">%s<small>%s</small></th><td class="n">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
        % ("open" if o == "yes" else "", E(n), E(w), E(d_), E(f), E(v), E(o))
        for n, d_, w, f, v, o, _ in MKT
    )

REPO_BLOB = "https://github.com/laviefatigue/mushroom-research-demo/blob/main/"
REPO_URL = "https://github.com/laviefatigue/mushroom-research-demo"

# ------------------------------------------------------------------ 11 spreads (s00..s10)
S = []

# ---- s00: Cover
def _pipe_ico(kind, aria):
    paths = {
        "vid": '<rect x="2" y="4" width="20" height="16" rx="3" fill="none" stroke="currentColor" stroke-width="1.8"/><polygon points="10,8.5 16,12 10,15.5" fill="currentColor"/>',
        "sci": '<path d="M9 3h6M10 3v5.5L5.5 17a2.5 2.5 0 0 0 2.2 3.7h8.6a2.5 2.5 0 0 0 2.2-3.7L14 8.5V3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><line x1="8" y1="14.5" x2="16" y2="14.5" stroke="currentColor" stroke-width="1.6"/>',
        "map": '<circle cx="12" cy="10" r="3" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 21s7-6.2 7-11a7 7 0 1 0-14 0c0 4.8 7 11 7 11z" fill="none" stroke="currentColor" stroke-width="1.8"/>',
        "math": '<rect x="3" y="12" width="4" height="8" rx="1" fill="currentColor"/><rect x="10" y="7" width="4" height="13" rx="1" fill="currentColor"/><rect x="17" y="3" width="4" height="17" rx="1" fill="currentColor"/>',
        "go": '<circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8.5 12.5l2.3 2.3 4.8-5.2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    }
    return '<svg class="pipe-ico" role="img" aria-label="%s" viewBox="0 0 24 24" style="color:var(--accent-amber)">%s</svg>' % (E(aria), paths[kind])

PIPELINE = (
    '<div class="pipe-grid">'
    '<article class="pipe-card st1"><div class="pipe-top"><span class="pipe-step">01</span>' + _pipe_ico("vid", "The 07:33 Spark") + '</div>'
    '<h3>The 07:33 Spark</h3><p>Caught one local-menu tip and pulled six testable video claims.</p></article>'

    '<article class="pipe-card st2"><div class="pipe-top"><span class="pipe-step">02</span>' + _pipe_ico("sci", "Agentic Search") + '</div>'
    '<h3>Agentic Search</h3><p>Ran parallel OrcForge lanes across 56 papers, laws, and OSU trials.</p></article>'

    '<article class="pipe-card st3"><div class="pipe-top"><span class="pipe-step">03</span>' + _pipe_ico("map", "Automated Recon") + '</div>'
    '<h3>Automated Recon</h3><p>Turned the 07:33 tip into code: crawled 1,735 local menus.</p></article>'

    '<article class="pipe-card st4"><div class="pipe-top"><span class="pipe-step">04</span>' + _pipe_ico("math", "No-Excuse Kit") + '</div>'
    '<h3>No-Excuse Kit</h3><p>Formula-checked the math and linked all 36 starter parts.</p></article>'

    '<article class="pipe-card st5"><div class="pipe-top"><span class="pipe-step">05</span>' + _pipe_ico("go", "DUP Polish") + '</div>'
    '<h3>DUP Polish</h3><p>Blind-reviewed the research dump into a calm 11-spread field log.</p></article>'
    '</div>'
)

OBJECTIVE = (
    '<div class="objective">'
    '<div><span class="kl">The Spark</span><p>&#8220;Look for statements that say they value local products&#8221; (07:33) &#8212; how hard could growing mushrooms actually be?</p></div>'
    '<div><span class="kl">The Process</span><p>Targeted OrcForge agentic search + DUP visual polish, with primary URLs or honest unverified tags on every claim.</p></div>'
    '<div><span class="kl">The Payoff</span><p>A no-excuse ~' + money(round(cum["T0"], -1)) + ' starter playbook: recipes, local leads, rules, and gear verified &#8212; only thing left is you.</p></div>'
    '</div>'
)

COVER_FOOT = (
    '<div class="cover-foot">'
    '<p><b>Field Verdict:</b> The video&#39;s workflow holds up with three science fixes&#8212;real margins unlock with homemade bags, chestnut, and lion&#39;s mane.</p>'
    '<a class="more-link" href="#s10" data-go="s10">Browse all ' + str(len(SOURCES)) + ' trail sources &#8594;</a>'
    '</div>'
)

S.append(spread("s00", 0, "Field Log", "FIELD LOG", "One YouTube line, chased into a no-excuse playbook",
 '<p class="lede">At 07:33 in a mushroom farm interview, the grower drops one tip: if a restaurant says they buy local, that&#39;s your customer. I used targeted agentic research to see how far that single clue goes.</p>'
 + PIPELINE + OBJECTIVE + "<!--ROADMAP-->" + COVER_FOOT
 + slide_sources(("V", "V 07:33"), "P2", "ORSARE", "OSM", "CRAWL", "HM", "R", "WCHO", "SHOP")))

# ---- s01: Species & Bags
S.append(spread("s01", 1, "Species & Bags", "THE BIOLOGY", "Five mushrooms, one bag &#8212; and a surprising price gap",
 '<p class="lede">All five fruit from the same 10-lb hardwood bag&#8212;local prices, rivals, and seasons decide what is worth chasing.</p>'
 + '<div class="cards5">' + species_cards() + '</div>'
 + growing_workflow_html()
 + slide_sources(("V", "V 03:05"), "BT", "HM", "NS", "DMT", "MGK", "EPIC", "GUELPH", "CORNELL", "BELL", "HB66", "CFR", "LIST")))

# ---- s02: Season Check
S.append(spread("s02", 2, "Season Check", "THE BIOLOGY", "NW Portland seasons pick the crop &#8212; log the air first",
 '<p class="lede">Thirty-five years of local weather swing from 35 &#176;F in winter to 83 &#176;F in August, letting the calendar handle most climate control.</p>'
 + '<div class="chart-panel"><figure>' + svg_climate()
 + '<figcaption>NW Portland metro 1991&#8211;2025 monthly outdoor normals overlaid with species fruiting ranges.</figcaption></figure></div>'
 + '<div class="season-grid">'
 + '<article class="season-card"><span class="season-when">Winter &#183; Nov&#8211;Mar</span><h3>Blue Oyster or Small Heater</h3><p>Unheated winter air fits blue oyster (50&#8211;64 &#176;F); a small tent heater unlocks pearl and lion&#39;s mane.</p></article>'
 + '<article class="season-card peak"><span class="season-when">Spring &amp; Fall &#183; Peak</span><h3>Chestnut &amp; Lion&#39;s Mane</h3><p>Prime 60&#8211;75 &#176;F windows match the highest-margin chef varieties with minimal climate spend.</p></article>'
 + '<article class="season-card hot"><span class="season-when">Summer &#183; Jul&#8211;Aug</span><h3>Pink &amp; Golden Oyster</h3><p>Heat-loving summer crop (70&#8211;86 &#176;F) handles heat waves without cooling the whole space.</p></article>'
 + '</div>'
 + '<div class="callout band"><b>First field move before buying gear:</b> drop a $20 temp-and-humidity logger in the space for two weeks so controls nudge real air, not guesses.</div>'
 + slide_sources("CLIM", "DMT", "MGK", "EPIC")))

# ---- s03: Video vs. Science (Showstopper!)
S.append(spread("s03", 3, "Video vs. Science", "THE BIOLOGY", "Three big catches when university science met the video",
 '<p class="lede">The YouTube tour gave a solid garage blueprint&#8212;university papers and Oregon trials caught three outcome-changing gaps.</p>'
 + research_corrections_body()
 + slide_sources(("V", "V 03:05"), ("V", "V 36:01"), "P1", "P2", "P3", "P5", "ORSARE", "PRYOR", "CORNELL", "OSU1", "OSUX", "PNWMPN", "LANE1", "LANE3")))

# ---- s04: Local Crowding
S.append(spread("s04", 4, "Local Crowding", "THE TERRITORY", "Room for a micro-farm &#8212; just skip crowded blue oysters",
 '<p class="lede">Mapping local growers revealed real metro appetite&#8212;and a wide-open lane where almost nobody is focused.</p>'
 + '<div class="tam">'
 + '<div class="ring1"><span class="k">Metro Demand &#183; Est.</span><b>~' + money(round(tam_value, -3)) + '</b><p>~' + num(round(tam_lb_week, -2)) + ' lb/wk across 2.5M metro residents (conservative USDA floor).</p></div>'
 + '<div class="ring2"><span class="k">High-Fit Kitchens</span><b>' + str(sam25) + '</b><p>' + str(sam15) + ' high-fit kitchens sit within 9 miles, plus 4 open west-side markets.</p></div>'
 + '<div class="ring3"><span class="k">Micro-Farm Slice</span><b>15&#8211;50 lb/wk</b><p>' + money(round(som_low_rev, -2)) + '&#8211;' + money(round(som_high_rev, -2)) + '/yr from 3&#8211;5 chefs and one weekly market.</p></div>'
 + '</div>'
 + '<div class="cols">'
 + '<div class="chart-panel"><span class="sec-kicker" style="margin-bottom:12px">LOCAL GROWERS BY SPECIES</span><figure>' + svg_crowd() + '<figcaption>Portland-area farms publishing each species across local directories.</figcaption></figure></div>'
 + '<div class="opening-card">'
 + '<h3>What the Local Recon Found</h3>'
 + '<ul class="opening-list">'
 + '<li><b>Chestnut pays top dollar ($16/lb):</b> highest local price with only 3 listed growers.</li>'
 + '<li><b>Lion&#39;s mane gap on retail shelves:</b> steady chef pull, yet absent at New Seasons and Zupan&#39;s.</li>'
 + '<li><b>Four open west-side markets:</b> Tigard, Tamarack, Cedar Mill, and Forest Grove lack a fresh mushroom booth.</li>'
 + '<li class="avoid"><b>Crowded turf to skip:</b> 5+ farms grow blue oyster, and veteran grower KJ Mushrooms anchors Orenco and Hillsboro.</li>'
 + '</ul></div>'
 + '</div>'
 + slide_sources(("V", "V 08:23"), ("V", "V 25:58"), "NASS", "POP", "USPOP", "OSM", "CRAWL", "R", "HM", "KJ", "NS", "ZUP", "BB", "BWW", "OSUN")))

# ---- s05: Lead Map & Finder
def _lead_rows():
    seen = set(); rows = []
    for a_ in ACCOUNTS:
        key = (a_["name"].lower(), round(a_["km"], 1))
        if key in seen:
            continue
        seen.add(key)
        rows.append({"n": a_["name"], "t": a_["tier"], "k": a_["kind"].replace("_", " "), "c": (a_["cuisine"] or "").replace(";", ", ").replace("_", " "),
                     "m": round(MI(a_["km"]), 1), "w": a_["web"] if a_["web"].startswith("http") else "http://" + a_["web"],
                     "s": ", ".join(x.replace("_", " ").replace("lions mane", "lion's mane") for x in a_["species"]),
                     "l": window(a_["local"], LOCAL_PAT, 30, 60) if a_["local"] else "", "d": window(a_["dish"], MUSH_PAT, 30, 55)})
    return rows
LEADS = _lead_rows()
_kinds = sorted({r_["k"] for r_ in LEADS})
LEAD_FINDER = (
    '<div class="band-lg">'
    '<div class="sec-head"><h3 class="sec-title">Interactive 384-Lead Recon Table</h3>'
    '<span class="sec-note">Closest first &#183; Nov 24, 2026 website quotes &#183; <a href="' + REPO_BLOB + 'accounts-near-garage.csv" target="_blank" rel="noopener noreferrer">Download CSV</a></span></div>'
    '<div class="finder" id="finder">'
    '<div class="fbar">'
    '<label>Match<select data-f="t"><option value="A" selected>Tier A &#183; Best (' + str(F["A"]) + ')</option><option value="AB">Tier A + B &#183; Gourmet (' + str(F["A"] + F["B"]) + ')</option><option value="B">Tier B &#183; Gourmet only (' + str(F["B"]) + ')</option><option value="C">Tier C &#183; Local only (' + str(F["C"]) + ')</option><option value="ABCD">All ' + str(len(LEADS)) + ' matched</option></select></label>'
    '<label>Distance<select data-f="m"><option value="6">Within 6 miles</option><option value="9">Within 9 miles</option><option value="12">Within 12 miles</option><option value="16" selected>Within 16 miles</option></select></label>'
    '<label>Type<select data-f="k"><option value="">All types</option>' + "".join("<option>%s</option>" % E(k_) for k_ in _kinds) + '</select></label>'
    '<label class="grow">Search<input type="search" data-f="q" placeholder="name, cuisine, mushroom…"></label>'
    '<span class="fcount" aria-live="polite"></span></div>'
    '<div class="ftable"><table class="short"><colgroup><col class="cm"><col class="cb"><col><col></colgroup>'
    '<thead><tr><th class="n">Miles</th><th>Business</th><th>Local-sourcing quote</th><th>Mushroom menu clue</th></tr></thead><tbody></tbody></table></div>'
    '<script type="application/json" id="leads-data">' + json.dumps(LEADS, ensure_ascii=False).replace("</", r"</") + '</script></div>'
    '</div>'
)

S.append(spread("s05", 5, "Menu Recon Map", "THE TERRITORY", "1,735 local menus crawled &#8212; 39 standout leads mapped",
 '<p class="lede">Turning the video&#39;s 07:33 tip into code: a custom script mapped every food spot within 16 miles and scanned their live menus for local sourcing and gourmet fungi.</p>'
 + '<div class="map-hero">'
 + '<div class="map-box"><figure>' + svg_map()
 + '<ul class="map-legend">'
 + '<li><span class="dot a"></span>Tier A: local + mushrooms (' + str(F["A"]) + ')</li>'
 + '<li><span class="dot b"></span>Tier B: gourmet (' + str(F["B"]) + ')</li>'
 + '<li><span class="dot c"></span>Tier C: local (' + str(F["C"]) + ')</li>'
 + '<li><span class="dot d"></span>Tier D: plain (' + str(F["D"]) + ')</li>'
 + '<li><span class="mkk"></span>Farmers market</li>'
 + '</ul>'
 + '<figcaption>Rings at 3, 6, 9, and 16 miles. One weekly loop covers ' + str(sam15) + ' high-fit kitchens.</figcaption></figure></div>'
 + '<div>'
 + '<div class="kpis3">'
 + '<div><span class="kl">Mapped</span><b>' + num(F["namedFood"]) + '</b><span>food sites</span></div>'
 + '<div><span class="kl">Matched</span><b>' + num(len(LEADS)) + '</b><span>menu clues</span></div>'
 + '<div><span class="kl">Best Leads</span><b>' + str(F["A"]) + '</b><span>' + str(BANDS["A"]["15"]) + ' within 9 mi</span></div>'
 + '</div>'
 + '<div class="chart-panel"><span class="sec-kicker" style="margin-bottom:12px">CRAWL FUNNEL (LOG SCALE)</span><figure>' + svg_funnel()
 + '<figcaption>Minimums only: ' + num(F["unreadableJs"]) + ' JS/PDF menus could not be read automatically.</figcaption></figure></div>'
 + '</div></div>'
 + LEAD_FINDER
 + slide_sources(("V", "V 07:33"), "OSM", "CRAWL")))

# ---- s06: Farmers Markets
S.append(spread("s06", 6, "Farmers Markets", "THE TERRITORY", "Four nearby markets with zero fresh mushroom booths",
 '<p class="lede">Nine local market handbooks revealed four open west-side slots&#8212;stalls run $40&#8211;65/wk plus $1M insurance.</p>'
 + views("mkts", [
     ("open", "Open Slots (4)",
      '<div class="cards4">' + mkt_cards() + '</div>'
      '<div class="callout amber"><b>Crowded turf:</b> Orenco Station and Downtown Hillsboro already have veteran grower KJ Mushrooms holding both slots.</div>'),
     ("all", "All 9 Compared",
      '<div class="finder"><div class="scroll-x"><table class="mk"><thead><tr><th>Market</th><th class="n">Miles</th><th>Cost</th><th>Mushroom sellers now</th><th>Open?</th></tr></thead><tbody>' + mkt_rows() + '</tbody></table></div></div>')
 ], "View")
 + slide_sources("HFM", "TFM", "CMFM", "BFM", "PFM", "ADL", "KJ", "R")))

# ---- s07: Money, Margins & Live Calculator
calc_defaults = {k: L[k][0] for k in L}
_good = V("yield") * (1 - V("contam"))
_rtf_lo = (20 + V("rtf_ship")) / _good; _rtf_hi = (40 + V("rtf_ship")) / _good; _own = V("own_block") / _good

def step_stack_html():
    out = []
    for t in tier_rows:
        net_cls = "bad" if t["contrib"] < 0 else "good"
        hr_txt = (money(t["per_hour"]) + "/hr") if t["contrib"] > 0 else "loss"
        st_txt = money(t["startup"]) if t["startup"] else "lease"
        out.append(
            '<div class="step-row">'
            '<div class="step-title"><b>%s: %s</b><small>%s &#183; %s lb/wk &#183; %s sq ft</small></div>'
            '<div class="step-stat"><span>Startup</span><b>%s</b></div>'
            '<div class="step-stat"><span>Net / wk</span><b class="%s">%s</b></div>'
            '<div class="step-stat"><span>Hourly</span><b class="%s">%s</b></div>'
            '</div>' % (
                STEPNUM[t["key"]], E(t["name"]), E(t["when"]), num(t["lb"]), num(t["sqft"]),
                st_txt, net_cls, money(t["contrib"]), net_cls, hr_txt
            )
        )
    return '<div class="step-stack">' + "".join(out) + '</div>'

CALC_SHELL = (
    '<div class="calc-shell">'
    '<div class="sec-head"><h3 class="sec-title">Interactive Unit-Economics Simulator</h3>'
    '<span class="sec-note">Drag sliders or edit prices to test weekly net, hourly pay, and the 600 sq ft home cap.</span></div>'
    '<div class="calc-grid">'
    '<form class="calc" id="calc">'
    '<label>Pounds / week <output id="o-lb">30 lb</output><input type="range" id="i-lb" min="4" max="150" step="1" value="30"></label>'
    '<label>Grow bags <select id="i-own"><option value="1" selected>Make from scratch ($6.32)</option><option value="0">Buy ready-to-grow</option></select></label>'
    '<label>Share sold to chefs <output id="o-chef">50%</output><input type="range" id="i-chef" min="0" max="100" step="5" value="50"></label>'
    '<label>Chef price ($/lb) <input type="number" id="i-cp" min="1" max="40" step="0.5" value="' + str(V("chef_price")) + '"></label>'
    '<label>Market price ($/lb) <input type="number" id="i-dp" min="1" max="40" step="0.5" value="' + str(V("direct_price")) + '"></label>'
    '<label>Yield / bag (lb) <input type="number" id="i-y" min="0.5" max="5" step="0.1" value="' + str(V("yield")) + '"></label>'
    '<label>Bought bag + ship ($) <input type="number" id="i-rtf" min="5" max="80" step="1" value="' + str(int(V("rtf_block") + V("rtf_ship"))) + '"></label>'
    '<label>Rent building? <select id="i-lease"><option value="0" selected>No &#183; Garage ($0)</option><option value="1">Yes &#183; $3,500/mo</option></select></label>'
    '</form>'
    '<div class="results" aria-live="polite">'
    '<div class="calc-kpis">'
    '<div class="ck-tile"><span>Weekly Net</span><b class="ck-val" id="ck-net">&#8212;</b></div>'
    '<div class="ck-tile"><span>Annual Net</span><b class="ck-val" id="ck-yr">&#8212;</b></div>'
    '<div class="ck-tile"><span>Hourly Pay</span><b class="ck-val" id="ck-hr">&#8212;</b></div>'
    '<div class="ck-tile"><span>Floor Space</span><b class="ck-val" id="ck-sq">&#8212;</b></div>'
    '</div>'
    '<dl id="calc-out"></dl>'
    '<p class="small-note">Assumes 10% bag loss, $1.40/lb pack &amp; delivery, $45 stall when selling direct, and 600 sq ft home cap.</p>'
    '</div></div>'
    '<script type="application/json" id="calc-defaults">' + json.dumps(calc_defaults) + '</script>'
    '</div>'
)

S.append(spread("s07", 7, "Math & Simulator", "THE REALITY CHECK", "Homemade bags make the math work; renting breaks it",
 '<p class="lede">Shipped blocks cost $' + "%.0f&#8211;%.0f" % (_rtf_lo, _rtf_hi) + '/lb harvested&#8212;scratch bags drop materials to ~$' + "%.0f" % _own + '/lb and flip the unit economics.</p>'
 + '<div class="econ-hero">'
 + '<div class="chart-panel"><span class="sec-kicker" style="margin-bottom:14px">COST PER LB: BOUGHT VS. HOMEMADE</span><figure>' + svg_cost()
 + '<figcaption>Includes 10% learning loss. Bought blocks only make sense for a short trial.</figcaption></figure></div>'
 + '<div class="chart-panel"><span class="sec-kicker">4-STEP SCALING LADDER</span>' + step_stack_html()
 + '<p class="small-note">At 2.0 lb/bag &amp; $12 chef price, Step 1 climbs from ' + money(tier_rows[1]["per_hour"]) + '/hr to <b>' + money(SENS["both"]["per_hour"]) + '/hr</b>.</p>'
 + '</div></div>'
 + CALC_SHELL
 + slide_sources(("V", "V 04:20"), ("V", "V 12:00"), "ST", "MMT", "MIDAM", "WB", "BWW", "WCHO", "R", "OSUN")))

# ---- s08: Rules & Field Test
S.append(spread("s08", 8, "Rules & Field Test", "THE REALITY CHECK", "Surprisingly light legal barrier &#8212; and a 90-day field test",
 '<p class="lede">Washington County codes and Oregon ODA rules allow a lean indoor test with minimal permits&#8212;once zoning clears.</p>'
 + '<div class="rules-grid">'
 + '<article class="rule-card"><div class="rule-top"><h3>County Garage</h3><span class="pill sage">$0 Exempt</span></div><ul class="ticks">'
 + '<li><b>Free exempt home business</b> if no customers visit and lot is not zoned farm/forest (otherwise $2,188 permit).</li>'
 + '<li>Keep work indoors (&le;600 sq ft), odor contained, and verify zoning on Intermap first.</li>'
 + '</ul></article>'
 + '<article class="rule-card amber"><div class="rule-top"><h3>Oregon Selling</h3><span class="pill amber">$52 Scale</span></div><ul class="ticks">'
 + '<li><b>Fresh whole only:</b> confirm farm-direct status with ODA in writing before selling.</li>'
 + '<li>Sliced or dried needs a food license; selling by weight requires an NTEP scale ($52/yr).</li>'
 + '</ul></article>'
 + '<article class="rule-card"><div class="rule-top"><h3>Farmers Markets</h3><span class="pill">$1M Policy</span></div><ul class="ticks">'
 + '<li><b>$1M liability policy</b> naming the market &#8212; buy only after acceptance.</li>'
 + '<li>Apply December&#8211;February; Hillsboro inspects new farms before approval.</li>'
 + '</ul></article>'
 + '</div>'
 + '<div class="answer"><span class="stamp">FIELD VERDICT</span><p><b>Worth a ~' + money(round(cum["T0"], -1)) + ', 90-day curiosity test.</b> Validate 3&#8211;5 chef orders on chestnut &amp; lion&#39;s mane and log real yield before spending ~' + money(round(cum["T1"], -1)) + '.</p></div>'
 + '<div class="verdict-grid">'
 + '<div><h3 class="sec-title">90-Day Field Test</h3><div class="phase-list">'
 + '<div class="phase-item"><span class="phase-when">Weeks 0&#8211;2</span><b>3 Calls &amp; Air Logger</b><p>Confirm zoning, ODA written OK, and OSU Extension; log air 14 days.</p></div>'
 + '<div class="phase-item"><span class="phase-when">Weeks 0&#8211;4</span><b>Sound Out ' + str(BANDS["A"]["15"]) + ' Tier-A Kitchens (&le;9 mi)</b><p>Ask chefs desired species, weekly pounds, and realistic price.</p></div>'
 + '<div class="phase-item"><span class="phase-when">Weeks 2&#8211;8</span><b>1-Tent Bench Trial (10 Bought Bags)</b><p>Fruit the top two chef species and deliver fresh sample boxes.</p></div>'
 + '<div class="phase-item"><span class="phase-when">Weeks 6&#8211;12</span><b>First Scratch Steam Batches</b><p>Run 79/20/1 oak + soy hulls + 5% spawn at 194 &#176;F probe-verified core.</p></div>'
 + '<div class="phase-item"><span class="phase-when">Dec &#8211; Feb</span><b>Apply to 4 Open Markets</b><p>Submit forms for Tigard, Tamarack Park, Adelante, and Cedar Mill.</p></div>'
 + '</div></div>'
 + '<div class="card"><h3 style="margin-bottom:14px">Walk-Away Signals</h3><ul class="ticks kill">'
 + '<li><b>Fewer than 3 chefs</b> want a weekly trial order after 15 kitchen conversations.</li>'
 + '<li><b>Over 15% bag loss</b> persists after three probe-monitored steam batches.</li>'
 + '<li><b>Under $15/hr real return</b> at Step 1 on measured yields and chef prices.</li>'
 + '<li><b>Zoning or ODA block</b> prevents exempt indoor growing or fresh direct sales.</li>'
 + '</ul></div>'
 + '</div>'
 + slide_sources(("V", "V 14:16"), "WCHO", "WCFEE", "OSUX", "ORS", "ODA", "WM", "HFM", "TFM", "ADL", "CMFM", "R")))

# ---- s09: What to Buy
VENDOR_SHORT = {
    "Amazon (Solution4Patio 27x19x63 in)": "Amazon (4-tier tent)",
    "Amazon (raydrop 1.7 L)": "Amazon (1.7L fogger)",
    "Amazon search (6-in clip fan + timer outlet)": "Amazon (fan + timer)",
    "Amazon (CO2 air-quality monitor)": "Amazon (CO2 monitor)",
    "Itin Scales (Tor Rey L-EQ-5/10)": "Itin Scales (Tor Rey)",
    "Craigslist Portland / Facebook Marketplace": "Craigslist / FB Market",
    "Oregon Department of Agriculture": "OR Dept. of Agriculture",
    "Craigslist Portland / used": "Craigslist PDX (used)",
    "Amazon search (Bayou Classic 16-in banjo)": "Amazon (Bayou burner)",
    "All American (925)": "All American 925",
    "Walmart search (Sterilite 66 qt)": "Walmart (66-qt tote)",
    "Mushroom Media Online (Unicorn XLS-B 100 ct)": "Mushroom Media (100 bags)",
    "Amazon (Smart Weigh 600 g x 0.1 g)": "Amazon (0.1g scale)",
    "Woot (Lasko ceramic)": "Woot (Lasko heater)",
    "Bear Mountain 100% oak (BBQ/food-grade)": "Bear Mtn 100% Oak",
    "Repeat of step-0 ids": "Repeat Step-0 parts",
    "Repeat of step-1 id incubation-rack": "Repeat Step-1 rack",
    "Repeat of step-1 ids": "Repeat Step-1 drum",
    "Repeat of step-0 id used-fridge": "Repeat Step-0 fridge",
}

def _short_note(s):
    s = (s or "").strip()
    if len(s) <= 84:
        return s
    cut = s.split(". ")[0]
    if 18 <= len(cut) <= 88:
        return cut if cut.endswith(".") else cut + "."
    return s[:80].rsplit(" ", 1)[0].rstrip(" ,;:-") + "…"

def buylist_html():
    steps = [{"value": i, "label": "%s: %s" % (STEPNUM[k], dict((t["key"], t["name"]) for t in tier_rows)[k]), "set": STEP_COUNTS[k]} for i, k in enumerate(["T0", "T1", "T2"])]
    rows = [{"step": r["step"], "item": E(r["item"]), "why": E(r["why"]), "qty": r["qty"], "per": r["per"], "price": r["price"],
             "vendor": E(VENDOR_SHORT.get(r["vendor"], r["vendor"])), "vendor_full": E(r["vendor"]),
             "url": r["url"], "alt": r["alt_url"], "note": E(_short_note(r["note"])), "note_full": E(r["note"]), "checked": r["checked"]} for r in BUY]
    bar = '<label>Start at<select data-bstep>%s</select></label>' % "".join('<option value="%d"%s>%s</option>' % (st["value"], " selected" if st["value"] == 0 else "", E(st["label"])) for st in steps)
    for k, lab in (("tents", "Grow tents"), ("racks", "Incubation racks"), ("drums", "Steam drums")):
        bar += '<label>%s<input type="number" data-bscale="%s" min="0" max="12" step="1" value="%d"></label>' % (lab, k, STEP_COUNTS["T0"][k])
    bar += '<span class="fcount" aria-live="polite"></span>'
    return ('<div class="finder buylist" data-buylist="buy1"><div class="fbar">%s</div><div class="btotals" aria-live="polite"></div>'
            '<div class="ftable"><table class="short"><colgroup><col><col style="width:60px"><col style="width:80px"><col style="width:88px"><col style="width:230px"></colgroup>'
            '<thead><tr><th>What to buy &amp; why</th><th class="n">Qty</th><th class="n">Each</th><th class="n">Total</th><th>Vendor</th></tr></thead><tbody></tbody></table></div>'
            '<script type="application/json" id="buy1-data">%s</script></div>') % (bar, json.dumps({"items": rows, "steps": steps}, ensure_ascii=False).replace("</", r"</"))

S.append(spread("s09", 9, "Field Kit", "THE REALITY CHECK", "Field kit breakdown: ~" + money(round(cum["T0"], -1)) + " to run the first experiment",
 '<p class="lede">Toggle Step 0, 1, or 2 and scale tents, racks, or drums. Nov 26, 2026 spot checks; estimates tagged.</p>'
 + buylist_html()
 + '<p class="small-note">Source the spare fridge and steel drum used. Verify live vendor pricing before ordering (checked Nov 26, 2026).</p>'
 + slide_sources("SHOP", "WM")))

# ---- s10: 56 Verified Sources
def sources_list(lo=0, hi=None):
    items = SOURCES[lo:hi]
    return "".join('<li id="src-%s" value="%d" data-k="%s"><b>%s</b> <i class="tag">%s</i> %s. <a href="%s" target="_blank" rel="noopener noreferrer">%s</a></li>' % (i, lo + k + 1, lab, i, lab, E(t), E(u), E(u)) for k, (i, t, u, lab) in enumerate(items))

SRC_KEY = '<p class="lede">Checked Nov 24&#8211;26, 2026. Tags: <i class="tag">P</i> peer-reviewed &#183; <i class="tag">G</i> gov/university &#183; <i class="tag">D</i> data &#183; <i class="tag">C</i> farm/company &#183; <i class="tag">M</i> news &#183; <i class="tag">A</i> analysis &amp; video (V).</p>'
SRC_FILES = (
    '<div class="src-files"><span class="sec-kicker" style="margin-right:4px">REPO FILES</span>'
    '<a href="' + REPO_BLOB + '01-video-clues.md" target="_blank" rel="noopener noreferrer">01-video-clues.md</a>'
    '<a href="' + REPO_BLOB + '02-plan-rebuilt-from-video.md" target="_blank" rel="noopener noreferrer">02-plan-rebuilt-from-video.md</a>'
    '<a href="' + REPO_BLOB + '03-process-SOP-draft.md" target="_blank" rel="noopener noreferrer">03-process-SOP-draft.md</a>'
    '<a href="' + REPO_BLOB + 'research/portland-market-research.md" target="_blank" rel="noopener noreferrer">portland-market-research.md</a>'
    '<a href="' + REPO_BLOB + 'research/research-shopping-list.md" target="_blank" rel="noopener noreferrer">research-shopping-list.md</a>'
    '<a href="' + REPO_BLOB + 'accounts-near-garage.csv" target="_blank" rel="noopener noreferrer">accounts-near-garage.csv</a>'
    '</div>'
)

def source_spread():
    kinds = [("", "All sources"), ("P", "Peer-reviewed"), ("G", "Gov & university"), ("D", "Data"), ("C", "Farms & companies"), ("M", "News"), ("A", "Analysis & video")]
    counts = {k: sum(1 for x in SOURCES if x[3] == k) for k, _ in kinds if k}
    opts = "".join('<option value="%s">%s%s</option>' % (k, E(t), "" if not k else " (%d)" % counts.get(k, 0)) for k, t in kinds)
    body = (
        SRC_KEY + SRC_FILES
        + '<div class="finder srcf"><div class="fbar"><label>Type<select data-sf="t">' + opts + '</select></label>'
        + '<label class="grow">Search<input type="search" data-sf="q" placeholder="author, topic, URL…"></label>'
        + '<span class="fcount" aria-live="polite"></span></div>'
        + '<div class="ftable"><ol class="sources">' + sources_list(0, None) + '</ol></div></div>'
    )
    return spread("s10", 10, "56 Sources", "TRAIL MARKERS", "%d verified sources &#8212; papers, public records &amp; field data" % len(SOURCES), body)

S.append(source_spread())

# ------------------------------------------------------------------ 3-Part assembly, roadmap & nav
_id = lambda h: re.search(r'<section class="spread" id="([^"]+)"', h).group(1)
_by = {_id(h): h for h in S}
PARTS = [
 ("grow", "The Biology", "THE BIOLOGY", "Species, local seasons &amp; lab checks", ["s01", "s02", "s03"]),
 ("buy", "The Territory", "THE TERRITORY", "Local crowding, menu recon &amp; markets", ["s04", "s05", "s06"]),
 ("plan", "The Reality Check", "THE REALITY CHECK", "Math simulator, rules &amp; field kit", ["s07", "s08", "s09"]),
]
_order = ["s00"] + [x for p in PARTS for x in p[4]] + ["s10"]
assert set(_by.keys()) == set(_order), (set(_by.keys()), set(_order))
_partof = {x: (n, p) for n, p in enumerate(PARTS, 1) for x in p[4]}
_title_of = {k: re.search(r'data-title="([^"]+)"', _by[k]).group(1) for k in _order}
_idx_of = {k: i for i, k in enumerate(_order)}

def _tag(h):
    k = _id(h)
    if k == "s10":
        return h.replace('<section class="spread"', '<section class="spread appx"', 1)
    if k not in _partof:
        return h
    n, p = _partof[k]
    return h.replace('<section class="spread"', '<section class="spread part p%d" data-part="%d"' % (n, n), 1)

def _roadmap():
    cols = []
    for n, p in enumerate(PARTS, 1):
        items = "".join(
            '<li><a href="#%s" data-go="%s"><span><span class="idx">%02d</span>%s</span><i>&#8594;</i></a></li>'
            % (x, x, _idx_of[x], _title_of[x])
            for x in p[4]
        )
        cols.append('<div class="rm p%d"><span class="kl">Part %d</span><h3>%s</h3><p>%s</p><ul class="rm-links">%s</ul></div>' % (n, n, E(p[1]), p[3], items))
    return '<div class="roadmap">%s</div>' % "".join(cols)

S = [_tag(_by[k]).replace("<!--ROADMAP-->", _roadmap()) for k in _order]

titles = re.findall(r'data-title="([^"]+)"', "".join(S))
sids = re.findall(r'<section class="spread[^"]*"[^>]*? id="([^"]+)"', "".join(S))
_pn = {x: n for x, (n, p) in _partof.items()}

def _li(i, sid, t):
    n = _pn.get(sid, 0)
    first = bool(n) and (i == 0 or _pn.get(sids[i - 1], 0) != n)
    return '<li class="p%d%s"><a href="#%s" data-i="%d"><span>%s</span><em>%s</em></a></li>' % (n, " pstart" if first else "", sid, i, ("%02d · PART %d" % (i, n)) if first else "%02d" % i, t)

nav = '<nav class="strip" aria-label="Chapters"><button class="pg" id="prev" aria-label="Previous page">&#8592;</button><ol>' + "".join(_li(i, sid, t) for i, (sid, t) in enumerate(zip(sids, titles))) + '</ol><button class="pg" id="next" aria-label="Next page">&#8594;</button></nav>'

GH_SVG = '<svg role="img" aria-label="GitHub" viewBox="0 0 16 16"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>'
FONTS_HEAD = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
    '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">'
)

CSS = open(os.path.join(ROOT, "_build", "book.css"), encoding="utf-8").read()
JS = open(os.path.join(ROOT, "_build", "book.js"), encoding="utf-8").read()
page = (
    '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="dark">'
    '<title>Mushroom Field Log: Following One YouTube Video Into the Wild</title>' + FONTS_HEAD + '<style>' + CSS + '</style></head><body>'
    '<a class="skip" href="#s00">Skip to the field log</a>'
    '<div class="rail" aria-hidden="true"><i id="rail"></i></div>'
    '<header class="top">'
    '<span class="mark">MF</span>'
    '<span class="brand">MUSHROOM FIELD LOG No. 01<small>A YOUTUBE RABBIT HOLE · NW PORTLAND METRO · NOV 2026</small></span>'
    '<div class="top-meta">'
    '<a class="gh-link" href="' + REPO_URL + '" target="_blank" rel="noopener noreferrer" aria-label="View repository on GitHub">' + GH_SVG + '<span>GitHub</span></a>'
    '<span class="key-hint">&#8592; &#8594; keys</span>'
    '<span class="where" id="where" aria-live="polite"></span>'
    '</div></header>'
    '<div class="book-stage">'
    '<main class="book" id="book" tabindex="-1">' + "".join(S) + '</main>'
    '<div class="scroll-fade" id="scroll-fade" aria-hidden="true" hidden></div>'
    '<button type="button" class="scroll-cue" id="scroll-cue" hidden aria-label="Scroll down for more on this page">Scroll for more &#8595;</button>'
    '</div>'
    + nav + '<script>' + JS + '</script></body></html>'
)
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)

# ------------------------------------------------------------------ checks
errs = []
ids = set(re.findall(r'\bid="([^"]+)"', page))
for c in re.findall(r'href="#src-([^"]+)"', page):
    if "src-" + c not in ids: errs.append("missing source " + c)
for h in re.findall(r'href="#([^"]+)"', page):
    if h not in ids: errs.append("broken anchor #" + h)
for m in re.finditer(r'<(?:script|link|img)\b[^>]*?(?:src|href)="((?:https?:)?//[^"]+)"', page):
    url = m.group(1)
    if not (url.startswith("https://fonts.googleapis.com") or url.startswith("https://fonts.gstatic.com")):
        errs.append("external resource " + url)
if "style.zoom" in page:
    errs.append("style.zoom found")
for svg in re.findall(r"<svg\b[^>]*>", page):
    if 'role="img"' not in svg or "aria-label" not in svg: errs.append("svg a11y " + svg[:60])
if re.search(r"TODO|FIXME|lorem|\{TOTAL\}|NaN|None\b", page): errs.append("placeholder text")
for rel in re.findall(r'href="(\.\./[^"#]+|data/[^"#]+)"', page):
    if not os.path.exists(os.path.normpath(os.path.join(OUT, rel))): errs.append("missing file " + rel)
for bad in ("[[", "file:///", "C:\\Users\\", "D:\\"):
    if bad.lower() in page.lower():
        errs.append("hygiene leak: " + bad)

# Mirror built book to docs/ for GitHub Pages so book/ and docs/ stay byte-identical
DOCS = os.path.join(ROOT, "docs")
os.makedirs(os.path.join(DOCS, "data"), exist_ok=True)
open(os.path.join(DOCS, "index.html"), "w", encoding="utf-8").write(page)
open(os.path.join(DOCS, "data", "book-numbers.json"), "wb").write(
    open(os.path.join(OUT, "data", "book-numbers.json"), "rb").read()
)
open(os.path.join(DOCS, ".nojekyll"), "wb").write(b"")

print("spreads", len(S), "sources", len(SOURCES), "bytes", len(page), "errors", errs if errs else "none")
print("tiers", [(t["key"], t["blocks"], round(t["contrib"]), round(t["hours"], 1), round(t["per_hour"], 1), t["sqft"], t["startup"]) for t in tier_rows])
print("tam", round(tam_value), round(tam_lb_week), "sam", sam25, sam15, "som", som_low_lb, som_high_lb, round(som_low_rev), round(som_high_rev))
