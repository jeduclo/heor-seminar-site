"use client";
import { useEffect, useState } from "react";

// Two tabs: lectures and labs. A link to a heading in the other tab switches tabs first.
export default function LessonTabs({ lectures, labs, labIds }: { lectures: React.ReactNode; labs: React.ReactNode; labIds: string[] }) {
  const [tab, setTab] = useState<"lectures" | "labs">("lectures");

  useEffect(() => {
    function sync() {
      const id = decodeURIComponent(window.location.hash.slice(1));
      if (!id) return;
      setTab(labIds.includes(id) ? "labs" : "lectures");
      setTimeout(() => document.getElementById(id)?.scrollIntoView({ block: "start" }), 0);
    }
    sync();
    window.addEventListener("hashchange", sync);
    return () => window.removeEventListener("hashchange", sync);
  }, [labIds]);

  return (
    <section>
      <div className="tabs" role="tablist">
        <button role="tab" aria-selected={tab === "lectures"} className={tab === "lectures" ? "active" : ""} onClick={() => setTab("lectures")}>
          Lectures
        </button>
        <button role="tab" aria-selected={tab === "labs"} className={tab === "labs" ? "active" : ""} onClick={() => setTab("labs")}>
          Labs and model answers
        </button>
      </div>
      <div hidden={tab !== "lectures"}>{lectures}</div>
      <div hidden={tab !== "labs"}>{labs}</div>
    </section>
  );
}
