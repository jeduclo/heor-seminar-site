"""Lab 4: Joint Clinical Assessment (JCA) scoping, evidence gaps and assessor critiques (CardioVex seminar, Day 4).

Run from the kit folder:   python code/lab4_pico_and_gaps.py
Needs: pandas, numpy, lifelines

What it does
  1. Consolidates the Member States' requests into the minimum set of PICOs
     (population, intervention, comparator, outcomes): one per comparator, outcomes pooled.
  2. Checks which requested outcomes the evidence can supply, using the patient file's columns
     and the published results, and writes a gap log.
  3. Computes all-cause mortality from the patient file (an outcome the dossier team had marked "missing").
  4. Tabulates symptomatic hypotension by age group for the assessor critique.
  5. Summarises results in the estimated glomerular filtration rate (eGFR) >= 30 subpopulation.
Outputs go to outputs/lab4/.
"""
from math import ceil
from pathlib import Path

import numpy as np
import pandas as pd
from lifelines import CoxPHFitter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "lab4"
OUT.mkdir(parents=True, exist_ok=True)

req = pd.read_csv(ROOT / "data" / "day4_pico_requests.csv")
pts = pd.read_csv(ROOT / "data" / "day2_apexhf_patients.csv")
pts["treated"] = (pts.arm == "CardioVex").astype(int)

# ---------------------------------------------------------------- 1. consolidate
pico = (
    req.groupby("comparator")
    .agg(requested_by=("member_state", lambda s: ", ".join(sorted(set(s)))),
         nyha_requested=("nyha_classes", lambda s: ", ".join(sorted(set(s)))),
         renal=("renal_restriction", lambda s: ", ".join(sorted(set(s) - {"none"})) or "none"))
    .reset_index()
)
all_outcomes = sorted(req.outcome.unique())
order = {"GDMT alone": 1, "Empagliflozin + GDMT": 2, "Dapagliflozin + GDMT": 3}
pico["pico"] = pico.comparator.map(order)
pico = pico.sort_values("pico")
pico["population"] = "Adults with HFpEF (LVEF >= 50%), NYHA II-IV; subpopulations NYHA II-III and eGFR >= 30"
evidence = {
    "GDMT alone": "APEX-HF, direct (NYHA II-III only)",
    "Empagliflozin + GDMT": "Bucher ITC via placebo: primary composite and first HHF",
    "Dapagliflozin + GDMT": "Bucher ITC via placebo is feasible from DAPA-Sim (R07)",
}
pico["evidence"] = pico.comparator.map(evidence)
print("1. Consolidated PICOs (outcomes pooled across PICOs):")
print(pico[["pico", "comparator", "requested_by", "nyha_requested", "renal", "evidence"]].to_string(index=False))
print("   Pooled outcomes:", "; ".join(all_outcomes))

# ---------------------------------------------------------------- 2. outcome availability
patient_cols = set(pts.columns)
available = {
    "CV death": "event_cv_death" in patient_cols,
    "HHF": "event_hhf" in patient_cols,
    "KCCQ-CSS": "kccq_change_m12" in patient_cols,
    "All-cause mortality": "death_any" in patient_cols,
    "EQ-5D-5L": False,
    "Renal composite": False,
    "Grade 3-4 adverse events": False,
    "Discontinuations": False,
}
gaps = []
for o in all_outcomes:
    gaps.append(dict(outcome=o, direct_vs_gdmt="Available" if available[o] else "Not collected / not submitted",
                     vs_sglt2i="ITC available" if o in ("CV death", "HHF") else "No ITC",
                     action="Report results" if available[o] else "Declare as missing; ask the client for trial data"))
gaps = pd.DataFrame(gaps)
print("\n2. Outcome availability")
print(gaps.to_string(index=False))
print("   Population gap: NYHA IV was not enrolled ->", (pts.nyha_class == "IV").sum(), "patients in class IV")

# ---------------------------------------------------------------- 3. all-cause mortality
d = pts.groupby("arm").death_any.agg(["sum", "count"])
cph = CoxPHFitter().fit(pts[["time_death_any", "death_any", "treated"]], "time_death_any", "death_any")
s = cph.summary.loc["treated"]
print("\n3. All-cause mortality (computed from the patient file)")
print(f"   Deaths: CardioVex {d.loc['CardioVex', 'sum']} ({d.loc['CardioVex', 'sum'] / 600:.1%}), "
      f"placebo {d.loc['Placebo', 'sum']} ({d.loc['Placebo', 'sum'] / 600:.1%})")
print(f"   HR {np.exp(s['coef']):.2f} (95% CI {s['exp(coef) lower 95%']:.2f}-{s['exp(coef) upper 95%']:.2f}; p = {s['p']:.2f})")

# ---------------------------------------------------------------- 4. hypotension by age
pts["age_group"] = pd.cut(pts.age, [0, 64, 74, 200], labels=["< 65", "65-74", ">= 75"])
hyp = pts.pivot_table(index="age_group", columns="arm", values="hypotension", aggfunc=["sum", "count"], observed=False)
tab = pd.DataFrame({
    "CardioVex": [f"{hyp[('sum', 'CardioVex')][g]}/{hyp[('count', 'CardioVex')][g]} ({hyp[('sum', 'CardioVex')][g] / hyp[('count', 'CardioVex')][g]:.1%})" for g in hyp.index],
    "Placebo": [f"{hyp[('sum', 'Placebo')][g]}/{hyp[('count', 'Placebo')][g]} ({hyp[('sum', 'Placebo')][g] / hyp[('count', 'Placebo')][g]:.1%})" for g in hyp.index],
}, index=hyp.index)
print("\n4. Symptomatic hypotension by age group (descriptive; not powered for subgroups)")
print(tab.to_string())

# ---------------------------------------------------------------- 5. eGFR >= 30 subpopulation
sub = pts[pts.egfr >= 30]
c2 = CoxPHFitter().fit(sub[["time_primary", "event_primary", "treated"]], "time_primary", "event_primary").summary.loc["treated"]
ev = sub.groupby("arm").event_primary.agg(["sum", "count"])
print("\n5. Primary composite in the eGFR >= 30 subpopulation (post hoc)")
print(f"   n = {len(sub)}; events CardioVex {ev.loc['CardioVex', 'sum']}/{ev.loc['CardioVex', 'count']}, "
      f"placebo {ev.loc['Placebo', 'sum']}/{ev.loc['Placebo', 'count']}; "
      f"HR {np.exp(c2['coef']):.2f} (95% CI {c2['exp(coef) lower 95%']:.2f}-{c2['exp(coef) upper 95%']:.2f})")

with pd.ExcelWriter(OUT / "lab4_pico_matrix.xlsx") as xw:
    pico.to_excel(xw, sheet_name="Consolidated PICOs", index=False)
    gaps.to_excel(xw, sheet_name="Outcome gap log", index=False)
    tab.to_excel(xw, sheet_name="Hypotension by age")
print(f"\nSaved the PICO matrix and gap log to {OUT}")
