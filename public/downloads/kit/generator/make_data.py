"""CardioVex seminar: synthetic datasets for all six labs.

Run from the kit folder:   python generator/make_data.py
Writes the student files to data/ and the true parameters to truth/ (facilitators only).

Every value is invented for training. CardioVex (vexagliflozin), APEX-HF, EMPEROR-Sim,
DAPA-Sim and NovaCardia Therapeutics are fictional.
Each dataset has its own seeded random stream, so changing one file never changes another.
"""
from pathlib import Path
import json

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
TRUTH = ROOT / "truth"
DATA.mkdir(exist_ok=True)
TRUTH.mkdir(exist_ok=True)


def save(df: pd.DataFrame, name: str) -> None:
    df.to_csv(DATA / name, index=False)
    print(f"  {name:38s} {len(df):>6,} rows")


# ---------------------------------------------------------------------------
# Day 1: literature review records and two reviewers' screening decisions
# ---------------------------------------------------------------------------
def day1() -> None:
    records = pd.DataFrame(
        [
            ("R01", "APEX-HF primary efficacy of vexagliflozin", "Adults, HFpEF (LVEF >= 50%)", "Phase 3 RCT", "CV death / HHF", 1200, 2026, "Full paper"),
            ("R02", "Empagliflozin in HFpEF (EMPEROR-Sim)", "Adults, HF with LVEF > 40%", "Phase 3 RCT", "CV death / HHF", 5988, 2024, "Full paper"),
            ("R03", "Vexagliflozin in reduced-EF heart failure", "Adults, HFrEF (LVEF <= 40%)", "Phase 3 RCT", "CV death / HHF", 950, 2025, "Full paper"),
            ("R04", "Real-world cost of HFpEF hospitalisations in the US", "Adults, HFpEF", "Retrospective claims", "Annual HHF cost", 14200, 2025, "Full paper"),
            ("R05", "APEX-HF interim congress abstract", "Adults, HFpEF (LVEF >= 50%)", "Phase 3 RCT", "CV death / HHF", 1200, 2025, "Congress abstract"),
            ("R06", "Case series of diuretic resistance in HFpEF", "Adults, HFpEF", "Case series", "Symptom relief", 18, 2023, "Full paper"),
            ("R07", "Dapagliflozin vs placebo in preserved EF (DAPA-Sim)", "Adults, HF with LVEF > 40%", "Phase 3 RCT", "CV death / HHF", 6263, 2024, "Full paper"),
            ("R08", "Paediatric cardiomyopathy outcomes registry", "Children < 18 years", "Cohort", "Survival", 310, 2022, "Full paper"),
            ("R09", "Cost-effectiveness of SGLT2 inhibitors in UK HFpEF", "Adults, HFpEF", "Markov model", "ICER / QALY", None, 2025, "Full paper"),
            ("R10", "Editorial: the future of HFpEF management", "General HFpEF", "Narrative editorial", "None", None, 2026, "Editorial"),
        ],
        columns=["record_id", "title", "population", "design", "key_outcome", "n", "year", "publication_type"],
    )
    records["n"] = records["n"].astype("Int64")
    save(records, "day1_slr_records.csv")

    # Two reviewers screen independently. Two planted conflicts: R02 and R05.
    r1 = {"R01": "", "R02": "", "R03": "E1", "R04": "E4", "R05": "", "R06": "E2", "R07": "", "R08": "E1", "R09": "E4", "R10": "E2"}
    r2 = {"R01": "", "R02": "E1", "R03": "E1", "R04": "E4", "R05": "E3", "R06": "E2", "R07": "", "R08": "E1", "R09": "E4", "R10": "E2"}
    rows = []
    for reviewer, decisions in (("Reviewer 1", r1), ("Reviewer 2", r2)):
        for rid, code in decisions.items():
            rows.append((rid, reviewer, "Exclude" if code else "Include", code))
    save(pd.DataFrame(rows, columns=["record_id", "reviewer", "decision", "exclusion_code"]), "day1_reviewer_decisions.csv")


# ---------------------------------------------------------------------------
# Day 2: APEX-HF patient-level data (1,200 patients) and published results
# ---------------------------------------------------------------------------
EVENT_SEED = 16  # chosen so the replication matches the published hazard ratios


def _event_skeleton(seed: int) -> pd.DataFrame:
    """Follow-up and event times. Event counts are fixed; only their timing is random."""
    rng = np.random.default_rng(seed)
    n = 600
    rows = []
    # (first HHF, CV death without prior HHF, CV death after HHF, non-CV death)
    plan = {"CardioVex": (63, 21, 6, 14), "Placebo": (90, 24, 7, 15)}
    for arm, (n_hhf, n_cvd_nohhf, n_cvd_afterhhf, n_ncv) in plan.items():
        fu = rng.uniform(12, 36, n)
        idx = rng.permutation(n)
        hhf_ids = idx[:n_hhf]
        cvd1 = idx[n_hhf : n_hhf + n_cvd_nohhf]
        ncv = idx[n_hhf + n_cvd_nohhf : n_hhf + n_cvd_nohhf + n_ncv]
        cvd2 = hhf_ids[:n_cvd_afterhhf]
        t_hhf = np.full(n, np.nan)
        t_cvd = np.full(n, np.nan)
        t_ncv = np.full(n, np.nan)
        for i in hhf_ids:
            t_hhf[i] = fu[i] * rng.beta(1.0, 1.25 if arm == "Placebo" else 1.0)
        for i in cvd2:
            t_cvd[i] = t_hhf[i] + (fu[i] - t_hhf[i]) * rng.uniform(0.1, 0.9)
        for i in cvd1:
            t_cvd[i] = fu[i] * rng.beta(1.1, 1.0)
        for i in ncv:
            t_ncv[i] = fu[i] * rng.uniform(0.05, 0.95)
        for i in range(n):
            rows.append(dict(arm=arm, fu=fu[i], t_hhf=t_hhf[i], t_cvd=t_cvd[i], t_ncv=t_ncv[i]))
    return pd.DataFrame(rows)


def day2() -> dict:
    d = _event_skeleton(EVENT_SEED)
    rng = np.random.default_rng(2026_02)
    n = len(d)

    # Baseline characteristics
    d["age"] = np.clip(np.round(rng.normal(72, 8, n)), 45, 95).astype(int)
    d["sex"] = rng.choice(["Female", "Male"], n, p=[0.48, 0.52])
    d["region"] = rng.choice(["North America", "Europe", "Asia-Pacific"], n, p=[0.35, 0.45, 0.20])
    d["nyha_class"] = rng.choice(["II", "III"], n, p=[0.70, 0.30])
    d["lvef_pct"] = np.clip(np.round(rng.normal(58, 6, n)), 50, 78).astype(int)
    d["egfr"] = np.clip(np.round(rng.normal(62, 18, n)), 20, 120).astype(int)

    # Outcomes derived from the event skeleton (all times in months)
    inf = np.inf
    end = np.fmin(d.fu, np.fmin(d.t_cvd.fillna(inf), d.t_ncv.fillna(inf)))
    t_first = np.fmin(d.t_hhf.fillna(inf), d.t_cvd.fillna(inf))
    d["event_primary"] = (t_first <= end).astype(int)
    d["time_primary"] = np.where(d.event_primary == 1, t_first, end)
    d["event_hhf"] = (d.t_hhf.fillna(inf) <= end).astype(int)
    d["time_hhf"] = np.where(d.event_hhf == 1, d.t_hhf, end)
    d["event_cv_death"] = (d.t_cvd.fillna(inf) <= end).astype(int)
    d["time_cv_death"] = np.where(d.event_cv_death == 1, d.t_cvd, end)
    d["death_any"] = (d.t_cvd.notna() | d.t_ncv.notna()).astype(int)
    d["time_death_any"] = np.fmin(d.fu, np.fmin(d.t_cvd.fillna(inf), d.t_ncv.fillna(inf)))
    d["followup_months"] = d["time_death_any"]

    # Kansas City Cardiomyopathy Questionnaire Clinical Summary Score (KCCQ-CSS), 0-100
    d["kccq_baseline"] = np.clip(np.round(rng.normal(56, 18, n), 1), 5, 100)
    alive12 = d.time_death_any >= 12
    observed = alive12 & (rng.uniform(size=n) > 0.03)
    change = np.full(n, np.nan)
    for arm, mean in (("CardioVex", 8.4), ("Placebo", 2.9)):
        m = observed & (d.arm == arm)
        z = rng.normal(0, 1, m.sum())
        z = (z - z.mean()) / z.std(ddof=1)
        change[m.values] = mean + 14.5 * z
    change = np.round(change, 1)
    # Keep the month-12 score inside 0-100 by moving the baseline, so the change itself is untouched.
    has = ~np.isnan(change)
    lo = np.where(has, np.maximum(0, -change), 0)
    hi = np.where(has, np.minimum(100, 100 - change), 100)
    d["kccq_baseline"] = np.clip(d["kccq_baseline"], lo, hi).round(1)
    d["kccq_change_m12"] = change
    d["kccq_m12"] = (d.kccq_baseline + d.kccq_change_m12).round(1)

    # Symptomatic hypotension: 41 (CardioVex) and 25 (placebo); more frequent at older ages on CardioVex
    d["hypotension"] = 0
    for arm, count, slope in (("CardioVex", 41, 0.09), ("Placebo", 25, 0.03)):
        idx = d.index[d.arm == arm]
        w = np.exp(slope * (d.loc[idx, "age"] - 72))
        pick = rng.choice(idx, size=count, replace=False, p=(w / w.sum()).values)
        d.loc[pick, "hypotension"] = 1

    d = d.sample(frac=1, random_state=7).reset_index(drop=True)
    d.insert(0, "patient_id", [f"APX{i:04d}" for i in range(1, n + 1)])
    cols = [
        "patient_id", "arm", "age", "sex", "region", "nyha_class", "lvef_pct", "egfr",
        "time_primary", "event_primary", "time_hhf", "event_hhf", "time_cv_death", "event_cv_death",
        "time_death_any", "death_any", "kccq_baseline", "kccq_m12", "kccq_change_m12", "hypotension",
    ]
    out = d[cols].copy()
    for c in ["time_primary", "time_hhf", "time_cv_death", "time_death_any", "kccq_m12", "kccq_change_m12"]:
        out[c] = out[c].round(2)
    save(out, "day2_apexhf_patients.csv")

    published = pd.DataFrame(
        [
            ("APEX-HF", "vexagliflozin", "LVEF >= 50%", 1200, "Overall", "Primary composite", 0.72, 0.55, 0.94),
            ("APEX-HF", "vexagliflozin", "LVEF >= 50%", 1200, "Overall", "First HHF", 0.68, 0.50, 0.93),
            ("APEX-HF", "vexagliflozin", "LVEF >= 50%", 1200, "Overall", "CV death", 0.86, 0.51, 1.44),
            ("EMPEROR-Sim", "empagliflozin", "LVEF > 40%", 5988, "Overall", "Primary composite", 0.79, 0.70, 0.89),
            ("EMPEROR-Sim", "empagliflozin", "LVEF > 40%", 5988, "Overall", "First HHF", 0.72, 0.61, 0.85),
            ("EMPEROR-Sim", "empagliflozin", "LVEF > 40%", 5988, "Overall", "CV death", 0.92, 0.77, 1.10),
            ("EMPEROR-Sim", "empagliflozin", "LVEF > 40%", 5988, "LVEF >= 50% subgroup", "Primary composite", 0.84, 0.71, 0.99),
            ("DAPA-Sim", "dapagliflozin", "LVEF > 40%", 6263, "Overall", "Primary composite", 0.81, 0.72, 0.91),
            ("DAPA-Sim", "dapagliflozin", "LVEF > 40%", 6263, "Overall", "First HHF", 0.77, 0.67, 0.89),
            ("DAPA-Sim", "dapagliflozin", "LVEF > 40%", 6263, "Overall", "CV death", 0.89, 0.75, 1.06),
            ("DAPA-Sim", "dapagliflozin", "LVEF > 40%", 6263, "LVEF >= 50% subgroup", "Primary composite", 0.83, 0.70, 0.98),
        ],
        columns=["trial", "drug_vs_placebo", "lvef_entry", "n", "population", "endpoint", "hr", "ci_low", "ci_high"],
    )
    save(published, "day2_published_results.csv")
    return {"event_seed": EVENT_SEED, "hypotension_events": {"CardioVex": 41, "Placebo": 25}}


# ---------------------------------------------------------------------------
# Day 3: teaching Markov model inputs, budget impact inputs, PSA output
# ---------------------------------------------------------------------------
MARKOV = [
    ("start_age", 72, "years", "APEX-HF mean age"),
    ("horizon_cycles", 35, "annual cycles", "Lifetime (to age 107)"),
    ("discount_rate", 0.03, "per year", "US reference case"),
    ("p_cv_death_soc", 0.026, "annual probability", "APEX-HF placebo arm, about 5.2% over 2 years"),
    ("hr_cv_death_cardiovex", 0.86, "hazard ratio", "APEX-HF point estimate (not statistically significant)"),
    ("h_non_cv_death", 0.048012, "annual hazard", "Calibrated to the client model"),
    ("hhf_rate_soc", 0.080, "events per patient-year", "BIM inputs"),
    ("hhf_rate_cardiovex", 0.055, "events per patient-year", "BIM inputs"),
    ("cost_hhf", 18500, "US$ per event", "BIM inputs"),
    ("drug_cost_soc", 4200, "US$ per year", "GDMT regimen"),
    ("drug_cost_cardiovex", 6600, "US$ per year", "CardioVex regimen, net price"),
    ("cost_management", 4433.87, "US$ per year alive", "Calibrated to the client model"),
    ("utility_hfpef", 0.544182, "per year alive", "Calibrated; EQ-5D, NYHA II-III"),
    ("utility_gain_cardiovex", 0.012994, "per year alive", "Calibrated; KCCQ mapped to EQ-5D"),
    ("disutility_hhf", 0.10, "QALY per event", "Assumption"),
]


def day3() -> dict:
    save(pd.DataFrame(MARKOV, columns=["parameter", "value", "unit", "source"]), "day3_markov_inputs.csv")

    bim = pd.DataFrame(
        [
            ("covered_lives", 1_000_000, "members"),
            ("prevalence_hfpef", 0.012, "share of members"),
            ("eligible_share", 0.60, "share of diagnosed"),
            ("drug_cost_cardiovex", 6600, "US$ per patient-year"),
            ("drug_cost_soc", 4200, "US$ per patient-year"),
            ("cost_hhf", 18500, "US$ per event"),
            ("hhf_rate_soc", 0.080, "events per patient-year"),
            ("hhf_rate_cardiovex", 0.055, "events per patient-year"),
            ("share_year1", 0.05, "of eligible"),
            ("share_year2", 0.12, "of eligible"),
            ("share_year3", 0.20, "of eligible"),
        ],
        columns=["parameter", "value", "unit"],
    )
    save(bim, "day3_bim_inputs.csv")

    # PSA output of the client's full model: 5,000 iterations of incremental cost and QALYs.
    rng = np.random.default_rng(2026_04)
    k = 5000
    sd_c, sd_q, rho = 12000.0, 0.118648, 0.4341
    cov = [[sd_c**2, rho * sd_c * sd_q], [rho * sd_c * sd_q, sd_q**2]]
    x = rng.multivariate_normal([0, 0], cov, k)
    x = (x - x.mean(axis=0))  # centre exactly on the base case
    d_cost = 22200 + x[:, 0]
    d_qaly = 0.32 + x[:, 1]
    cost_soc = 96200 + rng.normal(0, 9000, k)
    qaly_soc = 5.10 + rng.normal(0, 0.35, k)
    psa = pd.DataFrame(
        {
            "iteration": np.arange(1, k + 1),
            "cost_soc": np.round(cost_soc, 0),
            "qaly_soc": np.round(qaly_soc, 4),
            "cost_cardiovex": np.round(cost_soc + d_cost, 0),
            "qaly_cardiovex": np.round(qaly_soc + d_qaly, 4),
        }
    )
    save(psa, "day3_psa_iterations.csv")
    dc = psa.cost_cardiovex - psa.cost_soc
    dq = psa.qaly_cardiovex - psa.qaly_soc
    return {
        "psa_p_ce_100k": float(((dq * 100000 - dc) > 0).mean()),
        "psa_p_ce_150k": float(((dq * 150000 - dc) > 0).mean()),
    }


# ---------------------------------------------------------------------------
# Day 4: Member State PICO requests (one row per requested outcome)
# ---------------------------------------------------------------------------
def day4() -> None:
    req = {
        "Country A": ("HFpEF, LVEF >= 50%", "II-III", "none", ["Empagliflozin + GDMT"], ["CV death", "HHF", "KCCQ-CSS", "Grade 3-4 adverse events"]),
        "Country B": ("HFpEF, LVEF >= 50%", "II-IV", "none", ["Dapagliflozin + GDMT", "Empagliflozin + GDMT"], ["All-cause mortality", "CV death", "HHF", "EQ-5D-5L"]),
        "Country C": ("HFpEF, LVEF >= 50%", "II-III", "eGFR >= 30", ["GDMT alone"], ["CV death", "HHF", "Renal composite", "Discontinuations"]),
    }
    rows = []
    for country, (pop, nyha, renal, comps, outs) in req.items():
        for comp in comps:
            for o in outs:
                rows.append((country, pop, nyha, renal, comp, o))
    save(pd.DataFrame(rows, columns=["member_state", "population", "nyha_classes", "renal_restriction", "comparator", "outcome"]), "day4_pico_requests.csv")


# ---------------------------------------------------------------------------
# Day 5: synthetic congress calendar
# ---------------------------------------------------------------------------
def day5() -> None:
    cal = pd.DataFrame(
        [
            ("APEX-HF primary manuscript", "Journal", "2026-11-15", "2027-02-15", "Cardiologists"),
            ("AMCP Annual", "Congress", "2026-12-15", "2027-04-20", "US payers"),
            ("ISPOR Annual", "Congress", "2027-01-15", "2027-05-16", "HEOR, payers"),
            ("ESC Congress", "Congress", "2027-03-10", "2027-08-27", "Cardiologists"),
            ("AMCP Nexus", "Congress", "2027-06-01", "2027-10-18", "US payers"),
            ("ISPOR Europe", "Congress", "2027-06-15", "2027-11-08", "HTA bodies, HEOR"),
        ],
        columns=["venue", "type", "submission_deadline", "event_date", "main_audience"],
    )
    save(cal, "day5_venue_calendar.csv")


# ---------------------------------------------------------------------------
# Day 6: proposal inputs and the AI-extracted evidence table (3 planted errors)
# ---------------------------------------------------------------------------
def day6() -> None:
    rates = pd.DataFrame(
        [("Director", 400), ("Manager", 300), ("Senior Research Associate", 220), ("Research Associate", 160), ("Editor or designer", 180), ("Project manager", 175)],
        columns=["role", "rate_usd_per_hour"],
    )
    save(rates, "day6_role_rates.csv")
    plan = [
        ("Systematic literature review", "Director", 20), ("Systematic literature review", "Manager", 60),
        ("Systematic literature review", "Senior Research Associate", 180), ("Systematic literature review", "Research Associate", 300),
        ("AMCP dossier", "Director", 25), ("AMCP dossier", "Manager", 70), ("AMCP dossier", "Senior Research Associate", 200),
        ("AMCP dossier", "Research Associate", 80), ("AMCP dossier", "Editor or designer", 40),
        ("Abstract and poster", "Director", 8), ("Abstract and poster", "Manager", 16),
        ("Abstract and poster", "Senior Research Associate", 40), ("Abstract and poster", "Editor or designer", 30),
        ("Project management", "Manager", 24), ("Project management", "Project manager", 120),
    ]
    save(pd.DataFrame(plan, columns=["workstream", "role", "hours"]), "day6_hours_plan.csv")
    tasks = pd.DataFrame(
        [
            ("Kickoff and SLR protocol", "Systematic literature review", 1, 3, "Protocol sign-off"),
            ("Searches", "Systematic literature review", 4, 5, ""),
            ("Screening (AI-assisted, dual human)", "Systematic literature review", 5, 9, ""),
            ("Dossier outline", "AMCP dossier", 8, 8, "Outline sign-off"),
            ("Extraction, risk of bias, ITC update, report", "Systematic literature review", 9, 12, "SLR report review (weeks 13-14)"),
            ("Dossier drafting and budget impact adaptation", "AMCP dossier", 10, 18, ""),
            ("Abstract drafting", "Abstract and poster", 14, 16, "Abstract sign-off (week 17)"),
            ("Dossier v1 and client medical-legal review", "AMCP dossier", 18, 20, "Medical-legal review"),
            ("Poster development and dossier v2", "Abstract and poster", 20, 23, "Poster review"),
            ("Final files and close-out", "Project management", 24, 24, "Final acceptance"),
            ("Weekly status calls", "Project management", 1, 24, ""),
        ],
        columns=["task", "workstream", "start_week", "end_week", "client_gate"],
    )
    save(tasks, "day6_workplan.csv")
    ai = pd.DataFrame(
        [
            ("APEX-HF sample size", "N = 1,200 (600 per arm)", "APEX-HF primary"),
            ("Primary composite hazard ratio", "HR 0.72 (95% CI 0.55-0.94; p = 0.016)", "APEX-HF primary"),
            ("CV death", "Statistically significant 14% reduction (p = 0.015)", "APEX-HF primary"),
            ("Lifetime QALYs", "5.42 vs 5.10 for standard of care", "US Markov model"),
            ("Base-case ICER", "$69,375 per QALY", "US Markov model"),
            ("KCCQ-CSS improvement", "+5.5 points vs placebo (below MCID of 10 points)", "APEX-HF PROs"),
            ("US plan eligible patients", "12,000 drug-eligible HFpEF patients per 1M lives", "US BIM inputs"),
        ],
        columns=["metric", "ai_extracted_value", "source_document"],
    )
    save(ai, "day6_ai_extraction.csv")


if __name__ == "__main__":
    print("Writing datasets to data/:")
    truth = {}
    day1()
    truth["day2"] = day2()
    truth["day3"] = day3()
    day4()
    day5()
    day6()
    truth["planted_ai_errors"] = ["CV death", "KCCQ-CSS improvement", "US plan eligible patients"]
    (TRUTH / "truth.json").write_text(json.dumps(truth, indent=2))
    print("Wrote truth/truth.json (check values for facilitators).")
