import Link from "next/link";

export default function NotFound() {
  return (
    <div className="page">
      <h1>Page not found</h1>
      <p className="muted">
        That page does not exist. <Link href="/">Back to the overview</Link>.
      </p>
    </div>
  );
}
