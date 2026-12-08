# DAY 5 — Dissemination, proposals and quality control of automated work

**Friday · Labs 5 and 6 · Word, PowerPoint, Excel and Python**

By the end of the morning each team has a 300-word congress abstract, a poster wireframe and a 12-month dissemination plan. By the end of the afternoon it has priced and pitched a $280,000 proposal and caught three planted errors in a table drafted by artificial intelligence (AI). The day closes with capstone pitches and the final written assessment.

### Day 5 checklist

- [ ] Apply Good Publication Practice (GPP) 2022 and the International Committee of Medical Journal Editors (ICMJE) authorship criteria.
- [ ] Write a structured abstract within the word limit, leading with numbers.
- [ ] Design a poster that delivers its main finding in five seconds.
- [ ] Plan dissemination across congresses and journals without duplicate publication.
- [ ] Scope, staff, schedule and price a response to a request for proposal (RFP).
- [ ] Check AI-extracted evidence against its sources and keep an audit log.

| Time | Block |
|---|---|
| 09:00–09:30 | Day 4 recap quiz |
| 09:30–10:45 | Lecture 5.1: publications and dissemination |
| 10:45–11:00 | Break |
| 11:00–12:15 | Lab 5: abstract, poster and dissemination plan |
| 12:15–13:00 | Lunch |
| 13:00–14:45 | Lecture 6.1: proposals, delivery and automation |
| 14:45–15:00 | Break |
| 15:00–16:00 | Lab 6: pitch, plan and audit |
| 16:00–17:00 | Capstone pitches, final assessment, close |

## Lecture 5.1: publications and dissemination

**GPP 2022.** The guidelines for company-sponsored publications set these rules:

- Authors must meet all four ICMJE criteria: a substantial contribution to the work; drafting or critical revision; final approval; and accountability for the whole work.
- No ghost authors (writers who are not acknowledged) and no guest authors (named people who did not contribute).
- Medical writing support and its funding must be disclosed.
- Results must be published whatever they show, including negative or inconclusive findings, in good time.
- A publication plan should exist and be shared with authors early.

**Congress abstracts.** Abstracts for The Professional Society for Health Economics and Outcomes Research (ISPOR) use four fixed headings: Objectives, Methods, Results, Conclusions. Lead Results with the main numbers, cut background to one clause, and make Conclusions follow from Results without adding claims. Check the current call for abstracts for the exact rules; this lab uses 300 words.

**Posters.** Readers stand a metre or two away and give a poster a few seconds. Put the main finding in a headline banner, as a sentence with a number. Use three columns: context and methods on the left; two key charts in the centre; takeaways, limitations and disclosures on the right. Keep text under about 800 words, and add a link code to the full poster.

**Dissemination planning.** Map each piece of evidence to its audience and the best venue: clinical and patient-reported outcome (PRO) results to cardiology congresses such as the European Society of Cardiology (ESC) Congress; the review and the indirect comparison to health economics venues; cost-utility and budget results to ISPOR, the Academy of Managed Care Pharmacy (AMCP) meetings and managed-care journals. Rules: the primary manuscript usually comes first or alongside its main congress presentation; respect congress embargoes; never publish the same analysis twice; secondary papers cite the primary one.

## Lab 5: abstract, poster and dissemination plan

**Files:** `day5_venue_calendar.csv` (synthetic dates), `lab5_dissemination.py`, `abstract_model.txt`, template `lab5_poster_wireframe.pptx`.

### Task 1: 300-word abstract (Word, 30 minutes)

Present the United States (US) cost-utility and budget impact results from Day 3. Use exactly the four headings. Then check the word count and list every number to trace:

```bash
python code/lab5_dissemination.py my_abstract.txt
```

<details>
<summary>Model abstract (290 words; the script confirms the count)</summary>

> **Title:** Cost-effectiveness and budget impact of vexagliflozin for heart failure with preserved ejection fraction: a United States commercial payer analysis
>
> **OBJECTIVES:** To estimate the cost-effectiveness and 3-year budget impact of adding vexagliflozin to guideline-directed medical therapy (GDMT) for adults with heart failure with preserved ejection fraction (HFpEF; left ventricular ejection fraction ≥50%, New York Heart Association class II–III) from a United States commercial payer perspective.
>
> **METHODS:** A lifetime Markov cost-utility model compared vexagliflozin plus GDMT with GDMT alone, using efficacy from the phase 3 APEX-HF trial (N=1,200; median follow-up 24 months). Costs and quality-adjusted life-years (QALYs) were discounted at 3% annually; uncertainty was assessed with probabilistic sensitivity analysis. A 3-year budget impact model represented a 1,000,000-member plan with 7,200 drug-eligible patients, uptake of 5%, 12% and 20% in Years 1–3, an incremental drug cost of $2,400 per patient-year, and heart failure hospitalisation (HHF) rates of 0.080 versus 0.055 per patient-year at $18,500 per event. Net price was varied by ±15%.
>
> **RESULTS:** Vexagliflozin plus GDMT yielded 5.42 QALYs at $118,400 versus 5.10 QALYs at $96,200 for GDMT alone (incremental cost $22,200; incremental QALYs 0.32), an incremental cost-effectiveness ratio (ICER) of $69,375/QALY. The probability of cost-effectiveness was 78% at $100,000/QALY and 94% at $150,000/QALY. Avoided HHF offset $462.50 per treated patient-year, 19% of the incremental drug cost. Net budget impact was $697,500, $1,674,000 and $2,790,000 in Years 1–3, or $0.06, $0.14 and $0.23 per member per month (PMPM). Varying net price by ±15% gave an ICER of $38,980–$99,769/QALY and a Year 3 range of $0.11–$0.35 PMPM.
>
> **CONCLUSIONS:** In this model, vexagliflozin added to GDMT had an ICER below commonly cited United States benchmarks of $100,000–$150,000/QALY and a modest budget impact, driven by drug acquisition cost and partly offset by fewer HHF events. About half of the QALY gain depends on a cardiovascular-death effect that was not statistically significant; real-world evidence is needed.

</details>

### Task 2: poster wireframe (PowerPoint, 25 minutes)

Open `lab5_poster_wireframe.pptx`. It already holds the Day 3 charts if you ran the scripts. Write the five-second headline, the three takeaways, the limitations and the disclosures.

<details>
<summary>Model answer</summary>

Headline: "Adding vexagliflozin to GDMT cost $69,375 per QALY gained, with a Year 3 budget impact of $0.23 PMPM."

Takeaways: (1) cost-effective below $100,000 per QALY in 78% of simulations; (2) hospitalisation offsets cover about a fifth of the drug cost; (3) the result depends on an uncertain mortality effect. Limitations: one trial; 24-month data extrapolated over a lifetime; no significant cardiovascular-death effect; no comparison with sodium-glucose cotransporter 2 (SGLT2) inhibitors in the base case. Disclosures: funding, medical writing support, conflicts of interest.

</details>

### Task 3: 12-month dissemination plan (Excel, 20 minutes)

Columns: asset; data source; audience; venue; submission deadline; lead author or role; internal review gates (medical, legal, regulatory); GPP 2022 disclosure status; dependencies. At least eight rows. The script draws the timeline from the venue calendar:

![Dissemination timeline](/img/lab5/dissemination_timeline.png)

<details>
<summary>Model answer</summary>

| Asset | Audience | Venue (synthetic dates) | Deadline | Lead | GPP status |
|---|---|---|---|---|---|
| APEX-HF primary manuscript | Cardiologists | Cardiology journal | Published Feb 2027 | Academic principal investigator | Authorship agreed; writing support disclosed |
| Clinical and economic review | Health economists, assessors | ISPOR Annual poster, then journal | 15 Jan 2027 | Senior Research Associate with client lead | Contributor list drafted |
| US cost-utility and budget impact | US payers | ISPOR Annual (May 2027) | 15 Jan 2027 | Client health economics lead | Funding statement drafted |
| Budget impact encore | Managed-care pharmacists | AMCP Annual (Apr 2027) | 15 Dec 2026 | Client health economics lead | Encore rules checked |
| Symptom-score secondary analysis | Cardiologists, patients | ESC Congress (Aug 2027) | 10 Mar 2027 | Academic investigator | Pre-specified status declared |
| Hypotension by age | Cardiologists | ESC Congress | 10 Mar 2027 | Trial statistician | Negative findings reported in full |
| Indirect comparisons and network | Assessors | ISPOR Europe (Nov 2027), then journal | 15 Jun 2027 | Senior Research Associate | Methods and limits disclosed |
| AMCP Format dossier | US formulary committees | On request (not a publication) | Ready for Q4 2027 launch | Senior Research Associate | Not applicable |

</details>

## Lecture 6.1: proposals, delivery and automation

**How clients judge proposals.** Scientific rigour, a realistic timeline, explicit assumptions and exclusions, relevant experience and price. They also look at leverage: who does what. A typical team has a Director for oversight and sign-off (5–10% of hours), a Manager for day-to-day leadership, a Senior Research Associate who writes, and Research Associates who screen and extract.

**Pricing.** Build from the bottom up: hours by role × rate, per workstream, plus pass-through costs. State assumptions (records to screen, rounds of client review, countries) and exclusions; anything outside them becomes a change order. Keep a small reserve inside the client's target.

**Delivery.** Run the plan with weekly status calls, a log of risks, assumptions, issues and decisions, and client review gates with fixed turnaround times (often 5–10 business days). The critical path here runs review → dossier → abstract.

**AI in this work.** Large language models now help screen titles and abstracts, extract data and draft text. Agencies require:

- **A human in the loop:** a qualified person checks every AI-extracted number against the source before use.
- **An audit trail:** tool, version, prompt, date, output and the reviewer's verification.
- **No invented citations:** every reference is checked to exist and to say what is claimed.
- **Confidentiality:** client data never goes into consumer tools; only approved, contracted platforms.
- **Transparency:** disclose AI use where journals or assessment bodies require it.

AI errors tend to be plausible rather than random: a statistic taken from the next row of a table, a relative effect turned into a claim of significance, a threshold recalled from general knowledge instead of the source, or a count from the wrong step of a population funnel.

## Lab 6: pitch, plan and audit

**The brief (fictional).** NovaCardia Therapeutics is preparing a US launch of CardioVex in the fourth quarter of 2027. It asks for one clinical and economic systematic literature review (SLR), one AMCP Format dossier and one ISPOR abstract plus poster, within 6 months and a US$280,000 target budget, with weekly status calls.

**Files:** `day6_role_rates.csv`, `day6_hours_plan.csv`, `day6_workplan.csv`, `day6_ai_extraction.csv`, `lab6_proposal_and_ai_qc.py`, workbook sheet `L6_Budget`, template `lab6_rfp_pitch_template.pptx`.

### Task 1: price the proposal (Excel, 15 minutes)

In `L6_Budget`, compute fees as hours × rate, total by workstream, add $8,000 of pass-through costs and compare with the target.

<details>
<summary>Model answer</summary>

| Workstream | Hours | Fees |
|---|---|---|
| Systematic literature review | 560 | $113,600 |
| AMCP dossier | 415 | $95,000 |
| Abstract and poster | 94 | $22,200 |
| Project management | 144 | $28,200 |
| **Fees** | **1,213** | **$259,000** |
| Pass-through (database access, AI platform licence) | — | $8,000 |
| **Total** | — | **$267,000** |

The $13,000 (4.6%) left under the target is held as a change-order reserve. Leverage: Director 4.4% of hours, Manager 14.0%, Senior Research Associate 34.6%, Research Associate 31.3%, editor or designer 5.8%, project manager 9.9%. Assumptions: up to 3,000 records screened, two rounds of client review per deliverable, US only. Exclusions: a new model build, congress travel, poster printing, adaptations outside the US.

</details>

### Task 2: 24-week plan and pitch (PowerPoint, 15 minutes)

Run the script to draw the Gantt chart, then complete `lab6_rfp_pitch_template.pptx`: slide 1 workstreams and objectives; slide 2 the plan with client review gates; slide 3 team, budget, assumptions and exclusions.

```bash
python code/lab6_proposal_and_ai_qc.py
```

![24-week Gantt chart](/img/lab6/gantt_24_weeks.png)

**Watch the calendar.** With a kickoff on 1 February 2027, the January deadline for ISPOR Annual has passed. Target ISPOR Europe (November 2027) or AMCP Nexus (October 2027) instead, and confirm the real deadlines.

### Task 3: audit the AI-extracted table (Excel and Python, 15 minutes)

Check each row against the Day 2 and Day 3 results. Columns: metric; AI value; verified value; source; match; error type; corrected text; reviewer; date. Find the three errors, then compare with the script's audit log. The table abbreviates hazard ratio (HR) and confidence interval (CI), as the AI wrote it.

| Metric | AI-extracted value |
|---|---|
| APEX-HF sample size | N = 1,200 (600 per arm) |
| Primary composite hazard ratio | HR 0.72 (95% CI 0.55–0.94; p = 0.016) |
| Cardiovascular death | Statistically significant 14% reduction (p = 0.015) |
| Lifetime quality-adjusted life years | 5.42 vs 5.10 for standard care |
| Base-case cost-effectiveness ratio | $69,375 per quality-adjusted life year |
| Symptom score improvement | +5.5 points vs placebo (below the minimal important difference of 10 points) |
| US plan eligible patients | 12,000 drug-eligible patients per 1 million lives |

<details>
<summary>Model answer</summary>

| Metric | Verified value | Error type | Corrected text |
|---|---|---|---|
| Cardiovascular death | HR 0.86 (95% CI 0.51–1.44); p = 0.56 | Statistic copied from the next row (first hospitalisation, p = 0.015); a non-significant effect reported as significant | Cardiovascular death did not differ significantly (HR 0.86; 95% CI 0.51–1.44; p = 0.56). |
| Symptom score improvement | +5.5 points (95% CI 3.8–7.2); the minimal important difference is 5 | Threshold not in the source (invented value of 10) | +5.5 points vs placebo (95% CI 3.8–7.2); the point estimate is above the 5-point minimal important difference. |
| US plan eligible patients | 7,200 (12,000 diagnosed × 60%) | Wrong step of the population funnel; would overstate budget impact by 67% | 7,200 drug-eligible patients per 1,000,000 covered lives. |

The other four rows match. Each log row also records the reviewer, the date and the AI tool and version.

</details>

## Capstone and final assessment

Each team gives a 10-minute pitch to a panel playing NovaCardia's health economics director, medical-legal reviewer and procurement lead. The panel asks two questions per team: one statistical, one strategic.

**Capstone scoring (25 points):** scientific accuracy 8; feasible timeline and budget 6; clarity and storytelling 5; handling of risks and assumptions 4; answers to questions 2.

**Final written assessment (45 minutes)**

1. An assessment body will rely on your review. Systematic or targeted? Why?
2. A comparator trial enrolled ejection fraction above 40%; your label is 50% or more. Include the trial?
3. 12 records screened, 8 excluded, no companion reports. How many included?
4. The absolute risk reduction is 3 percentage points over 12 months. What is the number needed to treat?
5. Write accurate wording for HR 0.86 (95% CI 0.51–1.44).
6. Drug A vs placebo HR 0.80; drug B vs placebo HR 0.90. What is the Bucher HR for A vs B?
7. Name the key assumption behind an anchored indirect comparison.
8. Symptom score difference 4.0 points (2.1–5.9) with a minimal important difference of 5. Can you call it clinically meaningful?
9. Incremental cost $30,000; incremental QALYs 0.5. What is the cost-effectiveness ratio?
10. What is the net monetary benefit for question 9 at $100,000 per QALY?
11. 500 patients treated, net cost $2,000 each, 2,000,000 members. What is the PMPM?
12. Why is a budget impact model not discounted?
13. What kind of AMCP dossier is shared before approval?
14. May a European joint clinical assessment report contain a cost-effectiveness ratio?
15. In Germany, what is added benefit measured against?
16. What has England's standard threshold been since April 2026?
17. List the four ICMJE authorship criteria.
18. An AI table gives a p-value that belongs to the next endpoint. What error type is this, and how do you prevent it?
19. May you paste client trial data into a consumer chatbot to speed up extraction?
20. Roughly what share of project hours should a Director carry?

<details>
<summary>Answers</summary>

1. Systematic: a protocol, exhaustive search, two reviewers and bias assessment are needed for acceptance.
2. Yes, if the indirect comparison needs it; extract the 50% or more subgroup where available.
3. 4.
4. 1 ÷ 0.03 = 33.3, rounded up to 34 over 12 months.
5. "No statistically significant difference in cardiovascular death (HR 0.86; 95% CI 0.51–1.44)."
6. 0.80 ÷ 0.90 = 0.89.
7. Transitivity: the trials are similar in effect modifiers, with a common comparator.
8. No: the point estimate is below the threshold; report the number without that label.
9. $60,000 per QALY.
10. 0.5 × $100,000 − $30,000 = $20,000.
11. $1,000,000 ÷ 24,000,000 = about $0.04.
12. It shows the payer's actual cash spend in each year.
13. An unapproved-product dossier, shared under pre-approval information exchange.
14. No: the joint assessment excludes economic evaluation and pricing.
15. The appropriate comparator therapy chosen by the Federal Joint Committee.
16. £25,000–£35,000 per QALY.
17. Substantial contribution; drafting or critical revision; final approval; accountability.
18. A row-shift error; prevent it with human checks against the source and an audit log.
19. No: only approved enterprise tools under contract may handle client data.
20. About 5–10%.

</details>
