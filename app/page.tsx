import Link from "next/link";
import Markdown from "@/components/Markdown";
import datasets from "@/content/datasets.json";
import glossary from "@/content/glossary.json";
import { COURSE, DAYS, dayHref } from "@/lib/days";
import { getDays, readContent } from "@/lib/content";

export default function Home() {
  const notes = getDays();
  return (
    <div className="page">
      <section className="hero">
        <p className="eyebrow">{COURSE.subtitle}</p>
        <h1>{COURSE.title}</h1>
      </section>

      <section className="stats">
        <div className="stat">
          <span className="stat-num">5</span>
          <span className="stat-label">days</span>
        </div>
        <div className="stat">
          <span className="stat-num">6</span>
          <span className="stat-label">labs with code</span>
        </div>
        <div className="stat">
          <span className="stat-num">{datasets.length}</span>
          <span className="stat-label">synthetic datasets</span>
        </div>
        <div className="stat">
          <span className="stat-num">{glossary.length}</span>
          <span className="stat-label">abbreviations defined</span>
        </div>
      </section>

      <section className="module-grid">
        {DAYS.map((d) => (
          <Link key={d.number} href={dayHref(d.number)} className="module-card" style={{ borderTopColor: d.color }}>
            <p className="eyebrow" style={{ color: d.color }}>
              Day {d.number} · {d.weekday} · {d.labs}
            </p>
            <h2>{notes.find((n) => n.day === d.number)?.title ?? "Notes soon"}</h2>
            <p className="muted">{d.summary}</p>
          </Link>
        ))}
      </section>

      <Markdown>{readContent("pages", "overview.md")}</Markdown>

      <p>
        <Link href={dayHref(1)} className="button">
          Start with Day 1 →
        </Link>{" "}
        <Link href="/downloads" className="button">
          Get the data and code →
        </Link>
      </p>
    </div>
  );
}
