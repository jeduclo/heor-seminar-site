import Link from "next/link";
import { notFound } from "next/navigation";
import Markdown from "@/components/Markdown";
import LessonTabs from "@/components/LessonTabs";
import TimePlan from "@/components/TimePlan";
import { DAYS, dayHref } from "@/lib/days";
import { getDay } from "@/lib/content";

export function generateStaticParams() {
  return DAYS.map((d) => ({ day: String(d.number) }));
}

export async function generateMetadata({ params }: { params: Promise<{ day: string }> }) {
  const { day } = await params;
  const d = getDay(Number(day));
  return { title: d ? `Day ${d.day}: ${d.title}` : `Day ${day}` };
}

// ### headings inside the labs tab (Task 1, Task 2, ...) also live in that tab.
function h3Ids(md: string): string[] {
  return [...md.matchAll(/^###\s+(.+)$/gm)].map((m) =>
    m[1].toLowerCase().replace(/[`*_]/g, "").replace(/[—–]/g, "-").replace(/[^a-z0-9\s-]/g, "").trim().replace(/\s+/g, "-").replace(/-+/g, "-"),
  );
}

export default async function DayPage({ params }: { params: Promise<{ day: string }> }) {
  const { day } = await params;
  const n = Number(day);
  const info = DAYS.find((d) => d.number === n);
  if (!info) notFound();
  const d = getDay(n);
  if (!d) {
    return (
      <div className="page">
        <h1>Day {n}</h1>
        <p className="muted">Notes soon.</p>
      </div>
    );
  }
  const prev = n > 1 ? n - 1 : null;
  const next = n < DAYS.length ? n + 1 : null;
  const lectureHeads = d.headings.filter((h) => h.tab === "lectures");
  const labHeads = d.headings.filter((h) => h.tab === "labs");

  return (
    <div className="page">
      <nav className="crumbs">
        <Link href="/">Overview</Link> / <span>Day {n}</span>
      </nav>
      <p className="eyebrow" style={{ color: info.color }}>
        Day {n} · {info.weekday} · {info.labs}
      </p>
      <h1>{d.title}</h1>
      {d.meta && <p className="meta">{d.meta}</p>}
      <p className="lead">{d.intro}</p>

      <div className="two-col">
        {d.checklist.length > 0 && (
          <section className="card outcomes">
            <h2 className="card-title">By the end of the day</h2>
            <Markdown>{d.checklist.map((c) => `- ${c}`).join("\n")}</Markdown>
          </section>
        )}
        <TimePlan plan={d.plan} />
      </div>

      {d.preface && (
        <section className="card">
          <Markdown>{d.preface}</Markdown>
        </section>
      )}

      <section className="card toc">
        <h2 className="card-title">In this day</h2>
        <ul>
          {lectureHeads.map((h) => (
            <li key={h.id}>
              <a href={`#${h.id}`}>{h.text}</a>
            </li>
          ))}
          {labHeads.map((h) => (
            <li key={h.id} className="toc-problems">
              <a href={`#${h.id}`}>{h.text}</a>
            </li>
          ))}
        </ul>
      </section>

      <LessonTabs lectures={<Markdown>{d.lectures}</Markdown>} labs={<Markdown>{d.labs}</Markdown>} labIds={labHeads.map((h) => h.id).concat(h3Ids(d.labs))} />

      <nav className="pager">
        {prev ? (
          <Link href={dayHref(prev)} className="pager-link">
            ← Day {prev}
          </Link>
        ) : (
          <span />
        )}
        {next ? (
          <Link href={dayHref(next)} className="pager-link">
            Day {next} →
          </Link>
        ) : (
          <Link href="/downloads" className="pager-link">
            Data, code and downloads →
          </Link>
        )}
      </nav>
    </div>
  );
}
