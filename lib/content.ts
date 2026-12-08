// Reads the day notes from content/notes at build time and splits each file into the parts the pages show.
// Splitting is fence-aware: headings and tables inside ``` code blocks are ignored.
import fs from "node:fs";
import path from "node:path";

const CONTENT = path.join(process.cwd(), "content");
const NOTES_DIR = path.join(CONTENT, "notes");
export const KIT_DIR = path.join(process.cwd(), "public", "downloads", "kit");

export type PlanRow = { time: string; block: string; start: number | null; end: number | null; kind: string };
export type Heading = { id: string; text: string; tab: "lectures" | "labs" };
export type DayNote = {
  day: number;
  title: string;
  meta: string;
  intro: string;
  plan: PlanRow[];
  checklist: string[];
  preface: string;
  lectures: string;
  labs: string;
  headings: Heading[];
  file: string;
};

export function slugify(text: string): string {
  return text
    .toLowerCase()
    .replace(/[`*_]/g, "")
    .replace(/[—–]/g, "-")
    .replace(/[^a-z0-9\s-]/g, "")
    .trim()
    .replace(/\s+/g, "-")
    .replace(/-+/g, "-");
}

function stripInline(text: string): string {
  return text.replace(/\*\*/g, "").replace(/`/g, "").trim();
}

// Classify a timetable block for the TimePlan chart.
function kindOf(block: string): string {
  const b = block.toLowerCase();
  if (b.includes("break") || b.includes("lunch")) return "break";
  if (b.includes("quiz") || b.includes("welcome")) return "bug";
  if (b.includes("debrief") || b.includes("capstone")) return "homework";
  if (b.startsWith("lab")) return "project";
  return "lesson";
}

function parseTime(time: string): { start: number | null; end: number | null } {
  const m = time.match(/^(\d+):(\d{2})\s*[–-]\s*(\d+):(\d{2})/);
  if (!m) return { start: null, end: null };
  return { start: Number(m[1]) * 60 + Number(m[2]), end: Number(m[3]) * 60 + Number(m[4]) };
}

function splitLines(md: string): { lines: string[]; inFence: boolean[] } {
  const lines = md.split(/\r?\n/);
  const inFence: boolean[] = [];
  let fence = false;
  for (const line of lines) {
    if (/^\s*```/.test(line)) {
      inFence.push(true);
      fence = !fence;
      continue;
    }
    inFence.push(fence);
  }
  return { lines, inFence };
}

// Lecture sections go in the first tab; labs, debriefs and the capstone in the second.
function isLectureHeading(h: string): boolean {
  return /^(Lecture|The shared case)/i.test(h);
}

export function parseDay(file: string, md: string): DayNote {
  const { lines, inFence } = splitLines(md);
  let i = lines.findIndex((l, k) => !inFence[k] && /^# DAY \d+/.test(l));
  if (i < 0) throw new Error(`${file}: no "# DAY N — Title" heading`);
  const hm = lines[i].match(/^# DAY (\d+)\s*[—–-]\s*(.+)$/);
  if (!hm) throw new Error(`${file}: bad day heading`);
  const day = Number(hm[1]);
  const title = hm[2].trim();
  i++;
  while (i < lines.length && lines[i].trim() === "") i++;
  let meta = "";
  if (lines[i]?.startsWith("**")) meta = stripInline(lines[i++]);
  while (i < lines.length && lines[i].trim() === "") i++;
  const introLines: string[] = [];
  while (i < lines.length && lines[i].trim() !== "") introLines.push(lines[i++]);
  const intro = introLines.join(" ");

  const rest: { line: string; fence: boolean }[] = [];
  const plan: PlanRow[] = [];
  const checklist: string[] = [];
  for (let k = i; k < lines.length; k++) {
    const line = lines[k];
    if (!inFence[k] && /^\|\s*Time\s*\|\s*Block\s*\|/.test(line)) {
      k += 2;
      while (k < lines.length && lines[k].startsWith("|")) {
        const cells = lines[k].split("|").slice(1, -1).map((c) => c.trim());
        plan.push({ time: cells[0], block: stripInline(cells[1] ?? ""), ...parseTime(cells[0]), kind: kindOf(cells[1] ?? "") });
        k++;
      }
      k--;
      continue;
    }
    if (!inFence[k] && /^###\s+Day \d+ checklist/.test(line)) {
      k++;
      while (k < lines.length && !/^#{1,3}\s/.test(lines[k]) && !lines[k].startsWith("|")) {
        const item = lines[k].match(/^\s*-\s*\[[ x]\]\s*(.+)$/);
        if (item) checklist.push(item[1].trim());
        k++;
      }
      k--;
      continue;
    }
    rest.push({ line, fence: inFence[k] });
  }

  // Group "## " sections into the two tabs.
  const preface: string[] = [];
  const lectures: string[] = [];
  const labs: string[] = [];
  const headings: Heading[] = [];
  let target = preface;
  for (const r of rest) {
    const m = !r.fence && r.line.match(/^##\s+(.+)$/);
    if (m) {
      const text = stripInline(m[1]);
      const tab = isLectureHeading(text) ? "lectures" : "labs";
      target = tab === "lectures" ? lectures : labs;
      headings.push({ id: slugify(text), text, tab });
    }
    target.push(r.line);
  }
  return {
    day, title, meta, intro, plan, checklist, file, headings,
    preface: preface.join("\n").trim(),
    lectures: lectures.join("\n").trim(),
    labs: labs.join("\n").trim(),
  };
}

let cache: DayNote[] | null = null;

export function getDays(): DayNote[] {
  if (cache) return cache;
  const files = fs.readdirSync(NOTES_DIR).filter((f) => /^Day\d+_.*\.md$/.test(f)).sort();
  cache = files.map((f) => parseDay(f, fs.readFileSync(path.join(NOTES_DIR, f), "utf8"))).sort((a, b) => a.day - b.day);
  return cache;
}

export function getDay(n: number): DayNote | undefined {
  return getDays().find((d) => d.day === n);
}

export function readContent(...parts: string[]): string {
  return fs.readFileSync(path.join(CONTENT, ...parts), "utf8");
}

export function readKitFile(folder: string, file: string): string {
  return fs.readFileSync(path.join(KIT_DIR, folder, file), "utf8");
}

export function kitFileSize(folder: string, file: string): number {
  return fs.statSync(path.join(KIT_DIR, folder, file)).size;
}
