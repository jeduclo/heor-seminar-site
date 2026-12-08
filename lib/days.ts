// The five seminar days. Titles and summaries appear on every page (sidebar, overview),
// so they contain no abbreviations; scripts/check-abbreviations.mjs checks the notes themselves.
export type Day = {
  number: number;
  weekday: string;
  labs: string;
  color: string;
  summary: string;
};

export const COURSE = {
  title: "Evidence Dissemination in Health Economics",
  subtitle: "A 5-day applied seminar · CardioVex case",
};

export const DAYS: Day[] = [
  { number: 1, weekday: "Monday", labs: "Lab 1", color: "#4f9cf9", summary: "Review types and protocols, eligibility criteria, screening with two reviewers, flow diagrams and a gap memo." },
  { number: 2, weekday: "Tuesday", labs: "Lab 2", color: "#3ecf8e", summary: "Re-analyse 1,200 trial patients: hazard ratios, absolute effects, survival curves, symptom scores, indirect comparisons and claims." },
  { number: 3, weekday: "Wednesday", labs: "Lab 3", color: "#f5a524", summary: "Rebuild the cost-effectiveness model, find its drivers, build a 3-year budget model and write two dossier sections." },
  { number: 4, weekday: "Thursday", labs: "Lab 4", color: "#a78bfa", summary: "How assessment agencies decide, the European joint assessment, scope consolidation, gap checks and assessor critiques." },
  { number: 5, weekday: "Friday", labs: "Labs 5 and 6", color: "#e5484d", summary: "Abstract, poster and dissemination plan; proposal pricing and planning; auditing a table drafted by a language model; capstone." },
];

export function dayHref(n: number): string {
  return `/day/${n}`;
}
