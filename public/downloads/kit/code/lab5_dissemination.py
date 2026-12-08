"""Lab 5: abstract word count and dissemination timeline (CardioVex seminar, Day 5 morning).

Run from the kit folder:
    python code/lab5_dissemination.py                       (checks templates/abstract_model.txt)
    python code/lab5_dissemination.py my_abstract.txt       (checks your own abstract)
Needs: pandas, matplotlib

What it does
  1. Counts words in an abstract, checks the four required headings and the 300-word limit,
     and lists every number so you can trace each one to a lab output.
  2. Draws the 2027 dissemination timeline from the venue calendar (submission deadline -> event).
Outputs go to outputs/lab5/.
"""
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "lab5"
OUT.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------- 1. abstract checks
path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "templates" / "abstract_model.txt"
text = path.read_text(encoding="utf-8")
body = text.split("\n", 1)[1] if text.lower().startswith("title:") else text  # the title is not counted
words = len(body.split())
required = ["OBJECTIVES:", "METHODS:", "RESULTS:", "CONCLUSIONS:"]
missing = [h for h in required if h not in body]
print(f"1. {path.name}: {words} words (limit 300) -> {'OK' if words <= 300 else 'TOO LONG'}")
print("   Headings:", "all present" if not missing else f"missing {missing}")
numbers = re.findall(r"\$?\d[\d,]*\.?\d*%?", body)
print(f"   {len(numbers)} numbers to trace to a lab output:", ", ".join(numbers))

# ---------------------------------------------------------------- 2. timeline
cal = pd.read_csv(ROOT / "data" / "day5_venue_calendar.csv", parse_dates=["submission_deadline", "event_date"])
cal = cal.sort_values("event_date").reset_index(drop=True)
fig, ax = plt.subplots(figsize=(8, 3.4))
for i, r in cal.iterrows():
    ax.plot([r.submission_deadline, r.event_date], [i, i], color="#9aa6bf", lw=2)
    ax.scatter(r.submission_deadline, i, color="#f5a524", zorder=3, label="Submission deadline" if i == 0 else None)
    ax.scatter(r.event_date, i, color="#4f9cf9", zorder=3, label="Event or publication" if i == 0 else None)
ax.axvline(pd.Timestamp("2027-02-01"), color="#3ecf8e", ls="--", lw=1)
ax.text(pd.Timestamp("2027-02-03"), len(cal) - 0.6, "Agency kickoff", fontsize=8, color="#3ecf8e")
ax.set_yticks(range(len(cal)))
ax.set_yticklabels(cal.venue, fontsize=8)
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
ax.legend(fontsize=8, loc="lower right")
ax.set_title("CardioVex dissemination timeline (synthetic dates)")
fig.tight_layout()
fig.savefig(OUT / "dissemination_timeline.png", dpi=160)
late = cal[cal.submission_deadline < pd.Timestamp("2027-02-01")]
print("\n2. Venues whose deadline falls before a 1 February 2027 kickoff:", ", ".join(late.venue))
print(f"Saved the timeline to {OUT}")
