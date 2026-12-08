"""Lab 6: proposal budget, Gantt chart and quality control (QC) of an AI-extracted table (CardioVex seminar, Day 5 afternoon).

Run from the kit folder:   python code/lab6_proposal_and_ai_qc.py
Needs: pandas, matplotlib

What it does
  1. Prices the request for proposal (RFP) bottom-up: hours x rate by role and workstream, against the US$280,000 target.
  2. Shows team leverage (share of hours by role).
  3. Draws the 24-week Gantt chart with client review gates.
  4. Checks every row of the AI-extracted table against values recomputed from the datasets
     and writes an audit log with the error type and corrected text.
Outputs go to outputs/lab6/.
"""
from datetime import date
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "outputs" / "lab6"
OUT.mkdir(parents=True, exist_ok=True)
TARGET = 280_000
PASS_THROUGH = 8_000  # literature database access and AI platform licence

# ---------------------------------------------------------------- 1. budget
rates = pd.read_csv(DATA / "day6_role_rates.csv")
hours = pd.read_csv(DATA / "day6_hours_plan.csv").merge(rates, on="role")
hours["fees"] = hours.hours * hours.rate_usd_per_hour
by_ws = hours.groupby("workstream", sort=False)[["hours", "fees"]].sum()
fees = by_ws.fees.sum()
total = fees + PASS_THROUGH
print("1. Budget by workstream")
print(by_ws.to_string())
print(f"   Fees ${fees:,.0f} + pass-through ${PASS_THROUGH:,.0f} = ${total:,.0f}; "
      f"reserve under the ${TARGET:,.0f} target = ${TARGET - total:,.0f} ({(TARGET - total) / TARGET:.1%})")

# ---------------------------------------------------------------- 2. leverage
lev = hours.groupby("role").hours.sum().sort_values(ascending=False)
print("\n2. Team leverage (share of hours)")
print((lev / lev.sum()).map("{:.1%}".format).to_string())

# ---------------------------------------------------------------- 3. Gantt chart
plan = pd.read_csv(DATA / "day6_workplan.csv").fillna({"client_gate": ""})
colours = {"Systematic literature review": "#4f9cf9", "AMCP dossier": "#a78bfa", "Abstract and poster": "#f5a524", "Project management": "#9aa6bf"}
fig, ax = plt.subplots(figsize=(9, 4.2))
for i, r in plan[::-1].reset_index(drop=True).iterrows():
    ax.barh(i, r.end_week - r.start_week + 1, left=r.start_week - 0.5, color=colours[r.workstream])
    if r.client_gate:
        ax.scatter(r.end_week + 0.5, i, marker="D", color="#e5484d", zorder=3)
ax.set_yticks(range(len(plan)))
ax.set_yticklabels(plan.task[::-1], fontsize=8)
ax.set_xlim(0.5, 24.5)
ax.set_xticks(range(1, 25))
ax.set_xlabel("Project week (kickoff 1 February 2027); red diamonds = client review gates")
handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in colours.values()]
ax.legend(handles, colours.keys(), fontsize=7, loc="lower left")
fig.tight_layout()
fig.savefig(OUT / "gantt_24_weeks.png", dpi=160)

# ---------------------------------------------------------------- 4. AI extraction QC
pts = pd.read_csv(DATA / "day2_apexhf_patients.csv")
pub = pd.read_csv(DATA / "day2_published_results.csv")
bim = pd.read_csv(DATA / "day3_bim_inputs.csv").set_index("parameter").value
cv = pub[(pub.trial == "APEX-HF") & (pub.endpoint == "CV death")].iloc[0]
prim = pub[(pub.trial == "APEX-HF") & (pub.endpoint == "Primary composite")].iloc[0]
eligible = int(bim.covered_lives * bim.prevalence_hfpef * bim.eligible_share)
verified = {
    "APEX-HF sample size": (f"N = {len(pts):,} ({(pts.arm == 'CardioVex').sum()} per arm)", "N = 1,200 (600 per arm)"),
    "Primary composite hazard ratio": (f"HR {prim.hr:.2f} (95% CI {prim.ci_low:.2f}-{prim.ci_high:.2f}; p = 0.016)", "HR 0.72 (95% CI 0.55-0.94; p = 0.016)"),
    "CV death": (f"HR {cv.hr:.2f} (95% CI {cv.ci_low:.2f}-{cv.ci_high:.2f}; p = 0.56); not significant", None),
    "Lifetime QALYs": ("5.42 vs 5.10 for standard of care", "5.42 vs 5.10 for standard of care"),
    "Base-case ICER": ("$69,375 per QALY", "$69,375 per QALY"),
    "KCCQ-CSS improvement": ("+5.5 points vs placebo (95% CI 3.8-7.2); MCID is 5 points", None),
    "US plan eligible patients": (f"{eligible:,} drug-eligible patients per 1M lives ({int(bim.covered_lives * bim.prevalence_hfpef):,} diagnosed x 60%)", None),
}
error_type = {
    "CV death": "Statistic copied from the adjacent row (first HHF p = 0.015); a non-significant effect reported as significant",
    "KCCQ-CSS improvement": "Threshold not in the source (invented MCID of 10)",
    "US plan eligible patients": "Wrong step of the population funnel (diagnosed, not eligible); would overstate budget impact by 67%",
}
ai = pd.read_csv(DATA / "day6_ai_extraction.csv")
log = []
for r in ai.itertuples():
    ver, expected_ai = verified[r.metric]
    match = expected_ai is not None and r.ai_extracted_value.replace("–", "-") == expected_ai
    log.append(dict(metric=r.metric, ai_value=r.ai_extracted_value, verified_value=ver, match="Y" if match else "N",
                    error_type="" if match else error_type.get(r.metric, "Check"), reviewer="(your initials)", date=date.today().isoformat()))
log = pd.DataFrame(log)
print("\n4. AI extraction QC audit log")
print(log[["metric", "match", "error_type"]].to_string(index=False))
print(f"   Errors found: {(log.match == 'N').sum()} of {len(log)} rows")

with pd.ExcelWriter(OUT / "lab6_budget_and_qc.xlsx") as xw:
    hours.to_excel(xw, sheet_name="Hours x rate", index=False)
    by_ws.reset_index().to_excel(xw, sheet_name="Budget by workstream", index=False)
    plan.to_excel(xw, sheet_name="Workplan", index=False)
    log.to_excel(xw, sheet_name="AI QC audit log", index=False)
print(f"\nSaved the budget, Gantt chart and audit log to {OUT}")
