import Link from "next/link";
import Markdown from "@/components/Markdown";
import datasets from "@/content/datasets.json";
import files from "@/content/files.json";
import { dayHref } from "@/lib/days";
import { kitFileSize, readContent, readKitFile } from "@/lib/content";

export const metadata = { title: "Data, code and downloads" };

type Dataset = { file: string; day: number; rows: number; columns: string[]; description: string };
type KitFile = { folder: string; file: string; day: number; description: string };

const KIT = "/downloads/kit";
const ZIP = "/downloads/cardiovex-seminar-kit.zip";

function size(bytes: number): string {
  return bytes > 1024 * 1024 ? `${(bytes / 1024 / 1024).toFixed(1)} MB` : `${Math.max(1, Math.round(bytes / 1024))} KB`;
}

function FileTable({ rows }: { rows: KitFile[] }) {
  return (
    <div className="table-wrap">
      <table>
        <thead>
          <tr>
            <th>File</th>
            <th>Day</th>
            <th>What it does</th>
            <th>Size</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((f) => (
            <tr key={f.file}>
              <td>
                <a href={`${KIT}/${f.folder}/${f.file}`} download>
                  <code>{f.file}</code>
                </a>
              </td>
              <td>
                <Link href={dayHref(f.day)}>{f.day}</Link>
              </td>
              <td className="small">{f.description}</td>
              <td className="small">{size(kitFileSize(f.folder, f.file))}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default function Downloads() {
  const ds = datasets as Dataset[];
  const fl = files as KitFile[];
  const scripts = fl.filter((f) => f.file.endsWith(".py"));
  return (
    <div className="page">
      <nav className="crumbs">
        <Link href="/">Overview</Link> / <span>Data, code and downloads</span>
      </nav>
      <p className="eyebrow">CardioVex seminar kit</p>
      <h1>Data, code and downloads</h1>

      <p>
        <a href={ZIP} className="button" download>
          Download the whole kit (zip) ↓
        </a>
      </p>

      <Markdown>{readContent("pages", "downloads.md")}</Markdown>

      <section className="card">
        <h2 className="card-title">Datasets ({ds.length})</h2>
        <div className="table-wrap">
          <table>
            <thead>
              <tr>
                <th>File</th>
                <th>Day</th>
                <th>Rows</th>
                <th>Contents</th>
              </tr>
            </thead>
            <tbody>
              {ds.map((d) => (
                <tr key={d.file}>
                  <td>
                    <a href={`${KIT}/data/${d.file}`} download>
                      <code>{d.file}</code>
                    </a>
                  </td>
                  <td>
                    <Link href={dayHref(d.day)}>{d.day}</Link>
                  </td>
                  <td>{d.rows.toLocaleString("en-CA")}</td>
                  <td className="small">
                    {d.description}
                    <br />
                    <span className="muted">Columns (variable names): </span>
                    <code className="small">{d.columns.join(", ")}</code>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      <section className="card">
        <h2 className="card-title">Python scripts</h2>
        <FileTable rows={scripts} />
        <p className="small muted">
          Also in the kit: <a href={`${KIT}/requirements.txt`} download><code>requirements.txt</code></a> (packages to install) and{" "}
          <a href={`${KIT}/run_all.py`} download><code>run_all.py</code></a> (runs everything in order).
        </p>
      </section>

      <section className="card">
        <h2 className="card-title">Excel workbooks</h2>
        <FileTable rows={fl.filter((f) => f.folder === "excel")} />
      </section>

      <section className="card">
        <h2 className="card-title">Word and PowerPoint templates</h2>
        <FileTable rows={fl.filter((f) => f.folder === "templates")} />
      </section>

      <h2>Read the code</h2>
      {scripts.map((f) => (
        <section className="card" key={f.file}>
          <h3 className="card-title" id={f.file.replace(/\W+/g, "-")}>
            {f.folder}/{f.file}
          </h3>
          <Markdown>{"```python\n" + readKitFile(f.folder, f.file) + "\n```"}</Markdown>
        </section>
      ))}
    </div>
  );
}
