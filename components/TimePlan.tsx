import type { PlanRow } from "@/lib/content";

const LABELS: Record<string, string> = {
  lesson: "Lecture",
  project: "Lab",
  bug: "Quiz or welcome",
  break: "Break",
  homework: "Debrief or capstone",
};

// Draws the day's `| Time | Block |` table as one bar from the first start time to the last end time.
export default function TimePlan({ plan }: { plan: PlanRow[] }) {
  const timed = plan.filter((r) => r.start !== null && r.end !== null);
  if (!timed.length) return null;
  const first = Math.min(...timed.map((r) => r.start as number));
  const total = Math.max(...timed.map((r) => r.end as number)) - first;
  const kinds = [...new Set(plan.map((r) => r.kind))];
  return (
    <section className="card timeplan">
      <h2 className="card-title">Time plan</h2>
      <div className="tp-session">
        <div className="tp-label">09:00–17:00</div>
        <div className="tp-bar">
          {timed.map((r, i) => (
            <div key={i} className={`tp-seg kind-${r.kind}`} style={{ width: `${(((r.end as number) - (r.start as number)) / total) * 100}%` }} title={`${r.time} · ${r.block}`}>
              <span>{r.block}</span>
            </div>
          ))}
        </div>
      </div>
      <table className="tp-table">
        <tbody>
          {plan.map((r, i) => (
            <tr key={i}>
              <td className="tp-time">
                <span className={`tp-swatch kind-${r.kind}`} />
                {r.time}
              </td>
              <td>{r.block}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <div className="tp-legend">
        {kinds.map((k) => (
          <span key={k}>
            <span className={`tp-swatch kind-${k}`} />
            {LABELS[k] ?? k}
          </span>
        ))}
      </div>
    </section>
  );
}
