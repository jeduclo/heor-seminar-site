"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";

export type SidebarDay = { day: number; weekday: string; title: string; href: string; color: string };

export default function Sidebar({ days }: { days: SidebarDay[] }) {
  const pathname = usePathname();
  return (
    <nav className="side-nav">
      <Link href="/" className={`side-home ${pathname === "/" ? "active" : ""}`}>
        Overview
      </Link>
      <div className="side-group">
        <span className="side-phase">Seminar days</span>
        <ul>
          {days.map((d) => (
            <li key={d.day}>
              <Link href={d.href} className={pathname === d.href ? "active" : ""}>
                <span className="dot" style={{ background: d.color, alignSelf: "center" }} />
                <span className="wk">D{d.day}</span> {d.title}
              </Link>
            </li>
          ))}
        </ul>
      </div>
      <Link href="/downloads" className={`side-home ${pathname === "/downloads" ? "active" : ""}`}>
        Data, code and downloads
      </Link>
      <Link href="/glossary" className={`side-home ${pathname === "/glossary" ? "active" : ""}`}>
        Glossary of abbreviations
      </Link>
    </nav>
  );
}
