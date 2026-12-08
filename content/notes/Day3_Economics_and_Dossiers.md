# DAY 3 — Economic value and value dossiers

**Wednesday · Lab 3 · Excel, Word and Python**

By 17:00 each team has rebuilt CardioVex's cost-effectiveness model in Excel and Python, found what drives its result, built a 3-year budget model for a 1-million-member health plan and drafted two dossier sections. The lesson: the same model results are written differently for a global master document and for a United States (US) formulary committee.

### Day 3 checklist

- [ ] Explain the quality-adjusted life year (QALY), discounting, a Markov model, the incremental cost-effectiveness ratio (ICER) and net monetary benefit (NMB).
- [ ] Rebuild a two-state Markov model and reproduce the client's totals.
- [ ] Find which inputs drive the ICER with a one-way sensitivity analysis.
- [ ] Read probabilistic sensitivity analysis (PSA) output as a cost-effectiveness plane and a cost-effectiveness acceptability curve (CEAC).
- [ ] Build a budget impact model (BIM) with per-member-per-month (PMPM) impact.
- [ ] Write economic evidence for a Global Value Dossier (GVD) and an Academy of Managed Care Pharmacy (AMCP) dossier in a non-promotional tone.

| Time | Block |
|---|---|
| 09:00–09:30 | Day 2 recap quiz |
| 09:30–10:45 | Lecture 3.1: cost-utility analysis |
| 10:45–11:00 | Break |
| 11:00–12:15 | Lecture 3.2: budget impact and value dossiers |
| 12:15–13:00 | Lunch |
| 13:00–14:45 | Lab 3A: model, sensitivity analysis and budget impact |
| 14:45–15:00 | Break |
| 15:00–16:00 | Lab 3B: dossier writing |
| 16:00–17:00 | Debrief and peer review |

## Lecture 3.1: cost-utility analysis

**The QALY.** A QALY weights each year of life by a utility between 0 (dead) and 1 (full health): two years at utility 0.7 make 1.4 QALYs. Utilities usually come from the EuroQol 5-dimension, 5-level questionnaire (EQ-5D-5L), valued against a country's population preferences.

**The Markov model.** A cohort moves between health states in fixed cycles. Each state carries a cost and a utility per cycle; the treatment changes the transition probabilities. CardioVex's teaching model has two states, alive and dead, and annual cycles:

1. Each year, a share of the cohort dies: the cardiovascular (CV) death hazard (multiplied by CardioVex's hazard ratio (HR) of 0.86 in the CardioVex arm) plus a non-CV death hazard.
2. Patients alive pay the drug cost, a management cost and hospitalisation costs (annual hospitalisation for heart failure (HHF) rate × $18,500).
3. Patients alive accrue the utility for their arm, minus 0.10 QALY per HHF event.
4. Half-cycle correction: each cycle counts the average of the alive share at its start and end.
5. Future costs and QALYs are discounted at 3% a year, because value received later counts less today.

**The ICER.** The extra cost per extra QALY:

$$
\text{ICER} = \frac{C_{\text{new}} - C_{\text{standard}}}{E_{\text{new}} - E_{\text{standard}}} = \frac{\Delta C}{\Delta E}
$$

Compare it with a willingness-to-pay threshold. The US has no official threshold; the Institute for Clinical and Economic Review uses $100,000–$150,000 per QALY as a benchmark range. In England, the National Institute for Health and Care Excellence (NICE) has used £25,000–£35,000 per QALY since April 2026. Canada's Drug Agency (CDA-AMC) publishes no fixed threshold.

**NMB.** NMB = ΔE × threshold − ΔC. A positive NMB means cost-effective at that threshold, and NMBs are easier to average than ratios.

**Uncertainty.** A one-way sensitivity analysis moves one input at a time and shows the results as a tornado diagram. A PSA draws every input from a distribution thousands of times. The scatter of incremental costs and QALYs is the cost-effectiveness plane; the share of draws that are cost-effective at each threshold is the CEAC.

## Lecture 3.2: budget impact and value dossiers

**Budget impact.** A cost-utility analysis (CUA) asks "is it good value?". A budget impact analysis asks "can we afford it?". It estimates the change in one payer's spending over 1–5 years, without discounting, because the payer pays real money each year.

1. Eligible patients = covered lives × prevalence × share eligible for the drug.
2. Patients treated = eligible patients × market share in that year.
3. Drug spend = patients treated × incremental drug cost.
4. Cost offsets = patients treated × events avoided per year × cost per event.
5. Net budget impact = drug spend − offsets.
6. PMPM = net budget impact ÷ (covered lives × 12).

Plans think in PMPM. As a rough rule, a single drug under about $0.10 PMPM is seen as small, and above $0.50 draws scrutiny.

**GVD.** The manufacturer's internal master evidence document, written by the global health economics and outcomes research (HEOR) team and adapted by country teams for local submissions. Typical sections: executive summary and value messages; disease burden; current care and unmet need; clinical value; economic value (often Section 4.2 or 5); references.

**AMCP Format dossier.** The US standard for sharing clinical and economic evidence with health plans and pharmacy benefit managers. Version 5.0 (April 2024) is used here; AMCP planned version 6.0 for October 2026, so check amcp.org before a real project. Key points:

- A dossier is sent when a plan asks for it. Before approval it goes out under pre-approval information exchange (PIE) and must call the product investigational.
- Sections cover an executive summary, product and disease information, clinical evidence, economic value and modelling, other supporting evidence, and references.
- Models should be transparent and adaptable to the plan's own inputs. Budget impact and PMPM matter more to plans than lifetime ICERs.
- The tone is objective and referenced: no promotional words, no unsupported comparisons, safety given equal weight.

| Feature | GVD | AMCP dossier |
|---|---|---|
| Audience | Internal global and country teams | US formulary decision-makers |
| Scope | All markets | US only |
| Economic emphasis | CUA, plus BIM templates | BIM and PMPM first; CUA supporting |
| Tone | Internal; may include strategy | External; strictly non-promotional |

## Lab 3A: model, sensitivity analysis and budget impact

**Files:** `day3_markov_inputs.csv`, `day3_psa_iterations.csv`, `day3_bim_inputs.csv`, `lab3_economics.py`, workbook sheets `Inputs`, `L3_Markov`, `L3_CUA`, `L3_Price`, `L3_BIM`.

**The client's model results** (lifetime, US payer perspective, 3% discount rate):

| Arm | Total cost | Total QALYs |
|---|---|---|
| CardioVex plus guideline-directed medical therapy (GDMT) | $118,400 | 5.42 |
| GDMT alone | $96,200 | 5.10 |

PSA: 78% probability of cost-effectiveness at $100,000 per QALY and 94% at $150,000 per QALY.

### Task 1: rebuild the model (Excel, 45 minutes)

Open the starter workbook. In `L3_Markov`, fill the yellow cells for cycle 1, then copy down to cycle 35. The formulas you need:

```text
Death probability (standard care) = 1 - EXP(-(-LN(1 - p_cv_death_soc) + h_non_cv_death))
Alive at end of cycle         = alive at start × (1 - death probability)
Alive at mid-cycle            = (start + end) / 2
Discount factor (cycle t)     = 1 / (1 + 3%)^(t - 1)
Discounted cost in cycle t    = mid-cycle alive × annual cost per patient alive × discount factor
```

Here standard of care (SoC) means GDMT alone. Then complete `L3_CUA`: incremental cost, incremental QALYs, ICER and NMB at $100,000 and $150,000.

Check your work with the script:

```bash
python code/lab3_economics.py
```

<details>
<summary>Model answer</summary>

| Result | Value |
|---|---|
| Standard of care: cost, QALYs, life years | $96,200; 5.100; 9.512 |
| CardioVex plus GDMT: cost, QALYs, life years | $118,400; 5.420; 9.825 |
| Incremental cost | $22,200 |
| Incremental QALYs | 0.320 |
| ICER | $69,374 per QALY ($69,375 from the rounded totals the dossier reports) |
| NMB at $100,000 / $150,000 per QALY | $9,800 / $25,800 |

Report ICERs from unrounded totals in a technical report; a dossier that quotes rounded totals should make clear which it used.

</details>

### Task 2: where does the QALY gain come from? (Python, 15 minutes)

The script splits the 0.32 QALY gain into its sources. Read the output and write two sentences for the client.

<details>
<summary>Model answer</summary>

| Source | QALYs | Share |
|---|---|---|
| Longer survival (CV-death HR 0.86) | 0.168 | 52% |
| Better quality of life on treatment | 0.128 | 40% |
| Fewer hospitalisations | 0.025 | 8% |

About half the QALY gain comes from a CV-death effect that was not statistically significant in APEX-HF (HR 0.86; 95% confidence interval (CI) 0.51–1.44). Any assessor will test a scenario with no mortality effect, so the dossier must show it.

</details>

### Task 3: one-way sensitivity analysis (Python and Excel, 20 minutes)

Read the tornado diagram from the script. Then, in `L3_Price`, show how the ICER and Year 3 PMPM move with a ±15% price change. Cost is linear in price: new incremental cost = base incremental cost + (price change) × CardioVex discounted life years.

<details>
<summary>Model answer</summary>

| Scenario | ICER (US$ per QALY) |
|---|---|
| CV-death HR 1.00 (no mortality effect) / 0.75 | 125,048 / 54,707 |
| Utility gain on treatment 0 / 0.025 | 115,419 / 50,690 |
| CardioVex price −15% / +15% | 38,980 / 99,769 |
| Discount rate 0% / 5% | 64,080 / 72,700 |
| HHF cost −20% / +20% | 71,925 / 66,824 |
| Management cost −20% / +20% | 68,507 / 70,241 |

![Tornado diagram](/img/lab3/tornado.png)

The two most influential inputs are the mortality effect and the utility gain, and both rest on weak evidence. With no mortality effect the ICER rises to about $125,000 per QALY, above the lower US benchmark.

</details>

### Task 4: read the PSA (Python, 10 minutes)

<details>
<summary>Model answer</summary>

Mean incremental cost $22,200 and mean incremental QALYs 0.320. Probability cost-effective: 78.2% at $100,000 per QALY and 93.8% at $150,000 per QALY.

![Cost-effectiveness plane and CEAC](/img/lab3/psa_plane_ceac.png)

</details>

### Task 5: 3-year budget impact (Excel, 25 minutes)

In `L3_BIM`, build one column per year: market share, patients treated, drug spend, HHF offsets, net budget impact and PMPM. State the drug-cost assumption: the base case treats $6,600 as the full regimen cost replacing $4,200, so the incremental drug cost is $2,400. Then run the pure add-on scenario, where CardioVex's whole $6,600 is extra.

<details>
<summary>Model answer</summary>

Eligible patients: 1,000,000 × 1.2% × 60% = 7,200. Offset per treated patient-year: (0.080 − 0.055) × $18,500 = $462.50, which covers 19% of the $2,400 drug cost.

| Row | Year 1 | Year 2 | Year 3 | 3-year total |
|---|---|---|---|---|
| Market share | 5% | 12% | 20% | — |
| Patients treated | 360 | 864 | 1,440 | — |
| Incremental drug spend | $864,000 | $2,073,600 | $3,456,000 | $6,393,600 |
| HHF cost offsets | −$166,500 | −$399,600 | −$666,000 | −$1,232,100 |
| Net budget impact | $697,500 | $1,674,000 | $2,790,000 | $5,161,500 |
| PMPM | $0.06 | $0.14 | $0.23 | — |

| Scenario | Year 3 PMPM | 3-year net impact |
|---|---|---|
| Price −15% | $0.11 | $2,524,140 |
| Base case | $0.23 | $5,161,500 |
| Price +15% | $0.35 | $7,798,860 |
| Pure add-on to GDMT | $0.74 | $16,350,300 |

![Budget impact per member per month](/img/lab3/bim_pmpm.png)

The drug-cost assumption moves Year 3 PMPM more than threefold, far more than a ±15% price change. Always state it.

</details>

## Lab 3B: dossier writing

### Task 6: GVD Section 4.2, economic value (Word, about 400 words)

Use `lab3_gvd_section_4_2_template.docx`. Present the CUA and PSA results objectively, link fewer hospitalisations to the cost offsets, and state the assumptions and limits. No words like "highly" or "compelling".

<details>
<summary>Model text</summary>

> **4.2 Economic value**
>
> A lifetime Markov cost-utility model estimated the cost-effectiveness of CardioVex added to GDMT, compared with GDMT alone, in adults with heart failure with preserved ejection fraction (HFpEF; left ventricular ejection fraction of 50% or more, New York Heart Association (NYHA) class II–III), from a US payer perspective. Costs and outcomes were discounted at 3% per year. Treatment effects came from APEX-HF, in which CardioVex reduced the risk of CV death or first HHF (HR 0.72; 95% confidence interval (CI) 0.55–0.94) and of first HHF (HR 0.68; 95% CI 0.50–0.93) versus placebo over a median 24 months [ref].
>
> *Base case.* CardioVex plus GDMT was associated with discounted costs of $118,400 and 5.42 QALYs per patient, compared with $96,200 and 5.10 QALYs for GDMT alone. The incremental cost was $22,200 and the incremental gain 0.32 QALYs, an ICER of $69,375 per QALY gained. NMB was $9,800 at a willingness to pay of $100,000 per QALY and $25,800 at $150,000 per QALY [ref].
>
> *Uncertainty.* In PSA, the probability that CardioVex was cost-effective was 78% at $100,000 per QALY and 94% at $150,000 per QALY. In one-way analyses, the ICER was most sensitive to the CV-death effect ($125,048 per QALY with no effect) and to the utility gain on treatment ($115,419 per QALY with none) [ref].
>
> *Link between clinical and economic outcomes.* Fewer HHF events reduce costs: the annual HHF rate fell from 0.080 to 0.055 per patient-year, which at $18,500 per event offsets $462.50 per treated patient-year, about 19% of the $2,400 incremental drug cost.
>
> *Limitations.* Efficacy comes from one trial with 24 months' follow-up, extrapolated over a lifetime. About half the QALY gain depends on a CV-death effect that was not statistically significant (HR 0.86; 95% CI 0.51–1.44). The model compares CardioVex with GDMT alone; the anchored indirect comparison with empagliflozin (HR 0.91; 95% CI 0.68–1.22) does not support a separate base-case comparison, so markets where sodium-glucose cotransporter 2 inhibitors are standard care need adapted analyses. Symptomatic hypotension was more frequent with CardioVex (6.8% vs 4.2%); its costs and disutility should be added in local adaptations.
>
> *Local adaptation.* Replace US costs, utilities, discount rate and thresholds with local reference-case values before use.

</details>

### Task 7: AMCP executive summary (Word, about 1.5 pages)

Use `lab3_amcp_executive_summary_template.docx`, with four headings: product overview; place in therapy; clinical evidence summary; economic value and budget impact. Lead the economics with PMPM, report safety beside efficacy, and give every number a reference marker. Before approval the dossier is shared under PIE, so call CardioVex investigational.

<details>
<summary>Model text</summary>

> **1. Product overview.** CardioVex (vexagliflozin) is an investigational oral, once-daily therapy proposed for adults with HFpEF and NYHA class II–III symptoms, added to GDMT. Anticipated approval: [date]. Net annual cost assumed in the economic models: $6,600 per patient [ref].
>
> **2. Place in therapy.** Sodium-glucose cotransporter 2 inhibitors (empagliflozin, dapagliflozin) are recommended for this population [ref]. CardioVex would be used with GDMT in symptomatic patients. No head-to-head data against those drugs exist, and patients with NYHA class IV symptoms were not studied.
>
> **3. Clinical evidence summary.** In the phase 3 APEX-HF trial (N = 1,200; median follow-up 24 months), CardioVex plus GDMT reduced CV death or first HHF vs placebo plus GDMT (14.0% vs 19.0%; HR 0.72; 95% CI 0.55–0.94; number needed to treat 20) [ref]. First HHF fell from 15.0% to 10.5% (HR 0.68; 95% CI 0.50–0.93). CV death did not differ significantly (4.5% vs 5.2%; HR 0.86; 95% CI 0.51–1.44). The Kansas City Cardiomyopathy Questionnaire Clinical Summary Score improved by 5.5 points vs placebo at month 12 (95% CI 3.8–7.2). Symptomatic hypotension occurred in 6.8% vs 4.2% (number needed to harm 38). An anchored indirect comparison with empagliflozin showed no significant difference on the primary endpoint (HR 0.91; 95% CI 0.68–1.22).
>
> **4. Economic value and budget impact.** For a commercial plan with 1,000,000 members and 7,200 eligible patients, projected net budget impact is $0.06, $0.14 and $0.23 PMPM in Years 1–3 at uptake of 5%, 12% and 20%, after HHF offsets of $462.50 per treated patient-year [ref]. A ±15% price change gives a Year 3 range of $0.11–$0.35 PMPM. An adaptable Excel model is available for plans to enter their own population, uptake and costs. In a lifetime cost-utility model the ICER was $69,375 per QALY gained vs GDMT alone, with a 78% probability of cost-effectiveness at $100,000 per QALY; without a CV-death effect it was about $125,000 per QALY [ref].

The disease statements in section 2 are placeholders to be referenced from the economic and burden review; they are not part of the synthetic data.

</details>

## Debrief and recap quiz

Common errors:

- Using 12,000 patients (all diagnosed) instead of 7,200 (eligible).
- Dividing net impact by 1,000,000 instead of 12,000,000 member-months.
- Discounting a budget impact model.
- Applying market share to drug costs but not to offsets.
- Dossier text that calls the ICER "highly cost-effective", or that leaves out hypotension or the mortality scenario.

**Recap quiz (Thursday 09:00)**

1. Incremental cost is $22,200 and incremental QALYs are 0.32. What is the ICER?
2. What is the NMB at $100,000 per QALY?
3. Why is a budget impact model not discounted?
4. Net budget impact in Year 2 is $1,674,000 for 1,000,000 members. What is the PMPM?
5. Which single input, if set to "no effect", pushes the ICER above $100,000 per QALY, and why does that matter?

<details>
<summary>Answers</summary>

1. $22,200 ÷ 0.32 = $69,375 per QALY.
2. 0.32 × $100,000 − $22,200 = $9,800.
3. It shows the cash a payer actually spends each year, so it uses nominal amounts.
4. $1,674,000 ÷ 12,000,000 = $0.14.
5. The CV-death HR (about $125,000 per QALY at HR 1.00). The trial did not show a significant CV-death effect, so the base case rests on an uncertain assumption.

</details>
