# Builds the three workbooks for artifacts/farm/mushroom.
# Run:  py _build/build_workbooks.py   (from artifacts/farm/mushroom/)
# Tags: V = from the video (timestamp), O = outside source, A = assumption to replace with a real quote/measurement.
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.workbook.properties import CalcProperties

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BLUE = Font(color="0000CC", bold=True)
BOLD = Font(bold=True)
H1 = Font(bold=True, size=14)
HDR_FILL = PatternFill("solid", fgColor="DDEBF7")
IN_FILL = PatternFill("solid", fgColor="FFF2CC")
OUT_FILL = PatternFill("solid", fgColor="E2EFDA")
WARN_FILL = PatternFill("solid", fgColor="F8CBAD")
WRAP = Alignment(wrap_text=True, vertical="top")
thin = Side(style="thin", color="BBBBBB")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
D = "$"

def header(ws, row, labels, widths=None):
    for i, l in enumerate(labels, 1):
        c = ws.cell(row=row, column=i, value=l)
        c.font = BOLD; c.fill = HDR_FILL; c.alignment = WRAP; c.border = BOX
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w

def calc_on_load(wb):
    wb.calculation = CalcProperties(fullCalcOnLoad=True)

LEGEND = [
    ("Yellow cell, blue text", "An input. Change it to your own number."),
    ("Green cell", "A formula. Don't type over it."),
    ("Tag V", "From the video (timestamp given). https://www.youtube.com/watch?v=JBvXkwtBWqw"),
    ("Tag O", "From an outside source (link given)."),
    ("Tag A", "An assumption. Replace it with a real quote or your own measurement."),
]

class Inputs:
    def __init__(self, ws, start_row):
        self.ws = ws; self.row = start_row; self.addr = {}
    def section(self, title):
        self.row += 1
        c = self.ws.cell(row=self.row, column=1, value=title); c.font = BOLD
        self.row += 1
    def add(self, key, label, value, unit, tag, source, fmt=None):
        ws = self.ws; r = self.row
        ws.cell(row=r, column=1, value=label).alignment = WRAP
        c = ws.cell(row=r, column=2, value=value); c.font = BLUE; c.fill = IN_FILL; c.border = BOX
        if fmt: c.number_format = fmt
        ws.cell(row=r, column=3, value=unit)
        ws.cell(row=r, column=4, value=tag).alignment = Alignment(horizontal="center", vertical="top")
        ws.cell(row=r, column=5, value=source).alignment = WRAP
        self.addr[key] = "Inputs!" + D + "B" + D + str(r)
        self.row += 1
    def __getitem__(self, k): return self.addr[k]

def legend_sheet(wb, title, lines):
    ws = wb.active; ws.title = "Read me"
    ws["A1"] = title; ws["A1"].font = H1
    r = 3
    for l in lines:
        ws.cell(row=r, column=1, value=l).alignment = WRAP; r += 1
    r += 1
    ws.cell(row=r, column=1, value="Legend").font = BOLD; r += 1
    for k, v in LEGEND:
        a = ws.cell(row=r, column=1, value=k)
        if k.startswith("Yellow"): a.fill = IN_FILL; a.font = BLUE
        if k.startswith("Green"): a.fill = OUT_FILL
        ws.cell(row=r, column=2, value=v).alignment = WRAP; r += 1
    ws.column_dimensions["A"].width = 60; ws.column_dimensions["B"].width = 90
    return ws

def L(c): return get_column_letter(c)

# =================================================================== BUDGET + UNIT ECONOMICS
def build_budget():
    wb = Workbook(); calc_on_load(wb)
    legend_sheet(wb, "Startup budget and unit economics per block", [
        "What this is for: what it costs to start, and whether one 10-lb block makes money.",
        "The video gives: $5,000 total garage startup (09:43), ~10-lb blocks (03:52), one grain bag makes 60 blocks and ~120 lb (36:01), so ~2 lb per block; one flush commercially (11:21); 50/50 direct vs wholesale (13:27); seconds at about half of retail (31:26); gross margin per block 50-60% and net ~30% (36:13); warehouse overhead ~$3,500/month (04:20).",
        "The video gives NO price per lb and NO individual equipment prices. Those come from outside sources (tag O) or are assumptions (tag A). Replace them with local quotes before you rely on the totals.",
        "Two ways to get blocks: RTF = buy ready-to-fruit blocks (what the video recommends to start: 06:41, 26:20). IN-HOUSE = make your own blocks (Phase 2).",
        "Sheets: Inputs -> Startup budget -> Unit economics -> Monthly break-even.",
    ])
    ws = wb.create_sheet("Inputs")
    ws["A1"] = "Inputs (change the yellow cells)"; ws["A1"].font = H1
    header(ws, 2, ["Parameter", "Value", "Unit", "Tag", "Source / note"], [52, 12, 14, 6, 95])
    I = Inputs(ws, 2)
    I.section("Yield and quality")
    I.add("yield", "Fresh yield per 10-lb block (first flush only)", 2.0, "lb/block", "V/O", "Video 36:01: 60 blocks -> 'potentially 120 pounds' = 2.0 lb/block. Myers Mushrooms: 'Yields typically 2-3 lbs per block first flush' https://myersmushrooms.com/product/10-5-lb-ready-to-fruit-blocks/", "0.00")
    I.add("contam", "Blocks lost to contamination or failure", 0.10, "share", "A", "Video 23:05: 'contamination happens… it might be an entire batch'. No rate given. 10% is a placeholder until your trial log has real data.", "0%")
    I.add("seconds", "Share of harvest sold as seconds ('Ugly and Tasty')", 0.15, "share", "A", "Video 31:21: seconds sell out within an hour. No share given. 15% is a placeholder.", "0%")
    I.add("shrink", "Unsold or spoiled share of grade-A product", 0.05, "share", "A", "Video 30:15: almost no waste while demand > supply. Waste appeared after scaling.", "0%")
    I.section("Prices (the video gives none, so these are outside sources or assumptions)")
    I.add("ret_oy", "Oyster retail (market, subscription)", 12.0, "$/lb", "O", "Chesed Farms site 2026-11: 2 lb Oyster Mix $22 on sale = $11/lb (https://www.chesedfarms.com/). Out-Grow: retail $12-16/lb (https://www.out-grow.com/blogs/growing-mushrooms/small-scale-mushroom-farming-is-it-worth-it)", "$0.00")
    I.add("whl_oy", "Oyster wholesale (chefs, stores)", 8.0, "$/lb", "O", "Out-Grow: wholesale ~$8-10/lb (same link). Confirm with your chefs.", "$0.00")
    I.add("ret_pr", "Lion's mane / chestnut retail", 16.0, "$/lb", "O", "Video 25:14: lion's mane + chestnut sit in the higher price tier. Out-Grow: lion's mane often $12-20/lb. Chesed 2 lb Chef Mix $25 on sale = $12.50/lb.", "$0.00")
    I.add("whl_pr", "Lion's mane / chestnut wholesale", 11.0, "$/lb", "A", "Not given anywhere. Placeholder; ask chefs.", "$0.00")
    I.add("sec_disc", "Seconds price as share of retail", 0.50, "share", "V", "Video 31:26: 'essentially half off of our regular retail price'.", "0%")
    I.add("dtc", "Share sold direct-to-consumer (rest wholesale)", 0.50, "share", "V", "Video 13:27: 'pretty consistent, just around that 50% mark'. Your model is chefs + markets; set your own share.", "0%")
    I.section("Block cost: buying ready-to-fruit (RTF)")
    I.add("rtf_price", "RTF 10-lb block, before shipping", 20.0, "$/block", "O", "MidAm Mushrooms 10 lb Lion's Mane Farmer Block $20.00, two-week lead time (https://midammushrooms.myshopify.com/products/10lb-lions-mane-farmer-block). Get a local quote.", "$0.00")
    I.add("rtf_ship", "RTF shipping or pickup per block", 2.0, "$/block", "A", "Placeholder.", "$0.00")
    I.section("Block cost: making your own (in-house), recipe from the video, quantities assumed")
    I.add("wet_wt", "Wet block weight", 10.0, "lb", "V", "Video 03:52 / 33:48: ~10-lb blocks.", "0.0")
    I.add("moist", "Target moisture (wet basis)", 0.60, "share", "O", "Supplemented sawdust 60-62% (Bohemian Fungi https://bohemianfungi.com/en/2026/05/04/the-ideal-moisture-content-how-wet-should-your-mushroom-substrate-be/). The video doesn't state moisture.", "0%")
    I.add("supp", "Oat pellets share of dry mix (rest oak pellets)", 0.20, "share", "A", "Video 03:05: oak sawdust pellets + oat pellets. Ratio not given. Outside: 10-20% supplement is the usual sweet spot (Out-Grow https://www.out-grow.com/blogs/growing-mushrooms/mushroom-substrate-recipes-which-yields-the-most). Trial variable.", "0%")
    I.add("spawn_rate", "Grain spawn per block", 0.5, "lb/block", "A", "The video says one grain bag makes 60 blocks (36:01) but doesn't give the bag size. 0.5 lb on a 10-lb block (~5%) is a conservative placeholder. Trial variable.", "0.00")
    I.add("oak_price", "Oak / hardwood fuel pellets", 0.20, "$/lb", "A", "~$8 per 40-lb bag at farm or hardware stores (placeholder, not verified). Must be additive-free hardwood.", "$0.00")
    I.add("oat_price", "Oat (hull) pellets", 1.25, "$/lb", "O", "$49.99 per 40 lb, 100% organic oat hull pellets (https://mushroommediaonline.com/special-fruiting-mix/40-of-100-ORGANIC-Oat-Hull-Pellets-p504955067). Local feed stores may be cheaper. Confirm what Chesed means by 'oat pellets'.", "$0.00")
    I.add("spawn_price", "Grain spawn", 5.0, "$/lb", "A", "~$22.50 CAD per bag at Amelium Farms (https://amelium.ca/products/customize-your-own-10-pack-mixed-box-of-spawn-bags). The video's farm uses The Mycelium Emporium and Mossy Creek (11:50). Get quotes.", "$0.00")
    I.add("bag_price", "Filter-patch grow bag (Unicorn-type)", 0.60, "$/bag", "O", "Unicorn Bags box of 1,000: $438-525 depending on type (https://unicornbags.com/product-category/gusseted-bags/). Small lots cost more. Video 03:12: 'unicorn bag'; the model isn't named.", "$0.00")
    I.add("energy", "Steam / sterilization energy per block", 0.50, "$/block", "A", "Placeholder for propane or electricity. Measure fuel per run in the trial log.", "$0.00")
    I.section("Selling and labor")
    I.add("pack", "Packaging per lb sold", 0.40, "$/lb", "A", "Paper bags or clamshells and labels. Placeholder.", "$0.00")
    I.add("sell", "Selling cost per lb (market fees, fuel, delivery)", 1.00, "$/lb", "A", "Video 38:45: subscription pays for the delivery route. Placeholder.", "$0.00")
    I.add("wage", "Labor value", 20.0, "$/hour", "A", "Set to 0 to see owner-labor-unpaid economics.", "$0.00")
    I.add("min_rtf", "Labor per RTF block (receive, cut, mist, harvest, pack)", 12, "min/block", "A", "Placeholder; time yourself.", "0")
    I.add("min_inh", "Labor per in-house block (mix, fill, sterilize, inoculate, plus RTF steps)", 15, "min/block", "A", "Placeholder; time yourself. This is the input that decides profit. See 'Max labor minutes' on Unit economics. Video: the mixer/bagger 'revolutionized our business' (03:19); 600 block moves/day (33:48).", "0")
    I.section("Overhead (monthly)")
    I.add("oh_garage", "Overhead, garage / home stage", 150.0, "$/month", "A", "Extra electricity, insurance rider, permits. Video 09:38: started in a garage bay.", "$0")
    I.add("oh_wh", "Overhead, leased warehouse stage", 3500.0, "$/month", "V", "Video 04:13-04:27: lease + utilities (mostly electricity) + insurance about $3,500, plus software.", "$0")

    sb = wb.create_sheet("Startup budget")
    sb["A1"] = "Startup budget: lean, in line with the video's $5,000 total garage start (09:43)"; sb["A1"].font = H1
    sb["A2"] = "The video's farm overbuilt (walls, insulation, mini-splits) and says a Martha tent would have done (09:49-10:13). Phase 1 follows its advice: fruiting only, with bought blocks (26:20). Phase 2 adds block-making."
    sb["A2"].alignment = WRAP; sb.merge_cells("A2:H2"); sb.row_dimensions[2].height = 32
    header(sb, 4, ["Phase", "Item", "Qty", "Unit cost", "Total", "Tag", "Source / note", "Video link"], [10, 46, 7, 11, 11, 6, 70, 40])
    items = [
        ("1", "Martha-style grow tent: wire shelf rack + cover + humidifier + fan/timer", 1, 250, "O", "Out-Grow: Martha tent $150-300+ (https://www.out-grow.com/blogs/growing-mushrooms/martha-grow-tent-vs-monotub)", "09:59-10:13 Martha tent"),
        ("1", "Temperature / RH / CO2 meter", 1, 120, "A", "Placeholder. CO2 matters: >1500 ppm suppresses fruiting (https://www.mycoqr.com/guides/mycology-104)", ""),
        ("1", "Ready-to-fruit blocks for the first fruiting trials (2 settings x 10 + spares)", 24, None, "O", "Unit cost = RTF price + shipping from Inputs", "06:41, 24:35 RTF blocks"),
        ("1", "Harvest kit: stackable trays, knife, food scale, labels", 1, 120, "A", "Placeholder", "37:44 trays must stack"),
        ("1", "Cold storage: used fridge + thermometer", 1, 200, "A", "Placeholder. Store near 32-38°F, ~95% RH (USDA Handbook 66, cited by https://yakeclimate.com/resources/articles/humidity-control-techniques-for-indoor-mushroom-cultivation/)", "26:44 keep 'em cool"),
        ("1", "Packaging starter stock (paper bags, 'Ugly and Tasty' stickers)", 1, 80, "A", "Placeholder", "31:21-32:14"),
        ("1", "Market setup: canopy, table, signage", 1, 250, "A", "Placeholder; skip if you start with chefs only", "08:11 markets"),
        ("1", "Licenses, insurance deposit, food-handler or permit fees", 1, 300, "A", "Placeholder. Depends heavily on your state/county.", ""),
        ("2", "Mixing totes (batch of 12 blocks) + bucket scale", 1, 100, "A", "Placeholder", "03:41 totes of 12; 03:22 mixed in totes by hand"),
        ("2", "Atmospheric steam sterilizer: steel drum + rack + burner, DIY", 1, 350, "A", "Placeholder. 10-lb blocks don't fit a home canner well. Steam at 96-100°C is the low-cost route (Arevalo, DIY Mushroom Cultivation; https://zombiemyco.com/blogs/mushrooms/mushroom-substrate-sterilization-is-it-necessary)", "Not shown in the video"),
        ("2", "Core-temperature probe thermometer (leave-in, with alarm)", 2, 35, "A", "Placeholder. The SOP specifies core temperature, not cook time.", ""),
        ("2", "Pressure canner for grain / liquid-culture work (optional; buy spawn instead at first)", 1, 186, "O", "Presto 23-qt $185.99 (https://www.gopresto.com/product/presto-23-quart-pressure-canner-01781)", "11:50 they buy most mycelium"),
        ("2", "Still-air box / clean inoculation station, DIY", 1, 60, "A", "Placeholder", ""),
        ("2", "Impulse bag sealer", 1, 90, "A", "Placeholder", ""),
        ("2", "Filter-patch grow bags, starter lot", 200, None, "O", "Unit cost = bag price from Inputs. A full box of 1,000 is ~$440-525.", "03:12 unicorn bag"),
        ("2", "Oven-dry moisture check: kitchen scale (0.1 g) + baking tray", 1, 30, "A", "Measured moisture, not the squeeze test alone", ""),
        ("2", "Incubation shelving (second wire rack) + small heater/thermostat", 1, 180, "A", "Placeholder", "05:07 incubation room"),
        ("2", "First substrate + spawn stock for in-house trials", 1, 250, "A", "Placeholder", "03:05 oak + oat pellets"),
        ("2", "Label printer or QR stickers + Google Sheet/Form tracking", 1, 60, "A", "Placeholder", "23:18-24:00 QR codes back to liquid culture"),
    ]
    r = 5; first = r
    for ph, item, qty, unit, tag, src, vid in items:
        sb.cell(row=r, column=1, value=ph)
        sb.cell(row=r, column=2, value=item).alignment = WRAP
        q = sb.cell(row=r, column=3, value=qty); q.font = BLUE; q.fill = IN_FILL
        if unit is None:
            if "Ready-to-fruit" in item:
                u = sb.cell(row=r, column=4, value="=" + I["rtf_price"] + "+" + I["rtf_ship"])
            else:
                u = sb.cell(row=r, column=4, value="=" + I["bag_price"])
            u.fill = OUT_FILL
        else:
            u = sb.cell(row=r, column=4, value=unit); u.font = BLUE; u.fill = IN_FILL
        u.number_format = "$#,##0.00"
        t = sb.cell(row=r, column=5, value="=C%d*D%d" % (r, r)); t.fill = OUT_FILL; t.number_format = "$#,##0"
        sb.cell(row=r, column=6, value=tag)
        sb.cell(row=r, column=7, value=src).alignment = WRAP
        sb.cell(row=r, column=8, value=vid).alignment = WRAP
        r += 1
    last = r - 1
    r += 1
    def tot(label, formula):
        nonlocal r
        sb.cell(row=r, column=2, value=label).font = BOLD
        c = sb.cell(row=r, column=5, value=formula); c.fill = OUT_FILL; c.number_format = "$#,##0"; c.font = BOLD
        r += 1
        return "E%d" % (r - 1)
    p1 = tot("Phase 1 total: fruiting only, bought blocks", '=SUMIF(A%d:A%d,"1",E%d:E%d)' % (first, last, first, last))
    p2 = tot("Phase 2 total: add in-house block-making", '=SUMIF(A%d:A%d,"2",E%d:E%d)' % (first, last, first, last))
    gt = tot("Grand total, Phases 1 + 2", "=%s+%s" % (p1, p2))
    sb.cell(row=r, column=2, value="Video reference: entire garage startup (09:43)")
    c = sb.cell(row=r, column=5, value=5000); c.number_format = "$#,##0"; c.font = BLUE; c.fill = IN_FILL
    sb.cell(row=r, column=6, value="V"); vr = "E%d" % r; r += 1
    hd = tot("Headroom vs the video's $5,000 (negative = over)", "=%s-%s" % (vr, gt))
    sb.conditional_formatting.add(hd, CellIsRule(operator="lessThan", formula=["0"], fill=WARN_FILL))
    sb.freeze_panes = "A5"

    ue = wb.create_sheet("Unit economics")
    ue["A1"] = "Unit economics per 10-lb block"; ue["A1"].font = H1
    ue["A2"] = "Each column is one block. Compare the margin rows with the video: gross margin per block 50-60%, net ~30% (36:13)."
    cols = [("Oyster", "RTF"), ("Oyster", "In-house"), ("Lion's mane", "RTF"), ("Lion's mane", "In-house"), ("Chestnut", "RTF"), ("Chestnut", "In-house")]
    header(ue, 4, ["Line"] + [s + "\n" + m for s, m in cols] + ["How it's calculated"], [44] + [13]*6 + [70])
    ue.row_dimensions[4].height = 32
    defs = [
        ("blockcost", "Block cost (materials or purchase)", "$#,##0.00", "RTF = price + shipping. In-house = oak + oat (dry weight from the moisture input) + spawn + bag + energy.", False),
        ("eff_cost", "Cost per successful block (spreads contamination losses)", "$#,##0.00", "Block cost / (1 - contamination). RTF blocks also fail sometimes.", False),
        ("yield", "Fresh lb per successful block", "0.00", "Video: ~2 lb/block (36:01).", False),
        ("lb_A", "Grade-A lb sold", "0.00", "Yield x (1 - seconds) x (1 - shrink)", False),
        ("lb_S", "Seconds lb sold", "0.00", "Yield x seconds share (they sell out: 31:31)", False),
        ("pA", "Blended grade-A price", "$#,##0.00", "DTC share x retail + (1 - DTC share) x wholesale", False),
        ("pS", "Seconds price", "$#,##0.00", "Retail x seconds discount (video: ~half off)", False),
        ("rev", "Revenue per successful block", "$#,##0.00", "", True),
        ("pack", "Packaging", "$#,##0.00", "lb sold x packaging $/lb", False),
        ("gm", "Gross margin $ (revenue - block cost - packaging)", "$#,##0.00", "", True),
        ("gm_pct", "Gross margin %  (video: 50-60%)", "0%", "", True),
        ("labor", "Labor", "$#,##0.00", "minutes x wage / 60, spread over successful blocks", False),
        ("sell", "Selling and delivery", "$#,##0.00", "lb sold x selling $/lb", False),
        ("contrib", "Contribution before overhead", "$#,##0.00", "", True),
        ("contrib_pct", "Contribution %  (video net after everything: ~30%)", "0%", "", True),
        ("be_yield", "Break-even yield for the block cost alone (lb/block)", "0.00", "Lb per block needed just to pay for the block at the blended price. Above 2.0 = trouble.", False),
        ("max_min", "Max labor minutes per block to reach the video's ~30% net (before overhead)", "0.0", "Labor budget per block: (gross margin - selling - 30% x revenue) / (wage per minute, spread over successful blocks). Negative = 30% isn't reachable at these prices, even with free labor.", True),
    ]
    rows = {}
    for i, d in enumerate(defs): rows[d[0]] = 5 + i
    dry = "%s*(1-%s)" % (I["wet_wt"], I["moist"])
    inh_cost = "(%s*(1-%s)*%s+%s*%s*%s+%s*%s+%s+%s)" % (dry, I["supp"], I["oak_price"], dry, I["supp"], I["oat_price"], I["spawn_rate"], I["spawn_price"], I["bag_price"], I["energy"])
    for key, label, fmt, note, bold in defs:
        rr = rows[key]
        a = ue.cell(row=rr, column=1, value=label); a.alignment = WRAP
        if bold: a.font = BOLD
        ue.cell(row=rr, column=8, value=note).alignment = WRAP
        for ci, (sp, m) in enumerate(cols, start=2):
            C = L(ci)
            def R(k): return "%s%d" % (C, rows[k])
            ret = I["ret_oy"] if sp == "Oyster" else I["ret_pr"]
            whl = I["whl_oy"] if sp == "Oyster" else I["whl_pr"]
            mins = I["min_rtf"] if m == "RTF" else I["min_inh"]
            soldfrac = "((1-%s)*(1-%s)*%s+%s*%s)" % (I["seconds"], I["shrink"], R("pA"), I["seconds"], R("pS"))
            f = {
                "blockcost": ("=" + I["rtf_price"] + "+" + I["rtf_ship"]) if m == "RTF" else ("=" + inh_cost),
                "eff_cost": "=%s/(1-%s)" % (R("blockcost"), I["contam"]),
                "yield": "=" + I["yield"],
                "lb_A": "=%s*(1-%s)*(1-%s)" % (R("yield"), I["seconds"], I["shrink"]),
                "lb_S": "=%s*%s" % (R("yield"), I["seconds"]),
                "pA": "=%s*%s+(1-%s)*%s" % (I["dtc"], ret, I["dtc"], whl),
                "pS": "=%s*%s" % (ret, I["sec_disc"]),
                "rev": "=%s*%s+%s*%s" % (R("lb_A"), R("pA"), R("lb_S"), R("pS")),
                "pack": "=(%s+%s)*%s" % (R("lb_A"), R("lb_S"), I["pack"]),
                "gm": "=%s-%s-%s" % (R("rev"), R("eff_cost"), R("pack")),
                "gm_pct": "=IF(%s=0,0,%s/%s)" % (R("rev"), R("gm"), R("rev")),
                "labor": "=%s*%s/60/(1-%s)" % (mins, I["wage"], I["contam"]),
                "sell": "=(%s+%s)*%s" % (R("lb_A"), R("lb_S"), I["sell"]),
                "contrib": "=%s-%s-%s" % (R("gm"), R("labor"), R("sell")),
                "contrib_pct": "=IF(%s=0,0,%s/%s)" % (R("rev"), R("contrib"), R("rev")),
                "be_yield": "=%s/(%s-((1-%s)+%s)*%s)" % (R("eff_cost"), soldfrac, I["shrink"], I["seconds"], I["pack"]),
                "max_min": "=IF(%s=0,\"wage is 0\",(%s-%s-0.3*%s)/(%s/60/(1-%s)))" % (I["wage"], R("gm"), R("sell"), R("rev"), I["wage"], I["contam"]),
            }[key]
            c = ue.cell(row=rr, column=ci, value=f); c.fill = OUT_FILL; c.number_format = fmt
            if bold: c.font = BOLD
    for k in ("gm_pct", "contrib_pct", "contrib", "gm"):
        ue.conditional_formatting.add("B%d:G%d" % (rows[k], rows[k]), CellIsRule(operator="lessThan", formula=["0"], fill=WARN_FILL))
    ue.conditional_formatting.add("B%d:G%d" % (rows["be_yield"], rows["be_yield"]), FormulaRule(formula=["B%d>%s" % (rows["be_yield"], I["yield"])], fill=WARN_FILL))
    rr = 5 + len(defs) + 1
    ue.cell(row=rr, column=1, value="How to read this").font = BOLD
    for n in [
        "Chestnut RTF: check a supplier actually sells it (Myers Mushrooms lists 10-lb chestnut RTF blocks). Same price assumed.",
        "If RTF columns show thin or negative contribution, that matches the video's framing. Buying blocks is the low-overhead way to prove you can fruit, harvest and sell (26:20). It is not where the margin is.",
        "Overhead is not in this sheet. See 'Monthly break-even'.",
        "A block yields only ~2 lb (~$18 of revenue at these prices), so hands-on minutes per block decide profit. The video's farm went from hand-measuring in totes to a mixer/bagger (03:19-03:29). Time every step in the trial phase.",
    ]:
        rr += 1; ue.cell(row=rr, column=1, value=n).alignment = WRAP
        ue.merge_cells(start_row=rr, start_column=1, end_row=rr, end_column=8); ue.row_dimensions[rr].height = 30
    ue.freeze_panes = "B5"

    mb = wb.create_sheet("Monthly break-even")
    mb["A1"] = "Monthly break-even: how many blocks a week cover the overhead?"; mb["A1"].font = H1
    header(mb, 3, ["Line", "Garage stage", "Warehouse stage", "Note"], [50, 16, 16, 70])
    mb["A4"] = "Which unit-economics column to use (1-6: Oyster RTF, Oyster in-house, LM RTF, LM in-house, Chestnut RTF, Chestnut in-house)"
    mb["A4"].alignment = WRAP; mb.row_dimensions[4].height = 45
    for col, v in (("B", 1), ("C", 2)):
        c = mb[col + "4"]; c.value = v; c.font = BLUE; c.fill = IN_FILL
    mb["D4"] = "Default: garage = oyster RTF (Phase 1), warehouse = oyster in-house."
    mb["A5"] = "Contribution per successful block"
    mb["A6"] = "Monthly overhead"
    mb["A7"] = "Blocks per week to break even"
    mb["A8"] = "Lb per week to break even"
    mb["A9"] = "Reference: the video's farm averaged ~135 lb/week (3.5 tons/yr, 12:00)"
    crow = rows["contrib"]
    for col, oh in (("B", I["oh_garage"]), ("C", I["oh_wh"])):
        c = mb[col + "5"]; c.value = "=INDEX('Unit economics'!" + D + "B" + D + str(crow) + ":" + D + "G" + D + str(crow) + ",1," + col + "4)"; c.number_format = "$#,##0.00"; c.fill = OUT_FILL
        c = mb[col + "6"]; c.value = "=" + oh; c.number_format = "$#,##0"; c.fill = OUT_FILL
        c = mb[col + "7"]; c.value = '=IF(%s5<=0,"never (negative contribution)",ROUNDUP(%s6/%s5/4.33,0))' % (col, col, col); c.fill = OUT_FILL; c.font = BOLD
        c = mb[col + "8"]; c.value = '=IF(ISNUMBER(%s7),%s7*%s,"n/a")' % (col, col, I["yield"]); c.fill = OUT_FILL; c.number_format = "0"
    mb["B9"] = round(7000/52); mb["B9"].number_format = "0"
    mb["D7"] = "4.33 weeks per month."
    wb.save(os.path.join(OUT, "05-budget-and-unit-economics.xlsx"))

# =================================================================== SCALING CALCULATOR
def build_scaling():
    wb = Workbook(); calc_on_load(wb)
    legend_sheet(wb, "Scaling-capacity calculator", [
        "Target lb/week -> blocks/week -> rack positions -> racks -> rooms -> sterilization runs, mix batches, spawn and labor.",
        "The block is the fixed unit (10 lb, same recipe). Scaling only changes the counts and the equipment.",
        "From the video: ~10-lb blocks (03:52); totes of 12 blocks per mix batch (03:41); ~2 lb per block (36:01); oysters ~3 weeks and lion's mane / chestnut ~6 weeks start to finish (25:31); one flush (11:21); 600 block moves a day at their scale (33:48); ~3.5 tons a year (12:00).",
        "NOT from the video: how the total time splits between incubation and fruiting, rack sizes, steam-run capacity. These are assumptions (tag A). Replace them with your own measurements.",
    ])
    ws = wb.create_sheet("Inputs")
    ws["A1"] = "Inputs (change the yellow cells)"; ws["A1"].font = H1
    header(ws, 2, ["Parameter", "Value", "Unit", "Tag", "Source / note"], [55, 12, 16, 6, 90])
    I = Inputs(ws, 2)
    I.section("Weekly target (fresh lb sold per week)")
    I.add("t_oy", "Oyster target", 30, "lb/week", "A", "Your number. Video for scale: single-digit lb/week at the start (38:49), 20-30 lb per market early on (08:23), ~135 lb/week average at 3.5 tons/yr (12:00).", "0")
    I.add("t_lm", "Lion's mane target", 15, "lb/week", "A", "Your number.", "0")
    I.add("t_ch", "Chestnut target", 5, "lb/week", "A", "Your number.", "0")
    I.section("Block performance")
    I.add("y_oy", "Oyster yield per block (first flush)", 2.0, "lb/block", "V", "36:01 (~2 lb/block). Replace with your trial average.", "0.00")
    I.add("y_lm", "Lion's mane yield per block", 2.0, "lb/block", "V/O", "36:01; Myers 2-3 lb.", "0.00")
    I.add("y_ch", "Chestnut yield per block", 1.75, "lb/block", "A", "Assumed a little lower. Replace with trial data.", "0.00")
    I.add("contam", "Blocks lost (contamination/failure)", 0.10, "share", "A", "Your trial log replaces this.", "0%")
    I.add("unsold", "Product not sold (spoilage)", 0.05, "share", "A", "", "0%")
    I.section("Cycle times (weeks). Video totals: oyster ~3, LM/chestnut ~6 (25:31). The split is assumed.")
    I.add("inc_oy", "Oyster: incubation", 2.0, "weeks", "A", "Total 3 wk per the video. Oyster colonizes ~75°F (24-25°C) (UF IFAS via Yake).", "0.0")
    I.add("fru_oy", "Oyster: fruiting room (cut to cleared)", 1.0, "weeks", "A", "", "0.0")
    I.add("inc_lm", "Lion's mane: incubation", 4.0, "weeks", "A", "Total 6 wk per the video. Outside: 5-lb blocks colonize in 10-14 days at 70-75°F, so 10-lb blocks take longer (Midwest Grow Kits).", "0.0")
    I.add("fru_lm", "Lion's mane: fruiting room", 2.0, "weeks", "O", "Midwest Grow Kits: 2-3 weeks from cut to harvest.", "0.0")
    I.add("inc_ch", "Chestnut: incubation", 4.0, "weeks", "A", "Total 6 wk per the video.", "0.0")
    I.add("fru_ch", "Chestnut: fruiting room", 2.0, "weeks", "A", "", "0.0")
    I.add("buffer", "Rack slack (empty slots, cleaning, uneven weeks)", 0.15, "share", "A", "", "0%")
    I.section("Equipment capacity")
    I.add("bps_inc", "Blocks per shelf, incubation (packed close)", 12, "blocks", "A", "Measure on your shelves. Incubation can pack tighter.", "0")
    I.add("bps_fru", "Blocks per shelf, fruiting (spaced for mushrooms)", 6, "blocks", "A", "Measure. Mushrooms need space and airflow.", "0")
    I.add("shelves", "Shelves per rack", 5, "shelves", "A", "Typical wire shelving rack.", "0")
    I.add("rpr_inc", "Racks per incubation room / tent", 1, "racks", "A", "Martha tent = 1 rack. Change for a room.", "0")
    I.add("rpr_fru", "Racks per fruiting room / tent", 1, "racks", "A", "Martha tent = 1 rack.", "0")
    I.add("per_run", "Blocks per sterilization run", 8, "blocks", "A", "55-gal steam drum with 10-lb blocks: measure what fits with steam space.", "0")
    I.add("runs_day", "Max sterilization runs per day", 1, "runs/day", "A", "Atmospheric steam is a long cycle (10-12+ h, https://zombiemyco.com/blogs/mushrooms/mushroom-substrate-sterilization-is-it-necessary), so plan 1 per day.", "0")
    I.add("days", "Production days per week", 5, "days", "A", "", "0")
    I.add("batch", "Blocks per mix batch (tote)", 12, "blocks", "V", "03:41: 'we have these totes and we'll make 12 in a batch'.", "0")
    I.add("bps", "Blocks per grain spawn bag", 10, "blocks", "A", "The video says 60 per bag (36:01) without the bag size. 10 per 5-lb bag = 0.5 lb/block. Use your trial rate.", "0")
    I.add("wet", "Wet block weight", 10, "lb", "V", "03:52", "0.0")
    I.add("moist", "Moisture (wet basis)", 0.60, "share", "O", "60-62% for supplemented sawdust (Bohemian Fungi).", "0%")
    I.add("min_blk", "Labor minutes per in-house block (all steps)", 25, "min", "A", "Time yourself.", "0")
    I.add("moves", "Times each block is handled", 6, "moves", "A", "Fill, sterilizer in/out, inoculate, to incubation, to fruiting, out to spent. Video: 600 moves/day (33:48).", "0")

    c = wb.create_sheet("Calculator")
    c["A1"] = "Capacity calculator"; c["A1"].font = H1
    header(c, 3, ["Line", "Oyster", "Lion's mane", "Chestnut", "Total", "Note"], [50, 13, 13, 13, 13, 70])
    sp = [("oy", "B"), ("lm", "C"), ("ch", "D")]
    rowof = {"target": 4, "yld": 5, "bpw": 6, "inc_pos": 7, "fru_pos": 8, "check": 9}
    labels = {"target": "Target lb/week", "yld": "Yield per block (lb)", "bpw": "Blocks to START per week", "inc_pos": "Incubation positions needed", "fru_pos": "Fruiting positions needed", "check": "Check: lb/week produced"}
    notes = {"bpw": "Target / (yield x (1 - contamination) x (1 - unsold)), rounded up", "inc_pos": "Blocks per week x weeks in incubation x (1 + slack)", "fru_pos": "Blocks per week x weeks in fruiting x (1 + slack)", "check": "Should be >= the target"}
    fmts = {"target": "0", "yld": "0.00", "bpw": "0", "inc_pos": "0", "fru_pos": "0", "check": "0.0"}
    keep = (1 - 0)  # placeholder
    for key, rr in rowof.items():
        c.cell(row=rr, column=1, value=labels[key])
        c.cell(row=rr, column=6, value=notes.get(key, "")).alignment = WRAP
        for k, col in sp:
            cell_ = lambda kk: "%s%d" % (col, rowof[kk])
            f = {
                "target": "=" + I["t_" + k],
                "yld": "=" + I["y_" + k],
                "bpw": "=ROUNDUP(%s/(%s*(1-%s)*(1-%s)),0)" % (cell_("target"), cell_("yld"), I["contam"], I["unsold"]),
                "inc_pos": "=ROUNDUP(%s*%s*(1+%s),0)" % (cell_("bpw"), I["inc_" + k], I["buffer"]),
                "fru_pos": "=ROUNDUP(%s*%s*(1+%s),0)" % (cell_("bpw"), I["fru_" + k], I["buffer"]),
                "check": "=%s*%s*(1-%s)*(1-%s)" % (cell_("bpw"), cell_("yld"), I["contam"], I["unsold"]),
            }[key]
            x = c.cell(row=rr, column=ord(col) - 64, value=f); x.fill = OUT_FILL; x.number_format = fmts[key]
        if key != "yld":
            t = c.cell(row=rr, column=5, value="=SUM(B%d:D%d)" % (rr, rr)); t.fill = OUT_FILL; t.number_format = fmts[key]; t.font = BOLD
    r = 11
    c.cell(row=r, column=1, value="Racks, rooms and production").font = BOLD; r += 1
    BPW = "E6"; INC = "E7"; FRU = "E8"
    refs = {}
    def out(key, label, f, fmt, note):
        nonlocal r
        c.cell(row=r, column=1, value=label)
        x = c.cell(row=r, column=5, value=f); x.fill = OUT_FILL; x.number_format = fmt; x.font = BOLD
        c.cell(row=r, column=6, value=note).alignment = WRAP
        refs[key] = "E%d" % r; r += 1
    out("ir", "Incubation racks", "=ROUNDUP(%s/(%s*%s),0)" % (INC, I["bps_inc"], I["shelves"]), "0", "Positions / (blocks per shelf x shelves)")
    out("fr", "Fruiting racks", "=ROUNDUP(%s/(%s*%s),0)" % (FRU, I["bps_fru"], I["shelves"]), "0", "")
    out("iroom", "Incubation rooms / tents", "=ROUNDUP(%s/%s,0)" % (refs["ir"], I["rpr_inc"]), "0", "A Martha tent counts as 1 room")
    out("froom", "Fruiting rooms / tents", "=ROUNDUP(%s/%s,0)" % (refs["fr"], I["rpr_fru"]), "0", "Separate fruiting rooms help if species need different temperatures")
    out("runs", "Sterilization runs per week", "=ROUNDUP(%s/%s,0)" % (BPW, I["per_run"]), "0", "Blocks per week / blocks per run")
    out("sdays", "Sterilizer days needed per week", "=ROUNDUP(%s/%s,0)" % (refs["runs"], I["runs_day"]), "0", "")
    out("ok", "Sterilizer capacity OK?", '=IF(%s<=%s,"OK","ADD A STERILIZER or a bigger one")' % (refs["sdays"], I["days"]), "@", "Compared with production days per week")
    out("mix", "Mix batches (totes of 12) per week", "=ROUNDUP(%s/%s,0)" % (BPW, I["batch"]), "0", "Video: totes of 12 (03:41)")
    out("spawn", "Grain spawn bags per week", "=ROUNDUP(%s/%s,0)" % (BPW, I["bps"]), "0", "")
    out("dry", "Dry substrate per week (lb)", "=%s*%s*(1-%s)" % (BPW, I["wet"], I["moist"]), "0", "Oak + oat pellets combined")
    out("water", "Water per week (gallons)", "=%s*%s*%s/8.34" % (BPW, I["wet"], I["moist"]), "0", "Less any water already in the pellets")
    out("labor", "Labor hours per week (block production)", "=%s*%s/60" % (BPW, I["min_blk"]), "0.0", "Excludes selling and delivery")
    out("moves", "Block moves per production day", "=%s*%s/%s" % (BPW, I["moves"], I["days"]), "0", "Video reference: ~600 a day (33:48)")
    c.conditional_formatting.add(refs["ok"], FormulaRule(formula=['%s<>"OK"' % refs["ok"]], fill=WARN_FILL))
    c.freeze_panes = "B4"

    s = wb.create_sheet("Scenarios")
    s["A1"] = "Quick scenarios: total lb/week split by your species mix"; s["A1"].font = H1
    s["A2"] = "Uses the species mix from your Calculator targets and the same inputs. Change the yellow lb/week targets."
    header(s, 4, ["Total lb/week", "Blocks/week", "Incubation racks", "Fruiting racks", "Steam runs/week", "Spawn bags/week", "Labor h/week", "Note"], [14, 13, 15, 14, 15, 15, 13, 50])
    T = "Calculator!" + D + "E" + D + "4"
    targets = [(10, "Very first chefs"), (25, "One chef + one market"), (50, ""), (100, ""), (135, "Video's farm average: 3.5 tons/yr (12:00)"), (250, "")]
    for i, (t, note) in enumerate(targets):
        rr = 5 + i
        a = s.cell(row=rr, column=1, value=t); a.font = BLUE; a.fill = IN_FILL
        bpw_t, inc_t, fru_t = [], [], []
        for k, col in sp:
            sh = "(Calculator!" + D + col + D + "4/" + T + ")"
            b = "ROUNDUP(" + D + "A%d*%s/(%s*(1-%s)*(1-%s)),0)" % (rr, sh, I["y_" + k], I["contam"], I["unsold"])
            bpw_t.append(b); inc_t.append(b + "*" + I["inc_" + k]); fru_t.append(b + "*" + I["fru_" + k])
        s.cell(row=rr, column=2, value="=" + "+".join(bpw_t)).fill = OUT_FILL
        s.cell(row=rr, column=3, value="=ROUNDUP((%s)*(1+%s)/(%s*%s),0)" % ("+".join(inc_t), I["buffer"], I["bps_inc"], I["shelves"])).fill = OUT_FILL
        s.cell(row=rr, column=4, value="=ROUNDUP((%s)*(1+%s)/(%s*%s),0)" % ("+".join(fru_t), I["buffer"], I["bps_fru"], I["shelves"])).fill = OUT_FILL
        s.cell(row=rr, column=5, value="=ROUNDUP(B%d/%s,0)" % (rr, I["per_run"])).fill = OUT_FILL
        s.cell(row=rr, column=6, value="=ROUNDUP(B%d/%s,0)" % (rr, I["bps"])).fill = OUT_FILL
        g = s.cell(row=rr, column=7, value="=B%d*%s/60" % (rr, I["min_blk"])); g.fill = OUT_FILL; g.number_format = "0"
        s.cell(row=rr, column=8, value=note)
    s["A13"] = "Any steam runs/week above (production days x runs per day) means you need more sterilizer capacity. That is the first equipment step-up when scaling."
    wb.save(os.path.join(OUT, "06-scaling-capacity-calculator.xlsx"))

# =================================================================== TRIAL LOG
def build_trials():
    wb = Workbook(); calc_on_load(wb)
    legend_sheet(wb, "Trial log: one variable at a time", [
        "Rule: each trial changes ONE variable against the current baseline. Everything else stays at the SOP value.",
        "Size: 10 blocks per setting (baseline arm + test arm = 20 blocks). Mix, sterilize and inoculate both arms the same day, from the same spawn lot, in the same run where possible.",
        "Decide in advance: the metric that decides, and the minimum difference that counts. Write both in Trial plan before you start.",
        "Each block gets an ID that traces back to its culture lineage, like the video's farm (QR or date code linking grain bag -> grain jar -> liquid culture, 23:18-24:00).",
        "Suggested order for in-house trials: 1) sterilization core temp/hold -> contamination; 2) moisture; 3) oat share; 4) spawn rate; 5) incubation temperature; 6) fruiting RH/air; 7) harvest timing.",
        "Phase 1 (bought blocks): only fruiting variables make sense: cut style/size, RH setpoint, fan schedule, shelf position, harvest stage.",
        "Sheets: Trial plan -> Block log (one row per block) -> Sterilization runs -> Fruiting climate -> Summary (calculated).",
    ])
    tp = wb.create_sheet("Trial plan")
    cols = ["Trial ID", "Species", "Variable tested", "Baseline value", "Test value", "Blocks per arm", "Deciding metric", "Minimum difference that counts", "Fixed parameters (SOP version)", "Start date", "Decision", "Adopted into SOP version", "Notes"]
    header(tp, 1, cols, [10, 16, 22, 14, 14, 10, 24, 18, 22, 12, 22, 14, 40])
    ex = ["T01", "Oyster (blue)", "Substrate moisture", "60%", "64%", 10, "Grade-A lb per block", "+0.2 lb/block, no rise in contamination", "SOP v0.1", "", "", "", "Example row: overwrite it"]
    for i, v in enumerate(ex, 1): tp.cell(row=2, column=i, value=v)
    sp_list = '"Oyster (blue),Oyster (pearl),Oyster (snow),Lion' + "'" + 's mane,Chestnut,Shiitake,Other"'
    dv_sp = DataValidation(type="list", formula1=sp_list, allow_blank=True)
    dv_var = DataValidation(type="list", formula1='"Sterilization core temp/hold,Substrate moisture,Oat share,Spawn rate,Block weight,Bag type,Incubation temp,Fruiting RH,Fresh air/CO2,Fruiting temp,Cut style/size,Harvest stage,Other"', allow_blank=True)
    tp.add_data_validation(dv_sp); tp.add_data_validation(dv_var)
    dv_sp.add("B2:B200"); dv_var.add("C2:C200")
    tp.freeze_panes = "A2"

    bl = wb.create_sheet("Block log")
    bcols = [
        ("Block ID", 12), ("Trial ID", 8), ("Arm (B=baseline, T=test)", 10), ("Species", 14), ("Culture lineage (LC -> jar -> grain bag)", 22),
        ("Mix date", 11), ("Batch / tote #", 8), ("Oak:oat dry ratio", 9), ("Measured moisture % (oven-dry sample)", 11), ("Wet block weight (lb)", 9),
        ("Spawn lot", 10), ("Spawn weight (lb)", 8), ("Sterilization run ID", 10), ("Inoculation date", 11), ("Incubation temp (°F, avg)", 9),
        ("Date 100% colonized", 11), ("Days to full colonization", 9), ("Contaminated? (Y/N)", 9), ("Contaminant / symptom", 14), ("Day contamination seen", 9),
        ("Moved to fruiting date", 11), ("First pins date", 11), ("Harvest date", 11), ("Grade-A weight (lb)", 9), ("Seconds weight (lb)", 9),
        ("Total weight (lb)", 9), ("Biological efficiency % (fresh / dry substrate)", 11), ("Days inoculation to harvest", 9), ("Notes", 30),
    ]
    header(bl, 1, [a for a, b in bcols], [b for a, b in bcols])
    bl.row_dimensions[1].height = 60
    for r in range(2, 502):
        x = bl.cell(row=r, column=17, value='=IF(AND(ISNUMBER(N%d),ISNUMBER(P%d)),P%d-N%d,"")' % (r, r, r, r)); x.fill = OUT_FILL
        x = bl.cell(row=r, column=26, value='=IF(OR(ISNUMBER(X%d),ISNUMBER(Y%d)),N(X%d)+N(Y%d),"")' % (r, r, r, r)); x.fill = OUT_FILL
        x = bl.cell(row=r, column=27, value='=IF(AND(ISNUMBER(Z%d),ISNUMBER(I%d),ISNUMBER(J%d)),Z%d/(J%d*(1-I%d/100)),"")' % (r, r, r, r, r, r)); x.fill = OUT_FILL; x.number_format = "0%"
        x = bl.cell(row=r, column=28, value='=IF(AND(ISNUMBER(N%d),ISNUMBER(W%d)),W%d-N%d,"")' % (r, r, r, r)); x.fill = OUT_FILL
        for col in (6, 14, 16, 21, 22, 23): bl.cell(row=r, column=col).number_format = "yyyy-mm-dd"
    dv_yn = DataValidation(type="list", formula1='"Y,N"', allow_blank=True); bl.add_data_validation(dv_yn); dv_yn.add("R2:R501")
    dv_arm = DataValidation(type="list", formula1='"B,T"', allow_blank=True); bl.add_data_validation(dv_arm); dv_arm.add("C2:C501")
    dv_sp2 = DataValidation(type="list", formula1=sp_list, allow_blank=True); bl.add_data_validation(dv_sp2); dv_sp2.add("D2:D501")
    dv_m = DataValidation(type="decimal", operator="between", formula1="40", formula2="80", allow_blank=True, showErrorMessage=True, error="Enter moisture as a percent, e.g. 61.5")
    bl.add_data_validation(dv_m); dv_m.add("I2:I501")
    bl.freeze_panes = "B2"

    sr = wb.create_sheet("Sterilization runs")
    scols = [("Run ID", 10), ("Date", 11), ("Method (atmospheric steam / pressure)", 16), ("Blocks loaded", 9), ("Probe position (center of coldest block)", 18),
             ("Time burner on", 10), ("Time core reached target", 10), ("Core target (°F)", 9), ("Max core temp (°F)", 9), ("Minutes held at or above target", 10),
             ("Time burner off", 10), ("Fuel used (lb propane / kWh)", 10), ("Blocks contaminated from this run", 10), ("Contamination % (calc)", 10), ("Notes", 30)]
    header(sr, 1, [a for a, b in scols], [b for a, b in scols]); sr.row_dimensions[1].height = 48
    for r in range(2, 202):
        x = sr.cell(row=r, column=14, value='=IF(AND(ISNUMBER(D%d),D%d>0,ISNUMBER(M%d)),M%d/D%d,"")' % (r, r, r, r, r)); x.fill = OUT_FILL; x.number_format = "0%"
    sr.freeze_panes = "B2"

    fc = wb.create_sheet("Fruiting climate")
    fcols = [("Date", 11), ("Time", 8), ("Room / tent", 10), ("Temp (°F)", 8), ("RH %", 7), ("CO2 ppm", 8), ("Fan schedule", 14), ("Humidifier setting", 12), ("Observations (pins, coral/long stems = CO2 high, dry caps)", 40)]
    header(fc, 1, [a for a, b in fcols], [b for a, b in fcols]); fc.row_dimensions[1].height = 45
    fc.conditional_formatting.add("F2:F2000", CellIsRule(operator="greaterThan", formula=["1000"], fill=WARN_FILL))
    fc.conditional_formatting.add("E2:E2000", CellIsRule(operator="lessThan", formula=["85"], fill=WARN_FILL))
    fc.freeze_panes = "A2"

    sm = wb.create_sheet("Summary")
    sm["A1"] = "Summary by trial and arm (calculated from Block log)"; sm["A1"].font = H1
    sm["A2"] = "Type each Trial ID twice (arm B and arm T) in columns A-B. The rest fills in by itself."
    hcols = ["Trial ID", "Arm", "Blocks logged", "Contaminated", "Contamination %", "Avg days to full colonization", "Avg grade-A lb (clean blocks)", "Avg total lb (clean blocks)", "Avg BE %", "Seconds share", "Avg moisture %", "Difference T - B: grade-A lb"]
    for i, h in enumerate(hcols, 1):
        cc = sm.cell(row=4, column=i, value=h); cc.font = BOLD; cc.fill = HDR_FILL; cc.alignment = WRAP
        sm.column_dimensions[L(i)].width = 14
    sm.row_dimensions[4].height = 45
    def rng(col): return "'Block log'!" + D + col + D + "2:" + D + col + D + "501"
    for r in range(5, 45):
        a = sm.cell(row=r, column=1); a.font = BLUE; a.fill = IN_FILL
        b = sm.cell(row=r, column=2); b.font = BLUE; b.fill = IN_FILL
        A_ = D + "A" + str(r); B_ = D + "B" + str(r)
        crit = "%s,%s,%s,%s" % (rng("B"), A_, rng("C"), B_)
        clean = crit + ',%s,"N"' % rng("R")
        f = {
            3: '=IF(%s="","",COUNTIFS(%s))' % (A_, crit),
            4: '=IF(%s="","",COUNTIFS(%s,%s,"Y"))' % (A_, crit, rng("R")),
            5: '=IF(OR(%s="",N(C%d)=0),"",D%d/C%d)' % (A_, r, r, r),
            6: '=IFERROR(AVERAGEIFS(%s,%s),"")' % (rng("Q"), clean),
            7: '=IFERROR(AVERAGEIFS(%s,%s),"")' % (rng("X"), clean),
            8: '=IFERROR(AVERAGEIFS(%s,%s),"")' % (rng("Z"), clean),
            9: '=IFERROR(AVERAGEIFS(%s,%s),"")' % (rng("AA"), clean),
            10: '=IFERROR(SUMIFS(%s,%s)/SUMIFS(%s,%s),"")' % (rng("Y"), clean, rng("Z"), clean),
            11: '=IFERROR(AVERAGEIFS(%s,%s),"")' % (rng("I"), crit),
            12: '=IF(%s<>"T","",IFERROR(G%d-AVERAGEIFS(%s,%s,%s,%s,"B",%s,"N"),""))' % (B_, r, rng("X"), rng("B"), A_, rng("C"), rng("R")),
        }
        for col, ff in f.items():
            cc = sm.cell(row=r, column=col, value=ff); cc.fill = OUT_FILL
            if col in (5, 9, 10): cc.number_format = "0%"
            if col in (6, 7, 8, 11, 12): cc.number_format = "0.00"
    sm["A5"] = "T01"; sm["B5"] = "B"; sm["A6"] = "T01"; sm["B6"] = "T"
    wb.save(os.path.join(OUT, "04-trial-log-template.xlsx"))

if __name__ == "__main__":
    build_budget(); build_scaling(); build_trials()
    print("built")
