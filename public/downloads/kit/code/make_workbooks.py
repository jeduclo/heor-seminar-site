"""Builds the Excel workbooks for the CardioVex seminar.

Run from the kit folder:   python code/make_workbooks.py
Writes excel/CardioVex_seminar_workbook_solution.xlsx (every formula filled in)
and    excel/CardioVex_seminar_workbook_starter.xlsx  (same layout; yellow cells are yours to fill).
Needs: pandas, openpyxl
"""
from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
(ROOT / "excel").mkdir(exist_ok=True)

FONT = "Arial"
BLUE = Font(name=FONT, color="0000FF")
BLACK = Font(name=FONT)
BOLD = Font(name=FONT, bold=True)
TITLE = Font(name=FONT, bold=True, size=13)
GREEN = Font(name=FONT, color="008000")
YELLOW = PatternFill("solid", fgColor="FFFF00")
HEAD = PatternFill("solid", fgColor="DDE2EC")
USD = '$#,##0;($#,##0);"-"'
USD2 = '$#,##0.00;($#,##0.00);"-"'
PCT = '0.0%;(0.0%);"-"'


def build(solution: bool) -> Workbook:
    wb = Workbook()

    def put(ws, ref, value, font=BLACK, fmt=None, formula=False):
        """Write a value or formula. In the starter, formulas become empty yellow cells."""
        c = ws[ref]
        if formula and not solution:
            c.value = None
            c.fill = YELLOW
        else:
            c.value = value
        c.font = font
        if fmt:
            c.number_format = fmt
        return c

    def header(ws, row, labels, col=1):
        for i, t in enumerate(labels):
            c = ws.cell(row=row, column=col + i, value=t)
            c.font = BOLD
            c.fill = HEAD
            c.alignment = Alignment(wrap_text=True, vertical="top")

    # ------------------------------------------------------------ README
    ws = wb.active
    ws.title = "README"
    lines = [
        ("CardioVex seminar workbook (" + ("solution" if solution else "starter") + ")", TITLE),
        ("All data are synthetic and for training only. CardioVex, APEX-HF and NovaCardia are fictional.", BLACK),
        ("", BLACK),
        ("Colour legend", BOLD),
        ("Blue text = an input you may change. Black text = a formula. Green text = a link to the Inputs sheet.", BLACK),
        ("Yellow cells (starter only) = write the formula yourself, then compare with the solution workbook.", BLACK),
        ("", BLACK),
        ("Sheets", BOLD),
        ("Inputs: every assumption used by the model and the budget impact model (BIM), with its source.", BLACK),
        ("L2_Absolute: absolute risk reduction (ARR), number needed to treat (NNT) and number needed to harm (NNH).", BLACK),
        ("L2_ITC: Bucher anchored indirect treatment comparison (ITC) on the log hazard ratio (HR) scale.", BLACK),
        ("L3_Markov: two-state Markov cohort trace for 35 annual cycles, standard of care (SoC) and CardioVex.", BLACK),
        ("L3_CUA: cost-utility results: incremental cost-effectiveness ratio (ICER) and net monetary benefit (NMB).", BLACK),
        ("L3_Price: how the ICER and the budget move with the CardioVex price.", BLACK),
        ("L3_BIM: 3-year budget impact and per-member-per-month (PMPM) impact.", BLACK),
        ("L6_Budget: proposal budget, hours x rate by role and workstream.", BLACK),
        ("", BLACK),
        ("Worked example of the expected format: Inputs!B5 holds 0.026, the annual probability of cardiovascular (CV) death on SoC.", BLACK),
    ]
    for i, (t, f) in enumerate(lines, start=1):
        ws.cell(row=i, column=1, value=t).font = f
    ws.column_dimensions["A"].width = 120

    # ------------------------------------------------------------ Inputs
    ws = wb.create_sheet("Inputs")
    ws["A1"].value = "Model inputs"
    ws["A1"].font = TITLE
    header(ws, 3, ["Parameter", "Value", "Unit", "Source"])
    markov = pd.read_csv(DATA / "day3_markov_inputs.csv")
    bim = pd.read_csv(DATA / "day3_bim_inputs.csv")
    bim = bim[~bim.parameter.isin(markov.parameter)]
    bim = bim.assign(source="BIM inputs, NovaCardia brief")
    rows = pd.concat([markov, bim], ignore_index=True)
    ref = {}
    for i, r in enumerate(rows.itertuples(), start=4):
        ws.cell(row=i, column=1, value=r.parameter).font = BLACK
        c = ws.cell(row=i, column=2, value=float(r.value))
        c.font = BLUE
        c.number_format = "0.0%" if r.unit.startswith(("share", "of eligible", "per year")) and r.value < 1 and r.parameter.startswith(("share", "eligible", "prevalence", "discount")) else "General"
        ws.cell(row=i, column=3, value=r.unit).font = BLACK
        ws.cell(row=i, column=4, value=r.source).font = BLACK
        ref[r.parameter] = f"Inputs!$B${i}"
    for col, w in zip("ABCD", (26, 14, 24, 60)):
        ws.column_dimensions[col].width = w

    # ------------------------------------------------------------ L2_Absolute
    ws = wb.create_sheet("L2_Absolute")
    ws["A1"].value = "Absolute effects over the APEX-HF follow-up (crude proportions)"
    ws["A1"].font = TITLE
    header(ws, 3, ["Endpoint", "Events CardioVex", "N CardioVex", "Events placebo", "N placebo", "Risk CardioVex", "Risk placebo", "ARR (or absolute increase)", "NNT or NNH"])
    data = [("Primary composite", 84, 114, "NNT"), ("First HHF", 63, 90, "NNT"), ("CV death", 27, 31, "NNT"), ("Symptomatic hypotension (harm)", 41, 25, "NNH")]
    for i, (lab, ec, ep, kind) in enumerate(data, start=4):
        put(ws, f"A{i}", lab)
        put(ws, f"B{i}", ec, BLUE)
        put(ws, f"C{i}", 600, BLUE)
        put(ws, f"D{i}", ep, BLUE)
        put(ws, f"E{i}", 600, BLUE)
        put(ws, f"F{i}", f"=B{i}/C{i}", fmt=PCT, formula=True)
        put(ws, f"G{i}", f"=D{i}/E{i}", fmt=PCT, formula=True)
        if kind == "NNT":
            put(ws, f"H{i}", f"=G{i}-F{i}", fmt=PCT, formula=True)
        else:
            put(ws, f"H{i}", f"=F{i}-G{i}", fmt=PCT, formula=True)
        put(ws, f"I{i}", f"=ROUNDUP(1/H{i},0)", fmt="0", formula=True)
    ws["A9"].value = "NNT and NNH are rounded up to the next whole patient. Source: day2_apexhf_patients.csv event counts."
    ws["A9"].font = BLACK
    for col, w in zip("ABCDEFGHI", (32, 12, 12, 12, 12, 13, 13, 16, 12)):
        ws.column_dimensions[col].width = w

    # ------------------------------------------------------------ L2_ITC
    ws = wb.create_sheet("L2_ITC")
    ws["A1"].value = "Bucher anchored ITC: CardioVex vs comparator via placebo"
    ws["A1"].font = TITLE
    header(ws, 3, ["Comparison", "HR A vs placebo", "Low", "High", "HR B vs placebo", "Low", "High", "ln HR A vs B", "SE A", "SE B", "SE ITC", "HR A vs B", "95% low", "95% high", "p value"])
    comps = [
        ("vs empagliflozin, full trial", 0.72, 0.55, 0.94, 0.79, 0.70, 0.89),
        ("vs empagliflozin, LVEF >= 50% subgroup", 0.72, 0.55, 0.94, 0.84, 0.71, 0.99),
        ("vs dapagliflozin, full trial", 0.72, 0.55, 0.94, 0.81, 0.72, 0.91),
        ("vs dapagliflozin, LVEF >= 50% subgroup", 0.72, 0.55, 0.94, 0.83, 0.70, 0.98),
    ]
    for i, (lab, *v) in enumerate(comps, start=4):
        put(ws, f"A{i}", lab)
        for j, x in enumerate(v):
            put(ws, f"{'BCDEFG'[j]}{i}", x, BLUE, "0.00")
        put(ws, f"H{i}", f"=LN(B{i})-LN(E{i})", fmt="0.000", formula=True)
        put(ws, f"I{i}", f"=(LN(D{i})-LN(C{i}))/(2*1.959964)", fmt="0.000", formula=True)
        put(ws, f"J{i}", f"=(LN(G{i})-LN(F{i}))/(2*1.959964)", fmt="0.000", formula=True)
        put(ws, f"K{i}", f"=SQRT(I{i}^2+J{i}^2)", fmt="0.000", formula=True)
        put(ws, f"L{i}", f"=EXP(H{i})", fmt="0.00", formula=True)
        put(ws, f"M{i}", f"=EXP(H{i}-1.959964*K{i})", fmt="0.00", formula=True)
        put(ws, f"N{i}", f"=EXP(H{i}+1.959964*K{i})", fmt="0.00", formula=True)
        put(ws, f"O{i}", f"=2*(1-NORMSDIST(ABS(H{i}/K{i})))", fmt="0.00", formula=True)
    ws["A9"].value = "Sources: day2_published_results.csv (APEX-HF, EMPEROR-Sim, DAPA-Sim are synthetic)."
    ws.column_dimensions["A"].width = 40

    # ------------------------------------------------------------ L3_Markov
    ws = wb.create_sheet("L3_Markov")
    ws["A1"].value = "Two-state Markov cohort (alive, dead), annual cycles, half-cycle correction"
    ws["A1"].font = TITLE
    put(ws, "A3", "Annual CV-death hazard, SoC")
    put(ws, "B3", f"=-LN(1-{ref['p_cv_death_soc']})", fmt="0.00000", formula=True)
    put(ws, "A4", "Annual death probability, SoC")
    put(ws, "B4", f"=1-EXP(-(B3+{ref['h_non_cv_death']}))", fmt="0.00000", formula=True)
    put(ws, "A5", "Annual death probability, CardioVex")
    put(ws, "B5", f"=1-EXP(-(B3*{ref['hr_cv_death_cardiovex']}+{ref['h_non_cv_death']}))", fmt="0.00000", formula=True)
    put(ws, "A6", "Annual cost per patient alive, SoC")
    put(ws, "B6", f"={ref['drug_cost_soc']}+{ref['cost_management']}+{ref['hhf_rate_soc']}*{ref['cost_hhf']}", fmt=USD2, formula=True)
    put(ws, "A7", "Annual cost per patient alive, CardioVex")
    put(ws, "B7", f"={ref['drug_cost_cardiovex']}+{ref['cost_management']}+{ref['hhf_rate_cardiovex']}*{ref['cost_hhf']}", fmt=USD2, formula=True)
    put(ws, "A8", "Annual QALYs per patient alive, SoC")
    put(ws, "B8", f"={ref['utility_hfpef']}-{ref['hhf_rate_soc']}*{ref['disutility_hhf']}", fmt="0.0000", formula=True)
    put(ws, "A9", "Annual QALYs per patient alive, CardioVex")
    put(ws, "B9", f"={ref['utility_hfpef']}+{ref['utility_gain_cardiovex']}-{ref['hhf_rate_cardiovex']}*{ref['disutility_hhf']}", fmt="0.0000", formula=True)
    header(ws, 11, ["Cycle", "Discount factor", "SoC alive (start)", "SoC alive (end)", "SoC alive (mid)", "SoC cost", "SoC QALYs", "SoC life years",
                    "CVX alive (start)", "CVX alive (end)", "CVX alive (mid)", "CVX cost", "CVX QALYs", "CVX life years"])
    first, last = 12, 12 + 34
    for t in range(35):
        r = first + t
        put(ws, f"A{r}", t + 1)
        put(ws, f"B{r}", f"=1/(1+{ref['discount_rate']})^(A{r}-1)", fmt="0.0000", formula=True)
        put(ws, f"C{r}", 1 if t == 0 else f"=D{r - 1}", fmt="0.0000", formula=t > 0)
        put(ws, f"D{r}", f"=C{r}*(1-$B$4)", fmt="0.0000", formula=True)
        put(ws, f"E{r}", f"=(C{r}+D{r})/2", fmt="0.0000", formula=True)
        put(ws, f"F{r}", f"=E{r}*$B$6*B{r}", fmt=USD, formula=True)
        put(ws, f"G{r}", f"=E{r}*$B$8*B{r}", fmt="0.0000", formula=True)
        put(ws, f"H{r}", f"=E{r}*B{r}", fmt="0.0000", formula=True)
        put(ws, f"I{r}", 1 if t == 0 else f"=J{r - 1}", fmt="0.0000", formula=t > 0)
        put(ws, f"J{r}", f"=I{r}*(1-$B$5)", fmt="0.0000", formula=True)
        put(ws, f"K{r}", f"=(I{r}+J{r})/2", fmt="0.0000", formula=True)
        put(ws, f"L{r}", f"=K{r}*$B$7*B{r}", fmt=USD, formula=True)
        put(ws, f"M{r}", f"=K{r}*$B$9*B{r}", fmt="0.0000", formula=True)
        put(ws, f"N{r}", f"=K{r}*B{r}", fmt="0.0000", formula=True)
    tr = last + 1
    put(ws, f"A{tr}", "Total", BOLD)
    for col in "FGHLMN":
        put(ws, f"{col}{tr}", f"=SUM({col}{first}:{col}{last})", BOLD, USD if col in "FL" else "0.000", formula=True)
    for col in "ABCDEFGHIJKLMN":
        ws.column_dimensions[col].width = 13
    ws.column_dimensions["A"].width = 38

    # ------------------------------------------------------------ L3_CUA
    ws = wb.create_sheet("L3_CUA")
    ws["A1"].value = "Cost-utility results (discounted, per patient)"
    ws["A1"].font = TITLE
    header(ws, 3, ["Arm", "Total cost", "Total QALYs", "Life years"])
    put(ws, "A4", "SoC (GDMT alone)")
    put(ws, "B4", f"=L3_Markov!F{tr}", GREEN, USD, formula=True)
    put(ws, "C4", f"=L3_Markov!G{tr}", GREEN, "0.000", formula=True)
    put(ws, "D4", f"=L3_Markov!H{tr}", GREEN, "0.000", formula=True)
    put(ws, "A5", "CardioVex + GDMT")
    put(ws, "B5", f"=L3_Markov!L{tr}", GREEN, USD, formula=True)
    put(ws, "C5", f"=L3_Markov!M{tr}", GREEN, "0.000", formula=True)
    put(ws, "D5", f"=L3_Markov!N{tr}", GREEN, "0.000", formula=True)
    put(ws, "A7", "Incremental cost")
    put(ws, "B7", "=B5-B4", fmt=USD, formula=True)
    put(ws, "A8", "Incremental QALYs")
    put(ws, "B8", "=C5-C4", fmt="0.000", formula=True)
    put(ws, "A9", "ICER (US$ per QALY)")
    put(ws, "B9", "=IF(B8=0,\"n/a\",B7/B8)", fmt=USD, formula=True)
    put(ws, "A10", "ICER from rounded totals (as the dossier reports it)")
    put(ws, "B10", "=(ROUND(B5,-2)-ROUND(B4,-2))/(ROUND(C5,2)-ROUND(C4,2))", fmt=USD, formula=True)
    put(ws, "A12", "Willingness to pay (US$ per QALY)")
    put(ws, "B12", 100000, BLUE, USD)
    put(ws, "C12", 150000, BLUE, USD)
    put(ws, "A13", "Net monetary benefit")
    put(ws, "B13", "=$B$8*B12-$B$7", fmt=USD, formula=True)
    put(ws, "C13", "=$B$8*C12-$B$7", fmt=USD, formula=True)
    ws.column_dimensions["A"].width = 48
    for col in "BCD":
        ws.column_dimensions[col].width = 15

    # ------------------------------------------------------------ L3_Price
    ws = wb.create_sheet("L3_Price")
    ws["A1"].value = "Price sensitivity: cost is linear in the drug price"
    ws["A1"].font = TITLE
    ws["A2"].value = "New incremental cost = base incremental cost + (new price - base price) x CardioVex discounted life years. QALYs do not change."
    header(ws, 4, ["Scenario", "Change", "Annual price", "Incremental cost", "ICER", "Year 3 PMPM"])
    for i, (lab, chg) in enumerate((("Price -15%", -0.15), ("Base case", 0.0), ("Price +15%", 0.15)), start=5):
        put(ws, f"A{i}", lab)
        put(ws, f"B{i}", chg, BLUE, PCT)
        put(ws, f"C{i}", f"={ref['drug_cost_cardiovex']}*(1+B{i})", fmt=USD, formula=True)
        put(ws, f"D{i}", f"=L3_CUA!$B$7+(C{i}-{ref['drug_cost_cardiovex']})*L3_CUA!$D$5", fmt=USD, formula=True)
        put(ws, f"E{i}", f"=D{i}/L3_CUA!$B$8", fmt=USD, formula=True)
        put(ws, f"F{i}", f"=L3_BIM!$D$9*(C{i}-{ref['drug_cost_soc']}-L3_BIM!$B$4)/({ref['covered_lives']}*12)", fmt=USD2, formula=True)
    ws.column_dimensions["A"].width = 18
    for col in "BCDEF":
        ws.column_dimensions[col].width = 16

    # ------------------------------------------------------------ L3_BIM
    ws = wb.create_sheet("L3_BIM")
    ws["A1"].value = "Budget impact, US commercial plan (not discounted)"
    ws["A1"].font = TITLE
    put(ws, "A3", "Eligible patients")
    put(ws, "B3", f"={ref['covered_lives']}*{ref['prevalence_hfpef']}*{ref['eligible_share']}", fmt="#,##0", formula=True)
    put(ws, "A4", "HHF cost offset per treated patient-year")
    put(ws, "B4", f"=({ref['hhf_rate_soc']}-{ref['hhf_rate_cardiovex']})*{ref['cost_hhf']}", fmt=USD2, formula=True)
    put(ws, "A5", "Incremental drug cost per treated patient-year")
    put(ws, "B5", f"={ref['drug_cost_cardiovex']}-{ref['drug_cost_soc']}", fmt=USD, formula=True)
    header(ws, 7, ["Row", "Year 1", "Year 2", "Year 3", "3-year total"], col=1)
    labels = ["Market share", "Patients treated", "Incremental drug spend", "HHF cost offsets", "Net budget impact", "PMPM"]
    for k, lab in enumerate(labels):
        put(ws, f"A{8 + k}", lab)
    for j, col in enumerate("BCD", start=1):
        put(ws, f"{col}8", f"={ref[f'share_year{j}']}", GREEN, PCT, formula=True)
        put(ws, f"{col}9", f"=$B$3*{col}8", fmt="#,##0", formula=True)
        put(ws, f"{col}10", f"={col}9*$B$5", fmt=USD, formula=True)
        put(ws, f"{col}11", f"=-{col}9*$B$4", fmt=USD, formula=True)
        put(ws, f"{col}12", f"={col}10+{col}11", fmt=USD, formula=True)
        put(ws, f"{col}13", f"={col}12/({ref['covered_lives']}*12)", fmt=USD2, formula=True)
    for rr in (10, 11, 12):
        put(ws, f"E{rr}", f"=SUM(B{rr}:D{rr})", BOLD, USD, formula=True)
    ws.column_dimensions["A"].width = 44
    for col in "BCDE":
        ws.column_dimensions[col].width = 16

    # ------------------------------------------------------------ L6_Budget
    ws = wb.create_sheet("L6_Budget")
    ws["A1"].value = "Proposal budget (illustrative agency rates)"
    ws["A1"].font = TITLE
    hours = pd.read_csv(DATA / "day6_hours_plan.csv").merge(pd.read_csv(DATA / "day6_role_rates.csv"), on="role")
    header(ws, 3, ["Workstream", "Role", "Hours", "Rate (US$/h)", "Fees (US$)"])
    for i, r in enumerate(hours.itertuples(), start=4):
        put(ws, f"A{i}", r.workstream)
        put(ws, f"B{i}", r.role)
        put(ws, f"C{i}", int(r.hours), BLUE)
        put(ws, f"D{i}", int(r.rate_usd_per_hour), BLUE, USD)
        put(ws, f"E{i}", f"=C{i}*D{i}", fmt=USD, formula=True)
    end = 3 + len(hours)
    put(ws, f"A{end + 2}", "Fees subtotal", BOLD)
    put(ws, f"C{end + 2}", f"=SUM(C4:C{end})", BOLD, "#,##0", formula=True)
    put(ws, f"E{end + 2}", f"=SUM(E4:E{end})", BOLD, USD, formula=True)
    put(ws, f"A{end + 3}", "Pass-through (database access, AI platform licence)")
    put(ws, f"E{end + 3}", 8000, BLUE, USD)
    put(ws, f"A{end + 4}", "Total", BOLD)
    put(ws, f"E{end + 4}", f"=E{end + 2}+E{end + 3}", BOLD, USD, formula=True)
    put(ws, f"A{end + 5}", "Client target")
    put(ws, f"E{end + 5}", 280000, BLUE, USD)
    put(ws, f"A{end + 6}", "Reserve under target")
    put(ws, f"E{end + 6}", f"=E{end + 5}-E{end + 4}", fmt=USD, formula=True)
    put(ws, f"A{end + 8}", "Director share of hours")
    put(ws, f"E{end + 8}", f'=SUMIFS(C4:C{end},B4:B{end},"Director")/C{end + 2}', fmt=PCT, formula=True)
    ws.column_dimensions["A"].width = 46
    ws.column_dimensions["B"].width = 28
    for col in "CDE":
        ws.column_dimensions[col].width = 14

    for sheet in wb.worksheets:
        for row in sheet.iter_rows():
            for c in row:
                if c.font is None or c.font.name != FONT:
                    c.font = Font(name=FONT, bold=c.font.bold if c.font else False, color=c.font.color if c.font else None,
                                  size=c.font.size if c.font else 11)
    return wb


if __name__ == "__main__":
    for solution, name in ((True, "solution"), (False, "starter")):
        path = ROOT / "excel" / f"CardioVex_seminar_workbook_{name}.xlsx"
        build(solution).save(path)
        print("Wrote", path.relative_to(ROOT))
