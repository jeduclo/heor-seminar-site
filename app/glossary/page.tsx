import Link from "next/link";
import glossary from "@/content/glossary.json";

export const metadata = { title: "Glossary of abbreviations" };

type Entry = { abbr: string; term: string; definition: string };

export default function Glossary() {
  const rows = [...(glossary as Entry[])].sort((a, b) => a.abbr.localeCompare(b.abbr, "en", { sensitivity: "base" }));
  return (
    <div className="page">
      <nav className="crumbs">
        <Link href="/">Overview</Link> / <span>Glossary</span>
      </nav>
      <h1>Glossary of abbreviations</h1>
      <p className="lead">
        Every page defines each abbreviation the first time it uses it. This list collects them in one place. The site&apos;s build stops if any page uses an
        abbreviation before defining it, or uses one that is not listed here.
      </p>
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Abbreviation</th>
              <th>Stands for</th>
              <th>Meaning</th>
            </tr>
          </thead>
          <tbody>
            {rows.map((g) => (
              <tr key={g.abbr} id={g.abbr}>
                <td>
                  <strong>{g.abbr}</strong>
                </td>
                <td>{g.term}</td>
                <td className="small">{g.definition}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
