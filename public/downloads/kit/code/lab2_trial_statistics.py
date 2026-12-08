"""Lab 2: trial statistics and value translation (CardioVex seminar, Day 2).

Run from the kit folder:   python code/lab2_trial_statistics.py
Needs: pandas, numpy, matplotlib, lifelines   (pip install -r requirements.txt)

What it does
  1. Counts events and computes crude risks, absolute risk reduction (ARR) and
     number needed to treat (NNT) or harm (NNH).
  2. Fits Cox proportional hazards models to get hazard ratios (HR) with 95% confidence intervals (CI).
  3. Draws Kaplan-Meier (KM) curves and reads off KM risk at 24 months.
  4. Analyses the KCCQ-CSS change at month 12 against the minimal clinically important difference (MCID).
  5. Runs Bucher anchored indirect treatment comparisons (ITC) against empagliflozin and dapagliflozin.
Outputs go to outputs/lab2/.
"""
from math import ceil, erf, exp, log, sqrt
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from lifelines import CoxPHFitter, KaplanMeierFitter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "lab2"
OUT.mkdir(parents=True, exist_ok=True)

pts = pd.read_csv(ROOT / "data" / "day2_apexhf_patients.csv")
pub = pd.read_csv(ROOT / "data" / "day2_published_results.csv")
pts["treated"] = (pts.arm == "CardioVex").astype(int)
Z = 1.959964


def p_from_z(z: float) -> float:
    return 2 * (1 - 0.5 * (1 + erf(abs(z) / sqrt(2))))


# ---------------------------------------------------------------- 1. absolute effects
endpoints = {"Primary composite": "primary", "First HHF": "hhf", "CV death": "cv_death"}
rows = []
for label, key in endpoints.items():
    ev = pts.groupby("arm")[f"event_{key}"].agg(["sum", "count"])
    r_t = ev.loc["CardioVex", "sum"] / ev.loc["CardioVex", "count"]
    r_c = ev.loc["Placebo", "sum"] / ev.loc["Placebo", "count"]
    arr = r_c - r_t
    rows.append(
        dict(endpoint=label, events_cardiovex=int(ev.loc["CardioVex", "sum"]), events_placebo=int(ev.loc["Placebo", "sum"]),
             risk_cardiovex=round(r_t, 4), risk_placebo=round(r_c, 4), arr=round(arr, 4),
             nnt_24m=ceil(round(1 / arr, 6)) if arr > 0 else None)
    )
hyp = pts.groupby("arm").hypotension.agg(["sum", "count"])
ari = hyp.loc["CardioVex", "sum"] / 600 - hyp.loc["Placebo", "sum"] / 600
rows.append(dict(endpoint="Symptomatic hypotension (harm)", events_cardiovex=int(hyp.loc["CardioVex", "sum"]),
                 events_placebo=int(hyp.loc["Placebo", "sum"]), risk_cardiovex=round(hyp.loc["CardioVex", "sum"] / 600, 4),
                 risk_placebo=round(hyp.loc["Placebo", "sum"] / 600, 4), arr=round(-ari, 4), nnt_24m=None))
absolute = pd.DataFrame(rows)
absolute["nnh"] = None
absolute.loc[absolute.endpoint.str.startswith("Symptomatic"), "nnh"] = ceil(1 / ari)
print("\n1. Crude risks, ARR, NNT and NNH (over the trial's follow-up)")
print(absolute.to_string(index=False))

# ---------------------------------------------------------------- 2. Cox models
cox_rows = []
for label, key in endpoints.items():
    cph = CoxPHFitter().fit(pts[[f"time_{key}", f"event_{key}", "treated"]], f"time_{key}", f"event_{key}")
    s = cph.summary.loc["treated"]
    cox_rows.append(dict(endpoint=label, hr=round(exp(s["coef"]), 2), ci_low=round(s["exp(coef) lower 95%"], 2),
                         ci_high=round(s["exp(coef) upper 95%"], 2), p=round(s["p"], 3)))
cox = pd.DataFrame(cox_rows)
print("\n2. Cox hazard ratios, CardioVex vs placebo (replication)")
print(cox.to_string(index=False))

# ---------------------------------------------------------------- 3. Kaplan-Meier
fig, ax = plt.subplots(figsize=(7, 4.2))
km_rows = []
for arm, colour in (("Placebo", "#9aa6bf"), ("CardioVex", "#4f9cf9")):
    d = pts[pts.arm == arm]
    km = KaplanMeierFitter().fit(d.time_primary, d.event_primary, label=arm)
    (1 - km.survival_function_).plot(ax=ax, drawstyle="steps-post", color=colour, lw=2)
    km_rows.append(dict(arm=arm, km_risk_24m=round(1 - float(km.survival_function_at_times(24).iloc[0]), 4)))
ax.set_xlabel("Months since randomisation")
ax.set_ylabel("Cumulative incidence")
ax.set_title("APEX-HF: CV death or first HHF")
ax.set_xlim(0, 36)
ax.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(OUT / "km_primary.png", dpi=160)
km_df = pd.DataFrame(km_rows)
print("\n3. Kaplan-Meier risk at 24 months (accounts for censoring)")
print(km_df.to_string(index=False))
km_arr = km_df.set_index("arm").km_risk_24m
print(f"   KM-based ARR at 24 months = {km_arr['Placebo'] - km_arr['CardioVex']:.4f}"
      f"  -> NNT = {ceil(1 / (km_arr['Placebo'] - km_arr['CardioVex']))}")

# ---------------------------------------------------------------- 4. KCCQ-CSS
k = pts.dropna(subset=["kccq_change_m12"])
g = k.groupby("arm").kccq_change_m12.agg(["mean", "std", "count"])
diff = g.loc["CardioVex", "mean"] - g.loc["Placebo", "mean"]
se = sqrt(g.loc["CardioVex", "std"] ** 2 / g.loc["CardioVex", "count"] + g.loc["Placebo", "std"] ** 2 / g.loc["Placebo", "count"])
resp = k.assign(responder=k.kccq_change_m12 >= 5).groupby("arm").responder.mean()
print("\n4. KCCQ-CSS change from baseline to month 12 (MCID = 5 points)")
print(g.round(2).to_string())
print(f"   Difference = {diff:.1f} points (95% CI {diff - Z * se:.1f} to {diff + Z * se:.1f})")
print(f"   Responders (>= 5-point gain): CardioVex {resp['CardioVex']:.1%}, placebo {resp['Placebo']:.1%}")

# ---------------------------------------------------------------- 5. Bucher ITC
def se_from_ci(lo: float, hi: float) -> float:
    return (log(hi) - log(lo)) / (2 * Z)


def bucher(a: pd.Series, b: pd.Series) -> dict:
    """Anchored indirect comparison of A vs B through a common comparator (placebo)."""
    lhr = log(a.hr) - log(b.hr)
    s = sqrt(se_from_ci(a.ci_low, a.ci_high) ** 2 + se_from_ci(b.ci_low, b.ci_high) ** 2)
    return dict(hr=round(exp(lhr), 2), ci_low=round(exp(lhr - Z * s), 2), ci_high=round(exp(lhr + Z * s), 2), p=round(p_from_z(lhr / s), 2))


def row(trial: str, endpoint: str, population: str = "Overall") -> pd.Series:
    return pub[(pub.trial == trial) & (pub.endpoint == endpoint) & (pub.population == population)].iloc[0]


apex = row("APEX-HF", "Primary composite")
itc = pd.DataFrame(
    [
        dict(comparison="vs empagliflozin (full trial, LVEF > 40%)", **bucher(apex, row("EMPEROR-Sim", "Primary composite"))),
        dict(comparison="vs empagliflozin (LVEF >= 50% subgroup)", **bucher(apex, row("EMPEROR-Sim", "Primary composite", "LVEF >= 50% subgroup"))),
        dict(comparison="vs dapagliflozin (full trial, LVEF > 40%)", **bucher(apex, row("DAPA-Sim", "Primary composite"))),
        dict(comparison="vs dapagliflozin (LVEF >= 50% subgroup)", **bucher(apex, row("DAPA-Sim", "Primary composite", "LVEF >= 50% subgroup"))),
        dict(comparison="First HHF vs empagliflozin (full trial)", **bucher(row("APEX-HF", "First HHF"), row("EMPEROR-Sim", "First HHF"))),
    ]
)
print("\n5. Bucher anchored ITC, primary composite unless stated (uses published CSR values)")
print(itc.to_string(index=False))

fig, ax = plt.subplots(figsize=(7, 3.2))
y = np.arange(len(itc))[::-1]
ax.errorbar(itc.hr, y, xerr=[itc.hr - itc.ci_low, itc.ci_high - itc.hr], fmt="o", color="#4f9cf9", capsize=4)
ax.axvline(1, color="#9aa6bf", ls="--")
ax.set_yticks(y)
ax.set_yticklabels(itc.comparison, fontsize=8)
ax.set_xscale("log")
ax.set_xticks([0.5, 0.75, 1, 1.5])
ax.set_xticklabels(["0.5", "0.75", "1", "1.5"])
ax.set_xlabel("Hazard ratio, CardioVex vs comparator (log scale)")
fig.tight_layout()
fig.savefig(OUT / "itc_forest.png", dpi=160)

with pd.ExcelWriter(OUT / "lab2_results.xlsx") as xw:
    absolute.to_excel(xw, sheet_name="Absolute effects", index=False)
    cox.to_excel(xw, sheet_name="Cox models", index=False)
    km_df.to_excel(xw, sheet_name="KM 24 months", index=False)
    itc.to_excel(xw, sheet_name="Bucher ITC", index=False)
print(f"\nSaved tables and charts to {OUT}")
