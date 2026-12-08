"""Lab 1: literature screening, reviewer agreement and PRISMA counts (CardioVex seminar, Day 1).

Run from the kit folder:   python code/lab1_screening.py
Needs: pandas, matplotlib

What it does
  1. Compares two reviewers' independent decisions and lists the conflicts.
  2. Computes percentage agreement and Cohen's kappa.
  3. Applies the adjudicated final decisions and checks the exclusion hierarchy.
  4. Reconciles the Preferred Reporting Items for Systematic reviews and Meta-Analyses (PRISMA) 2020 counts
     and draws a simple flow diagram.
Outputs go to outputs/lab1/.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "lab1"
OUT.mkdir(parents=True, exist_ok=True)

records = pd.read_csv(ROOT / "data" / "day1_slr_records.csv")
dec = pd.read_csv(ROOT / "data" / "day1_reviewer_decisions.csv").fillna({"exclusion_code": ""})

# ---------------------------------------------------------------- 1. conflicts
wide = dec.pivot(index="record_id", columns="reviewer", values=["decision", "exclusion_code"])
wide.columns = [f"{a}_{b.split()[-1]}" for a, b in wide.columns]  # decision_1, decision_2, exclusion_code_1, ...
wide["conflict"] = wide.decision_1 != wide.decision_2
print("1. Conflicts between reviewers")
print(wide[wide.conflict].to_string())

# ---------------------------------------------------------------- 2. agreement and Cohen's kappa
n = len(wide)
p_obs = (~wide.conflict).mean()
p1 = (wide.decision_1 == "Include").mean()
p2 = (wide.decision_2 == "Include").mean()
p_exp = p1 * p2 + (1 - p1) * (1 - p2)  # agreement expected by chance
kappa = (p_obs - p_exp) / (1 - p_exp)
print(f"\n2. Observed agreement {p_obs:.0%}; chance agreement {p_exp:.0%}; Cohen's kappa = {kappa:.2f}")

# ---------------------------------------------------------------- 3. adjudication
# A third reviewer resolves conflicts against the protocol:
#   R02 enrolled LVEF > 40%, which the protocol's population (LVEF > 40%) allows -> include.
#   R05 is an interim abstract of APEX-HF, already included as R01 -> exclude E3 and link to R01.
adjudicated = {"R02": ("Include", ""), "R05": ("Exclude", "E3")}
final = []
for rid, r in wide.iterrows():
    if r.conflict:
        decision, code = adjudicated[rid]
    else:
        decision, code = r.decision_1, r.exclusion_code_1
    final.append(dict(record_id=rid, final_decision=decision, exclusion_code=code, linked_study="R01" if rid == "R05" else rid))
final = records.merge(pd.DataFrame(final), on="record_id")
print("\n3. Final screening log")
print(final[["record_id", "title", "final_decision", "exclusion_code", "linked_study"]].to_string(index=False))

# ---------------------------------------------------------------- 4. PRISMA counts
excluded = final[final.final_decision == "Exclude"]
by_code = excluded.exclusion_code.value_counts().reindex(["E1", "E2", "E3", "E4"], fill_value=0)
included = final[final.final_decision == "Include"]
prisma = {
    "Records identified (after de-duplication)": len(final),
    "Records screened": len(final),
    "Records excluded": len(excluded),
    **{f"  {c}": int(v) for c, v in by_code.items()},
    "Studies included": included.linked_study.nunique(),
    "Reports included (incl. linked companion reports)": len(included) + int(by_code["E3"]),
}
print("\n4. PRISMA 2020 counts")
for k, v in prisma.items():
    print(f"   {k:52s} {v}")
assert prisma["Records screened"] - prisma["Records excluded"] == prisma["Studies included"], "PRISMA boxes do not reconcile"
print("   Check passed: screened - excluded = included")

labels = {"E1": "wrong population", "E2": "wrong design", "E3": "companion report", "E4": "economic study"}
fig, ax = plt.subplots(figsize=(6.5, 5))
ax.axis("off")
boxes = [
    (0.5, 0.9, f"Records identified\n(n = {len(final)})"),
    (0.5, 0.65, f"Records screened\n(n = {len(final)})"),
    (0.5, 0.15, f"Studies included\n(n = {prisma['Studies included']}; {prisma['Reports included (incl. linked companion reports)']} reports)"),
]
for x, y, t in boxes:
    ax.text(x, y, t, ha="center", va="center", fontsize=10, bbox=dict(boxstyle="round", fc="#e7f1fb", ec="#4f9cf9"))
ax.text(0.88, 0.42, "Excluded (n = {})\n".format(len(excluded)) + "\n".join(f"{c} {labels[c]}: {v}" for c, v in by_code.items()),
        ha="center", va="center", fontsize=9, bbox=dict(boxstyle="round", fc="#f9eeda", ec="#f5a524"))
for y0, y1 in ((0.85, 0.71), (0.59, 0.21)):
    ax.annotate("", xy=(0.5, y1), xytext=(0.5, y0), arrowprops=dict(arrowstyle="->"))
ax.annotate("", xy=(0.72, 0.42), xytext=(0.5, 0.42), arrowprops=dict(arrowstyle="->"))
fig.tight_layout()
fig.savefig(OUT / "prisma_flow.png", dpi=160)

with pd.ExcelWriter(OUT / "lab1_screening_log.xlsx") as xw:
    final.to_excel(xw, sheet_name="Screening log", index=False)
    pd.DataFrame(list(prisma.items()), columns=["PRISMA box", "count"]).to_excel(xw, sheet_name="PRISMA", index=False)
print(f"\nSaved the screening log and flow diagram to {OUT}")
