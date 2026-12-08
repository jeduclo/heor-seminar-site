import type { Metadata } from "next";
import "katex/dist/katex.min.css";
import "./globals.css";
import AppShell from "@/components/AppShell";
import type { SidebarDay } from "@/components/Sidebar";
import { COURSE, DAYS, dayHref } from "@/lib/days";
import { getDays } from "@/lib/content";

export const metadata: Metadata = {
  title: { default: COURSE.title, template: `%s · ${COURSE.title}` },
  description: `${COURSE.title}: ${COURSE.subtitle}. Literature reviews, trial statistics, economic models, assessment submissions and dissemination, with synthetic data and code.`,
};

// Runs before paint so the saved theme (dark by default) never flashes.
const themeScript = `try{var t=localStorage.getItem("theme");document.documentElement.setAttribute("data-theme",t==="light"?"light":"dark")}catch(e){document.documentElement.setAttribute("data-theme","dark")}`;

export default function RootLayout({ children }: { children: React.ReactNode }) {
  const notes = getDays();
  const days: SidebarDay[] = DAYS.map((d) => ({
    day: d.number,
    weekday: d.weekday,
    color: d.color,
    href: dayHref(d.number),
    title: notes.find((n) => n.day === d.number)?.title ?? "Notes soon",
  }));
  return (
    <html lang="en" data-theme="dark" suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: themeScript }} />
      </head>
      <body>
        <AppShell days={days} title={COURSE.title}>
          {children}
        </AppShell>
      </body>
    </html>
  );
}
