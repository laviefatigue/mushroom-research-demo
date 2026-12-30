
import formulas, os, warnings, sys, io
warnings.filterwarnings("ignore")
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def calc(fn, picks):
    xl = formulas.ExcelModel().loads(os.path.join(base, fn)).finish()
    sol = xl.calculate()
    vals = {}; errs = []
    for k, v in sol.items():
        try: val = v.value[0][0]
        except Exception: val = v
        vals[k.split("]")[-1].upper()] = val
        if any(e in str(val) for e in ("#REF", "#NAME", "#VALUE", "#DIV", "#N/A", "#NUM")): errs.append(k)
    print("==", fn, "errors:", len(errs), errs[:5])
    for p in picks:
        v = vals.get(p.upper(), "?")
        print("  ", p, "=", round(v, 2) if isinstance(v, float) else v)
calc("05-budget-and-unit-economics.xlsx", ["STARTUP BUDGET'!E25","STARTUP BUDGET'!E26","STARTUP BUDGET'!E27","STARTUP BUDGET'!E29"]
     + ["UNIT ECONOMICS'!%s%d" % (c, r) for r in (5,12,14,15,18,19,20,21) for c in "BCDEFG"]
     + ["MONTHLY BREAK-EVEN'!%s%d" % (c, r) for r in (5,7,8) for c in "BC"])
calc("06-scaling-capacity-calculator.xlsx", ["CALCULATOR'!%s%d" % (c, r) for r in (4,6,7,8,9) for c in "ABCDE"] + ["CALCULATOR'!E%d" % r for r in range(12,25)] + ["SCENARIOS'!%s%d" % (c, r) for r in (5,9,10) for c in "BCDEFG"])
calc("04-trial-log-template.xlsx", ["SUMMARY'!C5"])
