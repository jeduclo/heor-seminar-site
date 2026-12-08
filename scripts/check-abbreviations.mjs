// Fails the build if any page uses an abbreviation before defining it.
// A definition is the full term followed by the abbreviation in brackets: "hazard ratio (HR)".
// Each page is checked on its own, in the order a reader sees it:
//   day pages: everything above the first "## " heading, then the "In this lesson" list of headings, then the body.
// It also flags any word with two or more capital letters that is not in content/glossary.json or the allow-list,
// so a new abbreviation cannot slip in without a glossary entry.
// Run: npm run check:abbr   (it also runs before every build)
import fs from "node:fs";
import path from "node:path";

const root = process.cwd();
const glossary = JSON.parse(fs.readFileSync(path.join(root, "content", "glossary.json"), "utf8"));
const ABBRS = glossary.map((g) => g.abbr).sort((a, b) => b.length - a.length);

// Proper names and ordinary words that contain capitals but are not abbreviations.
const NAMES = ["APEX-HF", "EMPEROR-Sim", "DAPA-Sim", "CardioVex", "NovaCardia", "PowerPoint", "GitHub", "JavaScript", "NumPy", "pandas", "DataFrame", "LibreOffice", "VS Code", "macOS", "YouTube", "OneDrive", "PubMed", "ClinicalTrials.gov", "MeSH", "Emtree", "MEDLINE", "CENTRAL", "PROSPERO"];
const ALLOW = new Set(["DAY", "II", "III", "IV", "OK", "OR", "AND", "NOT", "TIP", "NOTE", "CardioVex", "NovaCardia", "PowerPoint", "GitHub", "LibreOffice", "YouTube", "OneDrive", "PubMed", "DataFrame", "JavaScript", "NumPy", "MEDLINE", "CENTRAL", "PROSPERO", "MeSH", "Emtree", "OBJECTIVES", "METHODS", "RESULTS", "CONCLUSIONS", "HEADLINE", "APEX", "EMPEROR", "DAPA", "Sim", "VS", "macOS", "EQ", "EuroQol", "PATH", "PowerShell"]);

const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

function stripMarkup(md) {
  return md
    .replace(/```[\s\S]*?```/g, " ")
    .replace(/`[^`]*`/g, " ")
    .replace(/\]\([^)]*\)/g, "] ")
    .replace(/<[^>]+>/g, " ")
    .replace(/https?:\/\/\S+/g, " ");
}

function readerOrder(md) {
  const lines = md.split(/\r?\n/);
  let fence = false;
  const heads = [];
  let first = -1;
  lines.forEach((l, i) => {
    if (/^\s*```/.test(l)) fence = !fence;
    if (!fence && /^##\s/.test(l)) {
      heads.push(l);
      if (first < 0) first = i;
    }
  });
  if (first < 0) return md;
  return [lines.slice(0, first).join("\n"), heads.join("\n"), lines.slice(first).join("\n")].join("\n");
}

function checkText(text, label) {
  const errors = [];
  let t = stripMarkup(text);
  for (const n of NAMES) t = t.split(n).join("§".repeat(n.length));
  for (const a of ABBRS) {
    const re = new RegExp(`(?<![A-Za-z0-9])${esc(a)}s?(?![A-Za-z0-9])`, "g");
    const m = re.exec(t);
    if (m && t[m.index - 1] !== "(") {
      const s = t.slice(Math.max(0, m.index - 60), m.index + a.length + 20).replace(/\s+/g, " ");
      errors.push(`${label}: "${a}" is used before it is defined  …${s}…`);
    }
    t = t.replace(re, (x) => "§".repeat(x.length));
  }
  // Any remaining word with 2+ capitals must be in the glossary or the allow-list.
  for (const w of t.split(/[^A-Za-z0-9]+/)) {
    if ((w.match(/[A-Z]/g) || []).length >= 2 && !ALLOW.has(w) && !/^[IVX]+$/.test(w)) {
      errors.push(`${label}: "${w}" looks like an abbreviation but is not in content/glossary.json`);
    }
  }
  return [...new Set(errors)];
}

const errors = [];
const notesDir = path.join(root, "content", "notes");
for (const f of fs.readdirSync(notesDir).filter((x) => x.endsWith(".md")).sort()) {
  const md = fs.readFileSync(path.join(notesDir, f), "utf8");
  const title = (md.match(/^# DAY \d+\s*[—–-]\s*(.+)$/m) || [])[1] ?? "";
  // Day titles appear in the sidebar of every page, so they may not contain any abbreviation.
  const titleErr = checkText(title, `${f} (title)`);
  errors.push(...titleErr.map((e) => e.replace("is used before it is defined", "may not appear in a day title")));
  errors.push(...checkText(readerOrder(md), f));
}
const pagesDir = path.join(root, "content", "pages");
for (const f of fs.readdirSync(pagesDir).filter((x) => x.endsWith(".md")).sort()) {
  let md = fs.readFileSync(path.join(pagesDir, f), "utf8");
  if (f === "downloads.md") {
    const ds = JSON.parse(fs.readFileSync(path.join(root, "content", "datasets.json"), "utf8"));
    const fl = JSON.parse(fs.readFileSync(path.join(root, "content", "files.json"), "utf8"));
    md += "\n" + ds.map((d) => d.description).join("\n") + "\n" + fl.map((d) => d.description).join("\n");
  }
  errors.push(...checkText(readerOrder(md), f));
}

if (errors.length) {
  console.error(`Abbreviation check failed (${errors.length}):\n` + errors.map((e) => "  - " + e).join("\n"));
  process.exit(1);
}
console.log("Abbreviation check passed: every abbreviation is defined before first use on every page.");
