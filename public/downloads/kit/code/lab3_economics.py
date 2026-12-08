"""Lab 3: cost-utility model, probabilistic sensitivity analysis and budget impact (CardioVex seminar, Day 3).

Run from the kit folder:   python code/lab3_economics.py
Needs: pandas, numpy, matplotlib

What it does
  1. Runs a two-state (alive, dead) Markov cohort model with annual cycles and computes
     total costs, quality-adjusted life years (QALYs), the incremental cost-effectiveness ratio (ICER)
     and net monetary benefit (NMB).
  2. Splits the QALY gain into its sources (survival, quality of life, fewer hospitalisations).
  3. Runs one-way sensitivity analyses and draws a tornado diagram.
  4. Reads the probabilistic sensitivity analysis (PSA) output and draws the cost-effectiveness
     plane and the cost-effectiveness acceptability curve (CEAC).
  5. Builds a 3-year budget impact model (BIM) with per-member-per-month (PMPM) impact and price scenarios.
Outputs go to outputs/lab3/.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "lab3"
OUT.mkdir(parents=True, exist_ok=True)

P = pd.read_csv(ROOT / "data" / "day3_markov_inputs.csv").set_index("parameter").value.to_dict()


# ---------------------------------------------------------------- 1. Markov model
def run_arm(p: dict, cardiovex: bool) -> dict:
    """Cohort of 1 patient. Annual cycles; half-cycle correction (average of start and end of cycle)."""
    cycles = int(p["horizon_cycles"])
    h_cv = -np.log(1 - p["p_cv_death_soc"]) * (p["hr_cv_death_cardiovex"] if cardiovex else 1.0)
    p_death = 1 - np.exp(-(h_cv + p["h_non_cv_death"]))  # annual probability of death from any cause
    alive = (1 - p_death) ** np.arange(cycles + 1)  # proportion alive at the start of each cycle
    mid = (alive[:-1] + alive[1:]) / 2  # half-cycle correction
    disc = 1 / (1 + p["discount_rate"]) ** np.arange(cycles)  # first cycle undiscounted
    hhf = p["hhf_rate_cardiovex"] if cardiovex else p["hhf_rate_soc"]
    drug = p["drug_cost_cardiovex"] if cardiovex else p["drug_cost_soc"]
    utility = p["utility_hfpef"] + (p["utility_gain_cardiovex"] if cardiovex else 0.0)
    cost_per_year = drug + p["cost_management"] + hhf * p["cost_hhf"]
    qaly_per_year = utility - hhf * p["disutility_hhf"]
    return dict(
        cost=float((mid * cost_per_year * disc).sum()),
        qaly=float((mid * qaly_per_year * disc).sum()),
        life_years=float((mid * disc).sum()),
        trace=alive,
    )


def results(p: dict) -> dict:
    soc, cvx = run_arm(p, False), run_arm(p, True)
    d_cost, d_qaly = cvx["cost"] - soc["cost"], cvx["qaly"] - soc["qaly"]
    return dict(soc=soc, cvx=cvx, d_cost=d_cost, d_qaly=d_qaly, icer=d_cost / d_qaly)


base = results(P)
print("\n1. Base case (discounted, per patient)")
print(f"   Standard of care (SoC): cost ${base['soc']['cost']:,.0f}   QALYs {base['soc']['qaly']:.3f}   life years {base['soc']['life_years']:.3f}")
print(f"   CardioVex + SoC:        cost ${base['cvx']['cost']:,.0f}   QALYs {base['cvx']['qaly']:.3f}   life years {base['cvx']['life_years']:.3f}")
print(f"   Incremental cost ${base['d_cost']:,.0f}   incremental QALYs {base['d_qaly']:.3f}   ICER ${base['icer']:,.0f} per QALY")
rounded_icer = (round(base["cvx"]["cost"], -2) - round(base["soc"]["cost"], -2)) / (round(base["cvx"]["qaly"], 2) - round(base["soc"]["qaly"], 2))
print(f"   ICER from the rounded totals reported in the dossier: ${rounded_icer:,.0f} per QALY")
for wtp in (100_000, 150_000):
    print(f"   NMB at ${wtp:,}/QALY = ${base['d_qaly'] * wtp - base['d_cost']:,.0f}")

# ---------------------------------------------------------------- 2. where the QALY gain comes from
u, du, dis = P["utility_hfpef"], P["utility_gain_cardiovex"], P["disutility_hhf"]
ly_s, ly_c = base["soc"]["life_years"], base["cvx"]["life_years"]
parts = {
    "Longer survival (CV-death HR 0.86)": (ly_c - ly_s) * (u - P["hhf_rate_soc"] * dis),
    "Better quality of life on treatment": ly_c * du,
    "Fewer hospitalisations (disutility avoided)": ly_c * (P["hhf_rate_soc"] - P["hhf_rate_cardiovex"]) * dis,
}
print("\n2. Sources of the QALY gain")
for k, v in parts.items():
    print(f"   {k:45s} {v:.3f}  ({v / base['d_qaly']:.0%})")

# ---------------------------------------------------------------- 3. one-way sensitivity analysis
scenarios = [
    ("CardioVex price -15% / +15%", "drug_cost_cardiovex", 6600 * 0.85, 6600 * 1.15),
    ("CV-death HR 1.00 (no effect) / 0.75", "hr_cv_death_cardiovex", 1.00, 0.75),
    ("Utility gain on treatment 0 / 0.025", "utility_gain_cardiovex", 0.0, 0.025),
    ("HHF cost -20% / +20%", "cost_hhf", 18500 * 0.8, 18500 * 1.2),
    ("Discount rate 0% / 5%", "discount_rate", 0.0, 0.05),
    ("Management cost -20% / +20%", "cost_management", P["cost_management"] * 0.8, P["cost_management"] * 1.2),
]
owsa = []
for label, key, low, high in scenarios:
    lo_res = results({**P, key: low})
    hi_res = results({**P, key: high})
    owsa.append(dict(scenario=label, icer_low_value=round(lo_res["icer"]), icer_high_value=round(hi_res["icer"])))
owsa = pd.DataFrame(owsa)
owsa["range"] = (owsa.icer_low_value - owsa.icer_high_value).abs()
owsa = owsa.sort_values("range")
print("\n3. One-way sensitivity analysis (ICER, US$ per QALY)")
print(owsa.drop(columns="range").to_string(index=False))

fig, ax = plt.subplots(figsize=(7.5, 3.8))
for i, r in enumerate(owsa.itertuples()):
    lo, hi = sorted([r.icer_low_value, r.icer_high_value])
    ax.barh(i, hi - base["icer"], left=base["icer"], color="#f5a524")
    ax.barh(i, lo - base["icer"], left=base["icer"], color="#4f9cf9")
ax.axvline(base["icer"], color="black", lw=1)
ax.set_yticks(range(len(owsa)))
ax.set_yticklabels(owsa.scenario, fontsize=8)
ax.set_xlabel("ICER (US$ per QALY gained)")
ax.set_title("Tornado diagram: one-way sensitivity analysis")
fig.tight_layout()
fig.savefig(OUT / "tornado.png", dpi=160)

# ---------------------------------------------------------------- 4. PSA
psa = pd.read_csv(ROOT / "data" / "day3_psa_iterations.csv")
dc = psa.cost_cardiovex - psa.cost_soc
dq = psa.qaly_cardiovex - psa.qaly_soc
wtp = np.arange(0, 250_001, 5_000)
ceac = [((dq * w - dc) > 0).mean() for w in wtp]
print("\n4. PSA (5,000 iterations)")
print(f"   Mean incremental cost ${dc.mean():,.0f}; mean incremental QALYs {dq.mean():.3f}")
for w in (100_000, 150_000):
    print(f"   Probability cost-effective at ${w:,}/QALY: {((dq * w - dc) > 0).mean():.1%}")

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 4))
a1.scatter(dq, dc, s=3, alpha=0.25, color="#4f9cf9")
xs = np.linspace(min(dq.min(), 0), dq.max(), 10)
for w, ls in ((100_000, "--"), (150_000, ":")):
    a1.plot(xs, xs * w, ls, color="#f5a524", label=f"${w // 1000}k/QALY")
a1.axhline(0, color="grey", lw=0.6)
a1.axvline(0, color="grey", lw=0.6)
a1.set_xlabel("Incremental QALYs")
a1.set_ylabel("Incremental cost (US$)")
a1.set_title("Cost-effectiveness plane")
a1.legend(fontsize=8)
a2.plot(wtp / 1000, ceac, color="#4f9cf9", lw=2)
a2.set_xlabel("Willingness to pay (US$ thousand per QALY)")
a2.set_ylabel("Probability cost-effective")
a2.set_ylim(0, 1)
a2.set_title("CEAC")
a2.grid(alpha=0.3)
fig.tight_layout()
fig.savefig(OUT / "psa_plane_ceac.png", dpi=160)

# ---------------------------------------------------------------- 5. budget impact model
B = pd.read_csv(ROOT / "data" / "day3_bim_inputs.csv").set_index("parameter").value.to_dict()


def bim(price: float, replaces_soc_drug: bool = True) -> pd.DataFrame:
    eligible = B["covered_lives"] * B["prevalence_hfpef"] * B["eligible_share"]
    incr_drug = price - B["drug_cost_soc"] if replaces_soc_drug else price
    offset = (B["hhf_rate_soc"] - B["hhf_rate_cardiovex"]) * B["cost_hhf"]
    rows = []
    for year in (1, 2, 3):
        treated = eligible * B[f"share_year{year}"]
        net = treated * (incr_drug - offset)
        rows.append(dict(year=year, eligible=eligible, treated=treated, drug_spend=treated * incr_drug,
                         hhf_offsets=-treated * offset, net_budget_impact=net, pmpm=net / (B["covered_lives"] * 12)))
    return pd.DataFrame(rows)


bim_base = bim(B["drug_cost_cardiovex"])
print("\n5. Budget impact, base case (1,000,000 members)")
print(bim_base.round({"pmpm": 3}).to_string(index=False))
print(f"   3-year net budget impact ${bim_base.net_budget_impact.sum():,.0f}")
scen = []
for label, price, replaces in (("Price -15%", 6600 * 0.85, True), ("Base case", 6600, True), ("Price +15%", 6600 * 1.15, True), ("Pure add-on to GDMT", 6600, False)):
    t = bim(price, replaces)
    scen.append(dict(scenario=label, **{f"pmpm_y{y}": round(v, 3) for y, v in zip(t.year, t.pmpm)}, net_3yr=round(t.net_budget_impact.sum())))
scen = pd.DataFrame(scen)
print("\n   Scenarios (PMPM by year, 3-year net impact)")
print(scen.to_string(index=False))

fig, ax = plt.subplots(figsize=(6.5, 3.5))
xs = np.arange(3)
for i, r in enumerate(scen.itertuples()):
    ax.bar(xs + (i - 1.5) * 0.2, [r.pmpm_y1, r.pmpm_y2, r.pmpm_y3], width=0.2, label=r.scenario)
ax.set_xticks(xs)
ax.set_xticklabels(["Year 1", "Year 2", "Year 3"])
ax.set_ylabel("Net budget impact (US$ PMPM)")
ax.legend(fontsize=8)
ax.grid(axis="y", alpha=0.3)
fig.tight_layout()
fig.savefig(OUT / "bim_pmpm.png", dpi=160)

with pd.ExcelWriter(OUT / "lab3_results.xlsx") as xw:
    pd.DataFrame(
        [("SoC", base["soc"]["cost"], base["soc"]["qaly"], base["soc"]["life_years"]),
         ("CardioVex + SoC", base["cvx"]["cost"], base["cvx"]["qaly"], base["cvx"]["life_years"])],
        columns=["arm", "cost", "qalys", "life_years"],
    ).to_excel(xw, sheet_name="Base case", index=False)
    owsa.drop(columns="range").to_excel(xw, sheet_name="One-way SA", index=False)
    bim_base.to_excel(xw, sheet_name="BIM base case", index=False)
    scen.to_excel(xw, sheet_name="BIM scenarios", index=False)
print(f"\nSaved tables and charts to {OUT}")
