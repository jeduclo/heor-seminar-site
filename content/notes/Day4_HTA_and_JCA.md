# DAY 4 — Health technology assessment and the European joint assessment

**Thursday · Lab 4 · Excel, Word and Python**

By 17:00 each team has merged three Member States' requests into a consolidated assessment scope, checked the trial data for every requested outcome, written a 500-word objective effectiveness narrative and answered three predictable assessor critiques. The lesson: health technology assessment (HTA) assessors reward transparency about gaps more than optimism about results.

### Day 4 checklist

- [ ] Contrast the main HTA agencies and what drives each decision.
- [ ] Explain the European Union (EU) Joint Clinical Assessment (JCA): its scope, process and writing rules.
- [ ] Consolidate Member State requests into the minimum set of population, intervention, comparator and outcomes (PICO) questions.
- [ ] Check the evidence for every requested outcome before declaring it missing.
- [ ] Write an objective relative effectiveness assessment (REA) and evidence-based answers to critiques.

| Time | Block |
|---|---|
| 09:00–09:30 | Day 3 recap quiz |
| 09:30–10:45 | Lecture 4.1: how assessment agencies decide |
| 10:45–11:00 | Break |
| 11:00–12:15 | Lecture 4.2: the European joint assessment |
| 12:15–13:00 | Lunch |
| 13:00–14:45 | Lab 4A: consolidated scope and gap check |
| 14:45–15:00 | Break |
| 15:00–16:00 | Lab 4B: effectiveness narrative and objection handler |
| 16:00–17:00 | Debrief and peer review |

**Reality check.** Under the EU HTA Regulation (HTAR), JCAs began on 12 January 2025 for new cancer medicines and advanced therapy medicinal products (ATMPs). Orphan medicines join on 13 January 2028 and all other centrally authorised medicines on 13 January 2030. A heart-failure drug like CardioVex would not need a JCA until 2030; today's lab rehearses that future.

## Lecture 4.1: how assessment agencies decide

The same evidence lands differently in each market because each agency asks a different question.

| Agency (country) | Core question | Role of economics |
|---|---|---|
| National Institute for Health and Care Excellence (NICE), England | Is it clinically and cost-effective for the National Health Service? | Central: cost per quality-adjusted life year (QALY) against £25,000–£35,000 |
| Canada's Drug Agency (CDA-AMC) | Should public plans reimburse it, and at what price? | Central: the price cut needed to be cost-effective; a national alliance then negotiates |
| Federal Joint Committee (G-BA), advised by the Institute for Quality and Efficiency in Health Care (IQWiG), Germany | Does it add benefit over the appropriate comparator therapy the committee chose? | None at assessment; the added-benefit rating drives the negotiated price |
| Haute Autorité de Santé (HAS), France | How much clinical benefit, and how much improvement in actual clinical benefit (ASMR, rated I to V)? | The rating drives price; an efficiency opinion for high-impact products |
| United States (US) health plans | Value, affordability and place in therapy | Budget impact per member per month, with cost-per-QALY benchmarks |

Two patterns matter. *Cost-effectiveness markets* (England, Canada) need a credible model and comparator evidence to feed it. *Added-benefit markets* (Germany, France) judge the clinical evidence first, against a defined comparator; price follows. In Germany, failing to address the designated comparator can mean "added benefit not proven", whatever the trial showed.

## Lecture 4.2: the European joint assessment

**What a JCA is.** A single EU-level assessment of *relative clinical effectiveness and safety*, run by the HTA Coordination Group (HTACG) in parallel with the European Medicines Agency (EMA) marketing authorisation. It describes effects and how certain they are. It does **not** judge value, cost-effectiveness, price or reimbursement; those stay national. Member States must give due consideration to the report and should not ask again for the same clinical information.

**The process.**

1. **Scoping.** Each Member State states the PICO questions it needs; two assessor countries consolidate them into the final scope.
2. **Dossier.** The developer submits evidence for *every* PICO in the scope by a fixed deadline. Missing data must be declared, not ignored.
3. **Assessment.** The assessors analyse the evidence using HTACG methods guidance on direct and indirect comparisons, multiplicity, subgroups and certainty.
4. **Review.** Patient and clinical experts comment; the developer may correct only factual or technical errors.
5. **Publication.** The report is published shortly after EU marketing authorisation.

**Consolidating PICOs.** Each distinct comparator generally creates its own PICO, because results against one comparator cannot stand in for another. Populations are merged when one contains the other, with narrower groups kept as subpopulations. Outcomes are often pooled into one list that applies to every PICO. The developer cannot argue a PICO away; it can only report that evidence is missing.

**Writing rules for the effectiveness section.**

- Report every outcome in the scope, including "no data submitted".
- Use neutral verbs: "showed", "was", "did not show". Avoid "demonstrated superiority", "robust" or "clinically meaningful" (unless quoting a pre-defined threshold).
- Give effect estimates with 95% confidence intervals (CIs) and the analysis set.
- Separate pre-specified from post hoc analyses.
- State the assumptions of any indirect treatment comparison (ITC) and their likely violations.
- No costs, cost-effectiveness ratios, prices, budget impact or value claims anywhere.

**Answering critiques.** A good response acknowledges the point, gives the facts, adds context or a supporting analysis, and states the remaining uncertainty. It never argues that a non-significant result is "really" a benefit.

## Lab 4A: consolidated scope and gap check

**Files:** `day4_pico_requests.csv`, `day2_apexhf_patients.csv`, `lab4_pico_and_gaps.py`, template `lab4_jca_rea_template.docx`.

**The requests.** Abbreviations used below: heart failure with preserved ejection fraction (HFpEF), left ventricular ejection fraction (LVEF), New York Heart Association (NYHA) class, estimated glomerular filtration rate (eGFR, a kidney-function measure), guideline-directed medical therapy (GDMT), cardiovascular (CV), hospitalisation for heart failure (HHF), Kansas City Cardiomyopathy Questionnaire Clinical Summary Score (KCCQ-CSS) and the EuroQol 5-dimension, 5-level questionnaire (EQ-5D-5L).

| Member State | Population | Comparator | Outcomes |
|---|---|---|---|
| Country A | HFpEF (LVEF of 50% or more), NYHA II–III | Empagliflozin + GDMT | CV death, HHF, KCCQ-CSS, grade 3–4 adverse events |
| Country B | HFpEF (LVEF of 50% or more), NYHA II–IV | Dapagliflozin + GDMT or empagliflozin + GDMT | All-cause mortality, CV death, HHF, EQ-5D-5L |
| Country C | HFpEF (LVEF of 50% or more), NYHA II–III, eGFR of 30 or more | GDMT alone (placebo-controlled) | CV death, HHF, renal composite, discontinuations |

### Task 1: consolidate the scope (Excel, 40 minutes)

Merge the requests into the minimum number of distinct PICOs that satisfies all three countries. Columns: PICO number, population (with subpopulations), intervention, comparator, outcomes, requesting countries, available evidence, gap, handling. Then run the script, which builds the same matrix from the request file:

```bash
python code/lab4_pico_and_gaps.py
```

<details>
<summary>Model answer: three PICOs, one per comparator</summary>

| PICO | Comparator | Requested by | Available evidence | Main gaps |
|---|---|---|---|---|
| 1 | GDMT alone (placebo + GDMT) | Country C | APEX-HF, direct, NYHA II–III | NYHA IV not enrolled; eGFR subgroup needs a post hoc analysis |
| 2 | Empagliflozin + GDMT | Countries A and B | Bucher ITC via placebo: primary endpoint and first HHF | No head-to-head trial; LVEF mismatch |
| 3 | Dapagliflozin + GDMT | Country B | None submitted, but an ITC is feasible from DAPA-Sim | No direct or indirect evidence yet |

Population for all three: adults with HFpEF (LVEF of 50% or more), NYHA II–IV, with subpopulations NYHA II–III and eGFR of 30 or more. Outcomes pooled for all three: all-cause mortality, CV death, HHF, KCCQ-CSS, EQ-5D-5L, renal composite, grade 3–4 adverse events, discontinuations. Report the trial's primary composite too.

Also accept four PICOs if a team splits out NYHA IV and explains why. Reject one PICO per country, or a single PICO that merges the two drugs into one "sodium-glucose cotransporter 2 (SGLT2) inhibitor" comparator without justification.

</details>

### Task 2: check before you declare a gap (Python, 25 minutes)

The dossier team had marked all-cause mortality as "not available". Check the patient file before agreeing. The script looks at which outcome columns exist and computes all-cause mortality.

<details>
<summary>Model answer</summary>

| Outcome | Direct evidence vs GDMT | Evidence vs SGLT2 inhibitors | Action |
|---|---|---|---|
| All-cause mortality | **Available in the patient file**: 41 deaths (6.8%) vs 46 (7.7%); hazard ratio (HR) 0.88 (95% CI 0.58–1.34; p = 0.56) | No ITC | Report it |
| CV death | Available | ITC possible | Report |
| HHF | Available | ITC available | Report |
| KCCQ-CSS | Available | No ITC | Report |
| EQ-5D-5L | Not collected | — | Declare missing |
| Renal composite | Not collected | — | Declare missing; ask the client |
| Grade 3–4 adverse events | Not submitted | — | Ask the client for trial data |
| Discontinuations | Not submitted | — | Ask the client for trial data |

The eGFR of 30 or more subpopulation (post hoc): 1,158 patients; primary endpoint 80/575 vs 110/583; HR 0.72 (95% CI 0.54–0.96).

Lesson: a gap declared without checking the data is an error an assessor will find.

</details>

## Lab 4B: effectiveness narrative and objection handler

### Task 3: JCA effectiveness section (Word, about 500 words)

Use `lab4_jca_rea_template.docx`. Cover PICO 1 and PICO 2 and state what was not submitted for PICO 3. Follow the writing rules; report missing outcomes explicitly.

<details>
<summary>Model text</summary>

> **PICO 1: CardioVex + GDMT vs GDMT alone**
>
> Evidence comes from one randomised, double-blind, placebo-controlled phase 3 trial, APEX-HF (N = 1,200; 600 per arm; median follow-up 24 months). The trial enrolled adults with LVEF of 50% or more and NYHA class II–III. Patients in NYHA class IV were not enrolled.
>
> The primary endpoint, CV death or first HHF, occurred in 84 patients (14.0%) receiving CardioVex and 114 (19.0%) receiving placebo (HR 0.72; 95% CI 0.55–0.94; p = 0.016). First HHF occurred in 63 (10.5%) and 90 (15.0%) patients (HR 0.68; 95% CI 0.50–0.93; p = 0.015). CV death occurred in 27 (4.5%) and 31 (5.2%) patients (HR 0.86; 95% CI 0.51–1.44; p = 0.56). Death from any cause occurred in 41 (6.8%) and 46 (7.7%) patients (HR 0.88; 95% CI 0.58–1.34). Whether components were tested in a pre-specified hierarchy should be confirmed from the statistical analysis plan.
>
> In the post hoc subpopulation with eGFR of 30 or more (n = 1,158), the HR for the primary endpoint was 0.72 (95% CI 0.54–0.96).
>
> The mean change in KCCQ-CSS from baseline to month 12 was +8.4 points with CardioVex and +2.9 with placebo (difference 5.5 points; 95% CI 3.8–7.2; p < 0.001).
>
> Symptomatic hypotension was reported in 6.8% of patients receiving CardioVex and 4.2% receiving placebo (risk difference 2.7 percentage points; p = 0.041).
>
> No data were submitted for EQ-5D-5L, renal composite, grade 3–4 adverse events or discontinuations due to adverse events.
>
> **PICO 2: CardioVex + GDMT vs SGLT2 inhibitor + GDMT**
>
> No randomised trial compares CardioVex directly with empagliflozin or dapagliflozin. An anchored indirect comparison (Bucher method), with placebo plus GDMT as the common comparator, estimated an HR of 0.91 (95% CI 0.68–1.22) for CardioVex versus empagliflozin on the primary endpoint. Using the empagliflozin trial's LVEF of 50% or more subgroup, the HR was 0.86 (95% CI 0.63–1.17).
>
> The comparison assumes the trials are similar in factors that modify the treatment effect. APEX-HF enrolled patients with LVEF of 50% or more; the empagliflozin trial enrolled LVEF above 40%. If the effect of either treatment differs by LVEF, the full-population estimate may be biased, in an unknown direction. Population-adjusted methods were not submitted. No indirect comparison was submitted for outcomes other than the primary endpoint and first HHF.
>
> **PICO 3: CardioVex + GDMT vs dapagliflozin + GDMT**
>
> No evidence was submitted, although the systematic literature review identified a placebo-controlled dapagliflozin trial in patients with LVEF above 40%.
>
> **Certainty and applicability**
>
> For PICO 1 the evidence comes from one double-blind trial with 198 primary events; the CI for the primary endpoint excludes 1.0, with an upper bound of 0.94. The CV-death estimate is imprecise: its interval is compatible with a 49% reduction or a 44% increase. For PICO 2 the indirect estimate is imprecise and rests on an untested similarity assumption. Results apply to adults with LVEF of 50% or more and NYHA class II–III receiving GDMT; they cannot be extended to NYHA class IV.

</details>

### Task 4: objection handler (Word, 30 minutes)

Use `lab4_objection_handler_template.docx`. Columns: critique; acknowledge; evidence; context or supporting analysis; residual uncertainty. Answer:

1. "No statistically significant reduction in CV death alone."
2. "The indirect comparison with empagliflozin is imprecise and has an LVEF threshold mismatch."
3. "Higher symptomatic hypotension rate in older patients."

For critique 3, the script tabulates hypotension by age group.

<details>
<summary>Model answer</summary>

Symptomatic hypotension by age group (descriptive; the trial was not powered for subgroups):

| Age group | CardioVex | Placebo |
|---|---|---|
| Under 65 | 0/89 (0.0%) | 2/100 (2.0%) |
| 65–74 | 11/280 (3.9%) | 7/260 (2.7%) |
| 75 or over | 30/231 (13.0%) | 16/240 (6.7%) |

| Critique | Acknowledge | Evidence | Context or supporting analysis | Residual uncertainty |
|---|---|---|---|---|
| 1. No significant CV-death reduction | Agreed: HR 0.86 (95% CI 0.51–1.44; p = 0.56) | APEX-HF was powered for the composite; only 58 CV deaths occurred. The composite was significant (HR 0.72), driven by first HHF (HR 0.68). All-cause mortality: HR 0.88 (0.58–1.34) | HHF is a patient-relevant outcome linked to later death and readmission | No mortality benefit can be claimed; longer follow-up or pooled data needed |
| 2. Imprecise ITC with an LVEF mismatch | Agreed on both points | HR 0.91 (0.68–1.22) with full populations; 0.86 (0.63–1.17) with the comparator's LVEF of 50% or more subgroup | Planned: matching-adjusted indirect comparison with APEX-HF patient data; network meta-analysis adding dapagliflozin | Relative effect vs SGLT2 inhibitors remains uncertain; no claim of superiority or equivalence |
| 3. More hypotension in older patients | Agreed: 13.0% vs 6.7% at age 75 or over; overall 6.8% vs 4.2% (p = 0.041) | Age-group table above; add severity, serious events and discontinuations from the trial data | Subgroup results are descriptive. Overall about one extra case per 38 treated vs one primary event prevented per 20 | Risk in older and frail patients is less certain; blood-pressure monitoring as in the product information; post-authorisation safety data will add evidence |

</details>

## Debrief and recap quiz

One team plays the assessor and reads its harshest critique; another responds live. Common errors:

- One PICO per country (too many), or one PICO for all (merges comparators).
- Outcomes declared missing without checking the data.
- Any mention of cost-effectiveness, budget impact or price in the effectiveness text.
- Answers that reframe CV death as "a favourable trend".

**Recap quiz (Friday 09:00)**

1. When will a non-orphan, non-cancer medicine first need a JCA?
2. Name two things a JCA report must not contain.
3. Why does each distinct comparator usually become its own PICO?
4. In Germany, what decides the negotiated price of a new medicine?
5. Write the first sentence of a good answer to "CV death was not significant".

<details>
<summary>Answers</summary>

1. For applications from 13 January 2030.
2. Any two of: cost-effectiveness results, prices, budget impact, reimbursement recommendations, value judgments.
3. Each comparator needs its own effect estimate and evidence; results against one cannot stand in for another.
4. The added-benefit rating from the G-BA, informed by IQWiG, against the appropriate comparator therapy.
5. For example: "We agree that APEX-HF did not show a statistically significant difference in CV death alone (HR 0.86; 95% CI 0.51–1.44)."

</details>
