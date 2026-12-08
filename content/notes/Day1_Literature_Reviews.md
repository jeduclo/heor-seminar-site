# DAY 1 — Literature reviews and evidence gap mapping

**Monday · Lab 1 · Excel, Word and Python**

By 17:00 each team has screened 10 records with a partner, measured how well the two reviewers agreed, reconciled the counts in a flow diagram and written a 250-word gap memo. The memo explains why CardioVex, a fictional heart-failure drug, needs an indirect treatment comparison (ITC) with empagliflozin.

### Day 1 checklist

- [ ] Choose between a systematic literature review (SLR) and a targeted literature review (TLR), and defend the choice.
- [ ] Write eligibility criteria for population, intervention, comparator, outcomes and study design (PICOS) that serve the planned analysis.
- [ ] Screen records with a fixed exclusion hierarchy and compute Cohen's kappa for two reviewers.
- [ ] Report counts in a Preferred Reporting Items for Systematic reviews and Meta-Analyses (PRISMA) 2020 flow diagram and check that they add up.
- [ ] Write a gap memo that recommends how to fill each gap.

| Time | Block |
|---|---|
| 09:00–09:30 | Welcome, case briefing, pre-quiz |
| 09:30–10:45 | Lecture 1.1: review types, protocols and eligibility |
| 10:45–11:00 | Break |
| 11:00–12:15 | Lecture 1.2: searching, screening, flow diagrams and bias |
| 12:15–13:00 | Lunch |
| 13:00–14:45 | Lab 1A: eligibility table, screening and reviewer agreement |
| 14:45–15:00 | Break |
| 15:00–16:00 | Lab 1B: flow diagram and gap memo |
| 16:00–17:00 | Debrief and peer review |

## The shared case: CardioVex

All week you work on one fictional drug. Every number comes from the synthetic datasets on the **Data, code and downloads** page.

| Item | Detail |
|---|---|
| Product | CardioVex (vexagliflozin), oral, once daily |
| Indication | Adults with heart failure with preserved ejection fraction (HFpEF): left ventricular ejection fraction (LVEF) of 50% or more, with New York Heart Association (NYHA) class II–III symptoms |
| Pivotal trial | APEX-HF: phase 3, double-blind, placebo-controlled randomised controlled trial (RCT) |
| Patients | 1,200 (600 CardioVex plus guideline-directed medical therapy (GDMT); 600 placebo plus GDMT) |
| Follow-up | Median 24 months |
| Primary endpoint | Cardiovascular (CV) death or first hospitalisation for heart failure (HHF) |
| Main comparator in practice | Empagliflozin plus GDMT; no head-to-head trial exists |

The headline result: CardioVex lowered the primary endpoint from 19.0% to 14.0% of patients. The benefit came mostly from fewer hospitalisations. The CV-death result alone was not statistically significant. You will see why that matters on every day of the seminar.

## Lecture 1.1: review types, protocols and eligibility

**Why reviews come first.** Every later deliverable rests on the literature: the dossier's clinical section, the comparator evidence in a health technology assessment (HTA), the model's inputs and the network for any ITC. A review that misses a trial, or includes the wrong one, breaks everything downstream.

**Two kinds of review.**

| Feature | SLR | TLR |
|---|---|---|
| Used for | HTA submissions, ITC networks, journal publication | Internal scoping, disease background, quick landscape checks |
| Protocol | Written before searching; often registered on PROSPERO | Brief plan that may change |
| Sources | MEDLINE, Embase, Cochrane CENTRAL, congress abstracts, trial registries, HTA reports | One or two databases, focused search strings |
| Screening | Two reviewers work independently; a third resolves conflicts | Usually one reviewer, sometimes with a 10–20% check |
| Bias assessment | A formal tool for every included study | Optional or narrative |
| Typical time | 3–6 months | 2–6 weeks |
| Weakness | Slow and costly | Not reproducible; HTA bodies will not accept it as the evidence base |

Rule of thumb: if an HTA body, a journal or an ITC will rely on it, it must be an SLR. If only your own team reads it, a TLR is usually enough. Many projects run a TLR first to scope the field.

**The protocol.** Before searching, an SLR protocol fixes the question, the PICOS criteria, the databases and dates, the search strategy, the screening process, the data to extract, the bias tool and the planned synthesis. Later changes are allowed but must be recorded and justified.

**Eligibility criteria.** PICOS sets who and what counts:

- **Population**: who the evidence must be about (age, disease, severity, prior therapy).
- **Intervention**: the treatment of interest.
- **Comparator**: what it is compared with.
- **Outcomes**: what must be measured.
- **Study design**: what kind of study counts.

The key skill is setting PICOS for what the evidence will be *used for*. If an ITC is planned, the review must capture the trials of every comparator in the network, not just trials of your product. Setting the population exactly to your product's label is a classic error. Here, the trials of the sodium-glucose cotransporter 2 (SGLT2) inhibitors empagliflozin and dapagliflozin enrolled LVEF above 40%. A review limited to LVEF of 50% or more would exclude them, and the network would have no links.

## Lecture 1.2: searching, screening, flow diagrams and bias

**Building a search.** Combine blocks for population, intervention and design with AND; put synonyms within a block together with OR. Use both controlled vocabulary (MeSH in MEDLINE, Emtree in Embase) and free text. Add a validated filter for randomised trials.

```text
#1 "Heart Failure"/exp OR "heart failure":ti,ab OR HFpEF:ti,ab OR "preserved ejection fraction":ti,ab
#2 vexagliflozin:ti,ab OR empagliflozin:ti,ab OR dapagliflozin:ti,ab OR "SGLT2 inhibitor*":ti,ab
#3 randomized controlled trial/exp OR random*:ti,ab OR placebo:ti,ab
#4 #1 AND #2 AND #3
```

Also search congress abstracts and trial registries such as ClinicalTrials.gov, because new trials appear there first.

**Screening.** Screening runs in two stages: titles and abstracts, then full texts. Two reviewers decide independently, then compare. Their agreement beyond chance is measured with **Cohen's kappa**:

$$
\kappa = \frac{p_o - p_e}{1 - p_e}
$$

Here $p_o$ is the share of records on which the reviewers agree and $p_e$ is the agreement expected by chance. A kappa above 0.6 is usually acceptable; below that, retrain the reviewers on the criteria before the full-text stage.

Use a fixed **exclusion hierarchy**: check the reasons in a set order and record the first one that applies. Then every excluded record has exactly one reason and the counts reconcile.

**Studies and reports.** PRISMA 2020 separates *reports* (papers, abstracts) from *studies* (trials). A congress abstract of a trial whose full paper you already included is a companion report of the same study. Counting it as a second study would count the same patients twice in any meta-analysis.

**The flow diagram.** It shows records identified, duplicates removed, records screened, records excluded with reasons and counts, and studies and reports included. Every box must add up; assessors check the arithmetic.

**Bias assessment.** Use the Risk of Bias 2 tool (RoB 2) for randomised trials and Risk Of Bias In Non-randomised Studies of Interventions (ROBINS-I) for non-randomised comparisons. Report economic evaluations against the Consolidated Health Economic Evaluation Reporting Standards (CHEERS) 2022.

**Gap mapping.** Lay the included studies against the PICOS cells the client needs. Empty cells are evidence gaps: no head-to-head trial, a population mismatch, a missing outcome, short follow-up. Each gap needs a recommended fix, such as an ITC, a subgroup analysis, a real-world study or a modelling assumption.

## Lab 1A: eligibility table, screening and reviewer agreement

**Files:** `day1_slr_records.csv`, `day1_reviewer_decisions.csv`, `lab1_screening.py`, template `lab1_gap_memo_template.docx`.

**The 10 records** (already de-duplicated):

| Record | Title (shortened) | Population | Design | N |
|---|---|---|---|---|
| R01 | APEX-HF primary efficacy of vexagliflozin | Adults, HFpEF (LVEF of 50% or more) | Phase 3 RCT | 1,200 |
| R02 | Empagliflozin in HFpEF (EMPEROR-Sim) | Adults, heart failure with LVEF above 40% | Phase 3 RCT | 5,988 |
| R03 | Vexagliflozin in reduced-ejection-fraction heart failure | Adults, LVEF of 40% or less | Phase 3 RCT | 950 |
| R04 | Real-world cost of HFpEF hospitalisations | Adults, HFpEF | Retrospective claims | 14,200 |
| R05 | APEX-HF interim congress abstract | Adults, HFpEF (LVEF of 50% or more) | Phase 3 RCT | 1,200 |
| R06 | Case series of diuretic resistance in HFpEF | Adults, HFpEF | Case series | 18 |
| R07 | Dapagliflozin vs placebo in preserved ejection fraction (DAPA-Sim) | Adults, heart failure with LVEF above 40% | Phase 3 RCT | 6,263 |
| R08 | Paediatric cardiomyopathy registry | Children under 18 | Cohort | 310 |
| R09 | Cost-effectiveness of SGLT2 inhibitors in HFpEF | Adults, HFpEF | Markov model | – |
| R10 | Editorial: the future of HFpEF management | General | Narrative editorial | – |

**Exclusion codes, checked in this order:**

| Code | Reason | Use when |
|---|---|---|
| E4 | Economic or burden study | The record answers a cost, resource-use or cost-effectiveness question; it belongs in a separate economic review |
| E1 | Wrong population | Not adults with heart failure and LVEF above 40% |
| E2 | Wrong study design | Not a randomised controlled trial |
| E3 | Companion or superseded report | Another report of a study already included through its main publication |

### Task 1: eligibility table (Word, 30 minutes)

The review must support a comparison of CardioVex with SGLT2 inhibitors. Write one row per PICOS domain, with inclusion and exclusion criteria. Choose your LVEF cut-off and justify it in one sentence.

<details>
<summary>Model answer</summary>

| Domain | Include | Exclude |
|---|---|---|
| Population | Adults with chronic heart failure and LVEF above 40%, including LVEF of 50% or more; mixed trials if they report the LVEF above 40% group separately | Children; LVEF of 40% or less; acute heart failure only |
| Intervention | Vexagliflozin, empagliflozin or dapagliflozin, each with GDMT | Other drug classes, unless needed to connect the network |
| Comparator | Placebo plus GDMT, or another eligible intervention | No comparator (single-arm studies) |
| Outcomes | CV death; HHF; their composite; all-cause mortality; symptom scores; quality of life; adverse events | Studies reporting none of these |
| Study design | Phase 2 or 3 randomised trials (full papers or congress abstracts) | Observational studies, case series, models, editorials, reviews |

Justification: the comparator trials used LVEF above 40%, so a narrower population would leave no evidence to anchor an ITC. The LVEF of 50% or more subgroup is extracted for the base case.

</details>

### Task 2: screen with a partner, then measure agreement (Excel and Python, 45 minutes)

1. Each partner screens the 10 records alone in Excel, with columns: Record, Decision, Exclusion code, Rationale.
2. Swap sheets and mark conflicts.
3. Run the script to see how two reviewers on the client project decided, and to compute kappa:

```bash
python code/lab1_screening.py
```

The core of the agreement calculation:

```python
p_obs = (~wide.conflict).mean()                       # share of records with the same decision
p1 = (wide.decision_1 == "Include").mean()
p2 = (wide.decision_2 == "Include").mean()
p_exp = p1 * p2 + (1 - p1) * (1 - p2)                 # agreement expected by chance
kappa = (p_obs - p_exp) / (1 - p_exp)
```

4. Adjudicate the two conflicts against the protocol. Write one line of rationale for each.

<details>
<summary>Model answer</summary>

The reviewers disagree on R02 and R05. Observed agreement is 80%, chance agreement is 56%, and **kappa = 0.55**: below 0.6, so the reviewers need a calibration session before full-text screening.

- **R02:** Reviewer 2 excluded it as wrong population (LVEF above 40%). The protocol population is LVEF above 40%, so it is **included**. This is the error the lecture warned about.
- **R05:** Reviewer 1 included the interim abstract. It reports the same trial as R01, so it is **excluded as E3** and linked to R01.

Final log: include R01, R02, R07. Exclude R03 (E1), R04 (E4), R05 (E3), R06 (E2), R08 (E1), R09 (E4), R10 (E2).

</details>

**Discussion (15 minutes).** What happens to the network if you set the population to LVEF of 50% or more only?

## Lab 1B: flow diagram and gap memo

### Task 3: reconcile the PRISMA counts (Excel, 20 minutes)

Report records identified, duplicates removed, records screened, records excluded by each code, studies included and reports included. Check that screened minus excluded equals included. The script draws the diagram and stops with an error if the boxes do not reconcile.

<details>
<summary>Model answer</summary>

Identified 10 (no duplicates left in this exercise). Screened 10. Excluded 7: E1 wrong population 2 (R03, R08); E2 wrong design 2 (R06, R10); E3 companion report 1 (R05); E4 economic study 2 (R04, R09). Included: 3 studies (R01, R02, R07) in 4 reports, counting R05 as a linked companion. Check: 10 − 7 = 3.

![PRISMA flow diagram drawn by lab1_screening.py](/img/lab1/prisma_flow.png)

A real review splits this into title-and-abstract and full-text stages; the exercise collapses them to save time.

</details>

### Task 4: gap memo (Word, 40 minutes)

Use `lab1_gap_memo_template.docx`. Address it to the client's lead for health economics and outcomes research (HEOR). Explain why the included trials require an ITC to compare CardioVex with empagliflozin. Name the LVEF difference (50% or more vs above 40%) as a likely effect modifier and recommend how to handle it. Stay within 230–270 words.

<details>
<summary>Model memo (250 words)</summary>

> **To:** NovaCardia HEOR lead. **Re:** Evidence gaps for comparing CardioVex with SGLT2 inhibitors in HFpEF.
>
> The clinical SLR included three randomised trials: APEX-HF (CardioVex vs placebo, both with GDMT; N = 1,200), EMPEROR-Sim (empagliflozin vs placebo; N = 5,988) and DAPA-Sim (dapagliflozin vs placebo; N = 6,263). No trial compares CardioVex directly with empagliflozin or dapagliflozin, the comparators payers and HTA bodies will expect. A relative-effect estimate therefore needs an ITC, anchored on the common placebo plus GDMT arm.
>
> The main threat to that comparison is a population mismatch. APEX-HF enrolled only patients with LVEF of 50% or more. Both SGLT2 inhibitor trials enrolled LVEF above 40%, so they include patients with mildly reduced ejection fraction (41–49%). If treatment effects vary with LVEF, it is an effect modifier, and an unadjusted Bucher ITC would be biased in an unknown direction. Other differences to check: NYHA class mix, baseline natriuretic peptides, kidney function, follow-up length and endpoint definitions.
>
> We recommend four steps: (1) use the comparator trials' LVEF of 50% or more subgroup results for the base case, where published; (2) repeat the ITC with full trial populations as a sensitivity analysis; (3) if APEX-HF patient-level data are available, run a matching-adjusted indirect comparison; (4) extend the network to dapagliflozin through a network meta-analysis.
>
> Results should be reported as estimates with confidence intervals and stated assumptions, not as evidence of superiority. Records R04 and R09 were excluded here and should be screened in the parallel economic review, where they can inform model inputs.

</details>

## Debrief and recap quiz

Teams swap screening logs and check each other's PRISMA arithmetic. Common errors:

- R02 and R07 excluded as "wrong population", which leaves no comparator evidence.
- R05 counted as an included study, which double-counts the APEX-HF patients.
- Records given two exclusion codes, so the counts don't reconcile.
- A gap memo that implies CardioVex is better than empagliflozin.

**Recap quiz (Tuesday 09:00)**

1. Name two features that make a review systematic rather than targeted.
2. Why should this review's population be wider than CardioVex's label?
3. A congress abstract reports interim results of a trial whose full paper you included. How do you count it?
4. Two reviewers agree on 90% of records and chance agreement is 50%. What is kappa?
5. Your diagram says 10 screened and 7 excluded, but 4 studies included. What went wrong?

<details>
<summary>Answers</summary>

1. Any two of: a protocol written in advance, an exhaustive multi-database search, two independent reviewers, formal bias assessment, reproducible reporting.
2. The comparator trials enrolled LVEF above 40%; a label-only population would exclude them and no ITC network could be built.
3. Exclude it as a companion report (E3) and link it to the main study; count it as a report, not a study.
4. (0.90 − 0.50) / (1 − 0.50) = 0.80.
5. 10 − 7 = 3, so either a record has two codes or a companion report was counted as a study.

</details>
