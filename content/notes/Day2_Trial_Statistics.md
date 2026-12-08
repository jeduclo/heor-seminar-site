# DAY 2 — Trial statistics and value messages

**Tuesday · Lab 2 · Excel, Word and Python**

By 17:00 each team has re-analysed the 1,200-patient APEX-HF dataset, turned relative effects into absolute ones, audited six draft claims and written value messages for three audiences. The core lesson: APEX-HF supports a hospitalisation benefit, not a mortality benefit, and not superiority over empagliflozin.

### Day 2 checklist

- [ ] Read and explain a hazard ratio (HR), its 95% confidence interval (CI) and its p-value.
- [ ] Convert relative effects into absolute risk reduction (ARR), number needed to treat (NNT) and number needed to harm (NNH).
- [ ] Draw Kaplan-Meier (KM) curves and explain why they differ from crude proportions.
- [ ] Judge a patient-reported outcome (PRO) change against its minimal clinically important difference (MCID).
- [ ] Run a Bucher indirect treatment comparison (ITC) and state its assumptions.
- [ ] Write claims that are accurate and balanced, and fix ones that are not.

| Time | Block |
|---|---|
| 09:00–09:30 | Day 1 recap quiz |
| 09:30–10:45 | Lecture 2.1: relative and absolute effects |
| 10:45–11:00 | Break |
| 11:00–12:15 | Lecture 2.2: patient-reported outcomes, safety and indirect comparisons |
| 12:15–13:00 | Lunch |
| 13:00–14:45 | Lab 2A: re-analyse the trial and audit claims |
| 14:45–15:00 | Break |
| 15:00–16:00 | Lab 2B: value message matrix |
| 16:00–17:00 | Debrief and peer review |

## Lecture 2.1: relative and absolute effects

**Time-to-event outcomes.** Heart-failure trials measure the *time* until an event happens. Patients who leave the study or reach its end without an event are *censored*: we know they were event-free up to that point, but not after.

**The hazard ratio.** HR compares the event rate between arms at any moment of follow-up. In APEX-HF the primary endpoint, cardiovascular (CV) death or first hospitalisation for heart failure (HHF), has an HR of 0.72: on average the event rate on CardioVex was 28% lower than on placebo. The HR assumes this ratio stays roughly constant over time (proportional hazards); check the curves.

**Confidence intervals and p-values.** The 95% CI is the range of effects compatible with the data. If an HR's CI excludes 1.0, the result is statistically significant at the 5% level. A p-value is the probability of a result at least this extreme if the drug truly had no effect; it is *not* the probability that the drug works. A non-significant result (CV death, p = 0.56) is not proof of no effect. It means the trial could not tell.

**Relative and absolute.** Relative effects (HR, relative risk) travel fairly well between populations. Absolute effects depend on the baseline risk, and they are what budgets and patients feel.

| Measure | Formula | APEX-HF primary endpoint |
|---|---|---|
| Relative risk reduction (approximate) | 1 − HR | 1 − 0.72 = 28% |
| ARR | Risk on control − risk on treatment | 19.0% − 14.0% = 5.0 percentage points |
| NNT | 1 ÷ ARR, rounded up | 1 ÷ 0.050 = 20 over the trial's follow-up |
| NNH | 1 ÷ absolute risk increase, rounded up | Calculated in the lab |

Always give the time frame with an NNT ("over 24 months"). Round NNT and NNH up to the next whole patient.

**Crude proportions and KM estimates.** The 19.0% and 14.0% above are crude: events divided by patients randomised. Because follow-up ranged from 12 to 36 months, crude proportions understate the risk at a fixed time. The KM method uses every patient's follow-up and handles censoring, so it gives the cumulative risk at, say, 24 months. You will see the two disagree in the lab.

**Composite endpoints.** A composite gains statistical power by pooling events. Its weakness is that one component can drive the result. In APEX-HF the benefit comes from HHF (HR 0.68); CV death (HR 0.86; CI 0.51–1.44) is not significant. Component counts do not add up to the composite (63 + 27 = 90, not 84) because the composite counts only each patient's *first* event: a patient hospitalised and later dying counts once.

## Lecture 2.2: patient-reported outcomes, safety and indirect comparisons

**PROs.** The Kansas City Cardiomyopathy Questionnaire Clinical Summary Score (KCCQ-CSS) runs from 0 to 100, higher is better, and measures heart-failure symptoms and physical limitation. Its MCID is about 5 points. APEX-HF shows a between-arm difference of +5.5 points (95% CI 3.8–7.2). The point estimate meets the MCID, but the lower CI bound (3.8) does not. The honest framing is "a statistically significant improvement whose point estimate reached the MCID". Responder analyses (the share of patients improving by at least 5 points) speak to clinicians, if pre-specified.

**Safety.** Report harms in the same absolute terms as benefits. Symptomatic hypotension rose by 2.7 percentage points (6.8% vs 4.2%). A balanced message sets NNT beside NNH.

**Indirect comparisons.** No trial compares CardioVex with empagliflozin, but both were compared with placebo. The Bucher method compares them through that common comparator, on the log scale:

$$
\ln HR_{\text{CardioVex vs empagliflozin}} = \ln HR_{\text{CardioVex vs placebo}} - \ln HR_{\text{empagliflozin vs placebo}}
$$

The standard error (SE) of a log HR comes from its CI, and the SEs of the two trials combine:

$$
SE = \frac{\ln(\text{upper}) - \ln(\text{lower})}{2 \times 1.96}, \qquad SE_{\text{ITC}} = \sqrt{SE_1^2 + SE_2^2}
$$

**Worked example.** The empagliflozin trial (EMPEROR-Sim) reports HR 0.79 (0.70–0.89) against placebo.

1. ln 0.72 = −0.329 and ln 0.79 = −0.236. The difference is −0.093, so HR = e^−0.093 = 0.91.
2. SE for APEX-HF = (ln 0.94 − ln 0.55) ÷ 3.92 = 0.137. SE for EMPEROR-Sim = (ln 0.89 − ln 0.70) ÷ 3.92 = 0.061.
3. SE of the comparison = √(0.137² + 0.061²) = 0.150, so the 95% CI is e^(−0.093 ± 1.96 × 0.150) = 0.68 to 1.22.

The CI is wider than either trial's: indirect comparisons always lose precision, and the smaller trial dominates the uncertainty.

**Assumptions.** An anchored ITC is valid only if the trials are similar in the factors that change the treatment effect (*effect modifiers*). This is the transitivity assumption. Here the left ventricular ejection fraction (LVEF) entry criteria differ: 50% or more in APEX-HF, above 40% in EMPEROR-Sim. Ways to deal with it:

- use the comparator trial's LVEF of 50% or more subgroup (you will do this in the lab);
- matching-adjusted indirect comparison (MAIC), which reweights APEX-HF patients to match the other trial;
- simulated treatment comparison (STC), which adjusts with a regression model;
- network meta-analysis (NMA), which brings dapagliflozin and other trials into one network.

**Reading the ITC.** HR 0.91 (0.68–1.22) is compatible with anything from a 32% lower to a 22% higher event rate than empagliflozin. That supports "no statistically significant difference" with caveats. It does not support "better". It does not prove "equivalent" either, because no equivalence margin was set.

**Claims discipline.** In the United States (US), communications with payers must be consistent with the approved label and based on competent and reliable scientific evidence. Health technology assessment (HTA) bodies punish overstatement with lost credibility. Safe rules:

- Lead with the primary endpoint and its exact statistics.
- Never call a non-significant result a benefit, a reduction or a trend.
- Never imply superiority from an ITC whose CI crosses 1.0.
- Give the time frame and the absolute effect next to the relative one.
- Put harms beside benefits, in the same units.

## Lab 2A: re-analyse the trial and audit claims

**Files:** `day2_apexhf_patients.csv` (one row per patient), `day2_published_results.csv`, `lab2_trial_statistics.py`, workbook sheets `L2_Absolute` and `L2_ITC`.

**The patient file.** 1,200 rows, one per patient: arm, age, sex, region, New York Heart Association (NYHA) functional class, LVEF, kidney function, time and event flag for each endpoint (months), all-cause death, KCCQ-CSS at baseline and month 12, and symptomatic hypotension.

### Task 1: absolute effects (Excel, 25 minutes)

In sheet `L2_Absolute`, enter the event counts and compute crude risk, ARR and NNT for the primary endpoint and first HHF, and NNH for symptomatic hypotension. Use formulas, and round with `=ROUNDUP(1/H4,0)`.

<details>
<summary>Model answer</summary>

| Endpoint | CardioVex | Placebo | Absolute difference | NNT or NNH |
|---|---|---|---|---|
| Primary endpoint | 84/600 (14.0%) | 114/600 (19.0%) | ARR 5.0 points | NNT 20 |
| First HHF | 63/600 (10.5%) | 90/600 (15.0%) | ARR 4.5 points | NNT 23 (22.2 rounded up) |
| CV death | 27/600 (4.5%) | 31/600 (5.2%) | Not significant | Do not report an NNT |
| Symptomatic hypotension | 41/600 (6.8%) | 25/600 (4.2%) | Increase 2.7 points | NNH 38 (37.5 rounded up) |

Talking point: over the trial, treating about 20 patients prevented one primary event, while about one extra patient in 38 had symptomatic hypotension.

</details>

### Task 2: replicate the published results (Python, 35 minutes)

Run the script and compare its output with the published clinical study report values in `day2_published_results.csv`.

```bash
python code/lab2_trial_statistics.py
```

The Cox model for each endpoint takes three lines:

```python
from lifelines import CoxPHFitter
cph = CoxPHFitter().fit(pts[["time_primary", "event_primary", "treated"]], "time_primary", "event_primary")
print(cph.summary.loc["treated", ["exp(coef)", "exp(coef) lower 95%", "exp(coef) upper 95%", "p"]])
```

<details>
<summary>Model answer: replication check</summary>

| Endpoint | Published HR (95% CI; p) | Your replication |
|---|---|---|
| Primary endpoint | 0.72 (0.55–0.94); 0.016 | 0.72 (0.54–0.95); 0.020 |
| First HHF | 0.68 (0.50–0.93); 0.015 | 0.68 (0.49–0.94); 0.019 |
| CV death | 0.86 (0.51–1.44); 0.56 | 0.86 (0.51–1.44); 0.57 |
| KCCQ-CSS difference, month 12 | +5.5 (3.8–7.2) | +5.5 (3.8–7.2) |

The point estimates match. Confidence limits differ in the second decimal, which is normal when a replication uses a simpler model than the trial's pre-specified one. In a dossier, quote the published values and keep the replication as your check.

Kaplan-Meier risk at 24 months is 20.2% on placebo and 13.9% on CardioVex: an ARR of 6.2 points and an NNT of 17, not 20. Crude proportions understate risk because many patients were followed for less than 24 months. State which method you used.

![Kaplan-Meier curves, primary endpoint](/img/lab2/km_primary.png)

Responders (KCCQ-CSS gain of 5 points or more): 60.4% on CardioVex vs 43.0% on placebo.

</details>

### Task 3: Bucher ITC (Excel or Python, 20 minutes)

In sheet `L2_ITC` (or from the script's output), compute CardioVex vs empagliflozin and vs dapagliflozin, using the full trial populations and the LVEF of 50% or more subgroups.

<details>
<summary>Model answer</summary>

| Comparison, primary endpoint | HR (95% CI) | p |
|---|---|---|
| vs empagliflozin, full trial (LVEF above 40%) | 0.91 (0.68–1.22) | 0.54 |
| vs empagliflozin, LVEF of 50% or more subgroup | 0.86 (0.63–1.17) | 0.34 |
| vs dapagliflozin, full trial | 0.89 (0.66–1.19) | 0.43 |
| vs dapagliflozin, LVEF of 50% or more subgroup | 0.87 (0.63–1.19) | 0.38 |

![Forest plot of the indirect comparisons](/img/lab2/itc_forest.png)

Using the better-matched subgroup moves the point estimate from 0.91 to 0.86, but every interval still crosses 1.0. Conclusion: no statistically significant difference from either sodium-glucose cotransporter 2 (SGLT2) inhibitor, and the result is sensitive to the population used. The client report quoted p = 0.53 for the first row; the replication gives 0.54 because it starts from rounded confidence limits.

</details>

### Task 4: claims audit (Word, 30 minutes)

Write three compliant claims and three non-compliant (overstated) ones. For each non-compliant claim, say what is wrong and write a corrected version. Your non-compliant set must include one implying a CV-mortality benefit and one implying superiority over empagliflozin.

<details>
<summary>Model answer</summary>

| Claim | Verdict | Problem and correction |
|---|---|---|
| In APEX-HF, CardioVex plus guideline-directed medical therapy (GDMT) reduced CV death or first HHF vs placebo plus GDMT (HR 0.72; 95% CI 0.55–0.94; p = 0.016) over a median 24 months; NNT 20. | Compliant | — |
| The primary result was driven mainly by fewer first HHF events (10.5% vs 15.0%; HR 0.68); CV death alone did not differ significantly (HR 0.86; 95% CI 0.51–1.44). | Compliant | — |
| An anchored ITC found no statistically significant difference vs empagliflozin (HR 0.91; 95% CI 0.68–1.22); the trials differed in LVEF entry criteria. | Compliant | — |
| CardioVex reduces cardiovascular death by 14%. | Non-compliant | HR 0.86 is not significant (p = 0.56). Use the second claim. |
| CardioVex outperforms empagliflozin, with 9% fewer events. | Non-compliant | The ITC CI crosses 1.0 and the populations differ. Use the third claim. |
| CardioVex delivers meaningful quality-of-life gains for every patient. | Non-compliant | KCCQ-CSS measures symptoms and physical limitation; the lower CI bound is below the MCID; a group mean says nothing about every patient. Correct: "KCCQ-CSS improved by 5.5 points vs placebo at month 12 (95% CI 3.8–7.2), a point estimate above the 5-point MCID." |

Bonus non-compliant claim: "Safety similar to placebo." Symptomatic hypotension was significantly higher (6.8% vs 4.2%).

</details>

## Lab 2B: value message matrix

### Task 5: one dataset, three audiences (Word or Excel, 60 minutes)

Write a two-sentence message for each audience, with columns for the key statistic, its source row and the caveat that must go with it.

1. A US commercial payer's pharmacy director: hospitalisations avoided, NNT, safety monitoring.
2. A European HTA clinical assessor: primary endpoint, certainty, comparator evidence, missing data; reacts badly to anything promotional.
3. A community cardiologist: patient benefit, symptoms, safety in practice, who to treat.

<details>
<summary>Model answer</summary>

| Audience | Message | Key statistic | Required caveat |
|---|---|---|---|
| US payer | Over 24 months, treating 23 patients with heart failure with preserved ejection fraction (HFpEF) with CardioVex plus GDMT prevented one first heart-failure hospitalisation vs placebo plus GDMT (15.0% vs 10.5%; HR 0.68). Symptomatic hypotension occurred in one extra patient per 38 treated (6.8% vs 4.2%). | NNT 23; NNH 38 | No significant effect on CV death; no head-to-head data vs SGLT2 inhibitors |
| HTA assessor | In APEX-HF (N = 1,200), CardioVex plus GDMT reduced CV death or first HHF vs placebo plus GDMT (HR 0.72; 95% CI 0.55–0.94), driven by first HHF; CV death alone was not significantly different (HR 0.86; 95% CI 0.51–1.44). No head-to-head data vs SGLT2 inhibitors exist; an anchored ITC vs empagliflozin showed no significant difference (HR 0.91; 95% CI 0.68–1.22), with uncertainty from differing LVEF criteria. | HRs with CIs | Transitivity; missing outcomes |
| Cardiologist | For patients with LVEF of 50% or more and NYHA class II–III symptoms already on GDMT, adding CardioVex lowered first heart-failure hospitalisations from 15.0% to 10.5% over the trial and improved KCCQ-CSS by 5.5 points vs placebo at month 12. Symptomatic hypotension was more common (6.8% vs 4.2%), especially in patients aged 75 or over. | Absolute HHF rates; KCCQ-CSS | NYHA class IV not studied; no mortality benefit shown |

</details>

## Debrief and recap quiz

Teams read their non-compliant claims aloud; the room spots the flaw before the team explains it. Common errors:

- NNT for HHF given as 22 (it rounds up to 23).
- "Reduces CV death by 14%."
- "Comparable to empagliflozin" with no mention of the interval's width or the LVEF mismatch.
- KCCQ-CSS framed as "meaningful in all patients".

**Recap quiz (Wednesday 09:00)**

1. The control risk is 15.0% and the treatment risk 10.5%. What are the ARR and NNT?
2. Why can't a payer claim be built on the CV-death result?
3. Write one accurate sentence about a KCCQ-CSS difference of 5.5 points (3.8–7.2) with an MCID of 5.
4. Why is a Bucher ITC's CI wider than either trial's?
5. Why did the KM-based NNT (17) differ from the crude NNT (20)?

<details>
<summary>Answers</summary>

1. ARR 4.5 percentage points; NNT = 1 ÷ 0.045 = 22.2, rounded up to 23.
2. HR 0.86 with CI 0.51–1.44 (p = 0.56) is not statistically significant, so no benefit can be claimed.
3. "CardioVex improved KCCQ-CSS by 5.5 points vs placebo at month 12 (95% CI 3.8–7.2), a point estimate at or above the 5-point MCID."
4. The variances of both trials add up, so the uncertainty of each carries into the comparison.
5. Crude proportions divide by everyone randomised, including patients followed for less than 24 months; KM estimates the risk at 24 months using each patient's follow-up.

</details>
