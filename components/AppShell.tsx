"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import Logo from "./Logo";
import Sidebar, { type SidebarDay } from "./Sidebar";
import ThemeToggle from "./ThemeToggle";

export default function AppShell({ days, title, children }: { days: SidebarDay[]; title: string; children: React.ReactNode }) {
  const [open, setOpen] = useState(true);
  const [drawer, setDrawer] = useState(false);
  const pathname = usePathname();

  useEffect(() => setDrawer(false), [pathname]);

  function toggle() {
    if (typeof window !== "undefined" && window.innerWidth < 900) setDrawer((d) => !d);
    else setOpen((o) => !o);
  }

  return (
    <div className={`shell ${open ? "" : "sidebar-closed"} ${drawer ? "drawer-open" : ""}`}>
      <header className="topbar">
        <button className="icon-btn" onClick={toggle} aria-label="Toggle navigation">
          ☰
        </button>
        <Link href="/" className="brand">
          <Logo />
          <span>{title}</span>
        </Link>
        <nav className="top-links">
          <Link href="/downloads" className={pathname === "/downloads" ? "active" : ""}>
            Downloads
          </Link>
          <Link href="/glossary" className={pathname === "/glossary" ? "active" : ""}>
            Glossary
          </Link>
          <ThemeToggle />
        </nav>
      </header>
      <aside className="sidebar">
        <Sidebar days={days} />
      </aside>
      <div className="scrim" onClick={() => setDrawer(false)} />
      <main className="main">{children}</main>
    </div>
  );
}
