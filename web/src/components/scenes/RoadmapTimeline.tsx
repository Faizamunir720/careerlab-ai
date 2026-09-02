"use client";

import { motion, useReducedMotion, useTransform } from "framer-motion";
import { useEffect, useRef, useState } from "react";
import { useSectionProgress } from "@/hooks/useSectionProgress";

const QUARTERS = [
  { q: "Q1", year: "2026", label: "Foundations", skills: ["SQL foundations", "Spreadsheets", "Git basics"] },
  { q: "Q2", year: "2026", label: "Analysis", skills: ["Python for analysis", "Pandas", "Stats intro"] },
  { q: "Q3", year: "2026", label: "Visualization", skills: ["Tableau", "Storytelling", "dbt basics"] },
  { q: "Q4", year: "2026", label: "Production", skills: ["Portfolio project", "Interview drills"] },
];

function CountUp({ to, active }: { to: number; active: boolean }) {
  const [n, setN] = useState(0);
  useEffect(() => {
    if (!active) return;
    let raf = 0;
    const start = performance.now();
    const dur = 1200;
    const tick = (t: number) => {
      const p = Math.min(1, (t - start) / dur);
      const eased = 1 - Math.pow(1 - p, 3);
      setN(Math.round(to * eased));
      if (p < 1) raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [active, to]);
  return <>{n}</>;
}

/** Editorial scrub timeline — typography + hairlines, not a card carousel. */
export function RoadmapTimeline() {
  const { ref, progress } = useSectionProgress();
  const reduce = useReducedMotion();
  const [feasOn, setFeasOn] = useState(false);
  const endRef = useRef<HTMLDivElement>(null);

  const x = useTransform(progress, [0, 1], ["6%", "-68%"]);
  const line = useTransform(progress, [0.05, 0.9], [0, 1]);

  useEffect(() => {
    if (reduce) {
      setFeasOn(true);
      return;
    }
    const el = endRef.current;
    if (!el) return;
    const io = new IntersectionObserver(
      ([e]) => {
        if (e.isIntersecting) setFeasOn(true);
      },
      { threshold: 0.4 }
    );
    io.observe(el);
    return () => io.disconnect();
  }, [reduce]);

  if (reduce) {
    return (
      <section className="relative bg-[#0a0a0a] px-5 py-28 text-white">
        <div className="mx-auto w-[min(1100px,100%)]">
          <p className="mb-3 text-[0.7rem] font-semibold uppercase tracking-[0.16em] text-white/50">
            Sequenced quarters
          </p>
          <h2 className="mb-14 font-[family-name:var(--font-display)] text-[clamp(2.4rem,5vw,4rem)] font-black tracking-[-0.05em]">
            A path you can execute.
          </h2>
          <div className="space-y-0 border-t border-white/15">
            {QUARTERS.map((c) => (
              <QuarterBand key={c.q} c={c} />
            ))}
          </div>
          <div className="mt-12 font-[family-name:var(--font-display)] text-[clamp(3rem,8vw,5rem)] font-black tracking-[-0.06em]">
            86<span className="text-[0.4em] font-bold text-white/40">%</span>
            <span className="ml-4 text-[0.22em] font-semibold uppercase tracking-[0.18em] text-white/40">
              Feasibility
            </span>
          </div>
        </div>
      </section>
    );
  }

  return (
    <div
      ref={ref}
      role="region"
      aria-label="Roadmap timeline"
      className="relative h-[260vh] bg-[#0a0a0a]"
    >
      <div className="sticky top-0 flex h-[100svh] flex-col justify-center overflow-hidden text-white">
        <div className="relative mb-10 px-5">
          <div className="mx-auto grid w-[min(1180px,100%)] grid-cols-1 gap-6 lg:grid-cols-12">
            <div className="lg:col-span-8">
              <p className="mb-3 text-[0.7rem] font-semibold uppercase tracking-[0.16em] text-white/45">
                Sequenced quarters
              </p>
              <h2 className="font-[family-name:var(--font-display)] text-[clamp(2.4rem,5vw,4.2rem)] font-black leading-[0.95] tracking-[-0.05em]">
                A path you can execute.
              </h2>
            </div>
            <p className="max-w-xs self-end text-sm leading-relaxed text-white/45 lg:col-span-4 lg:text-right">
              Scroll to walk the year. Prerequisites respected. Feasibility locked at the end.
            </p>
          </div>
        </div>

        <div className="relative w-full overflow-hidden">
          <motion.div className="flex w-max items-stretch gap-0 px-5 will-change-transform" style={{ x }}>
            {QUARTERS.map((c, i) => (
              <div
                key={c.q}
                className="flex w-[min(320px,82vw)] shrink-0 flex-col border-l border-white/15 px-6 first:border-l-0 md:w-[360px] md:px-10"
              >
                <div className="flex items-baseline gap-3">
                  <span className="font-[family-name:var(--font-display)] text-[clamp(3.5rem,8vw,5.5rem)] font-black leading-none tracking-[-0.07em]">
                    {c.q}
                  </span>
                  <span className="text-[0.7rem] font-semibold uppercase tracking-[0.14em] text-white/35">
                    {c.year}
                  </span>
                </div>
                <div className="mt-2 text-[0.7rem] font-semibold uppercase tracking-[0.16em] text-white/45">
                  {c.label}
                </div>
                <ul className="mt-8 space-y-4">
                  {c.skills.map((s) => (
                    <li key={s} className="border-t border-white/10 pt-3 text-base font-medium text-white/80">
                      {s}
                    </li>
                  ))}
                </ul>
                <div className="mt-auto pt-10 text-[0.65rem] font-semibold uppercase tracking-[0.14em] text-white/25">
                  0{i + 1} / 04
                </div>
              </div>
            ))}

            <div
              ref={endRef}
              className="flex w-[min(280px,75vw)] shrink-0 flex-col justify-center border-l border-white/15 px-8 md:w-[320px]"
            >
              <div className="text-[0.7rem] font-semibold uppercase tracking-[0.16em] text-white/40">
                Feasibility
              </div>
              <div className="mt-2 font-[family-name:var(--font-display)] text-[clamp(4rem,10vw,6.5rem)] font-black leading-none tracking-[-0.07em]">
                <CountUp to={86} active={feasOn} />
                <span className="text-[0.35em] text-white/35">%</span>
              </div>
              <p className="mt-4 max-w-[12rem] text-sm leading-relaxed text-white/45">
                CSP locked. Path ready to execute.
              </p>
            </div>
          </motion.div>

          <div className="mx-auto mt-12 w-[min(900px,calc(100%-2.5rem))] px-5">
            <svg className="h-2 w-full overflow-visible" viewBox="0 0 100 2" preserveAspectRatio="none" aria-hidden>
              <path d="M0 1 H100" stroke="rgba(255,255,255,0.12)" strokeWidth="1" fill="none" />
              <motion.path
                d="M0 1 H100"
                stroke="rgba(255,255,255,0.85)"
                strokeWidth="1.5"
                fill="none"
                style={{ pathLength: line }}
              />
            </svg>
          </div>
        </div>
      </div>
    </div>
  );
}

function QuarterBand({ c }: { c: (typeof QUARTERS)[number] }) {
  return (
    <div className="grid gap-4 border-b border-white/15 py-8 md:grid-cols-12 md:gap-8">
      <div className="md:col-span-3">
        <div className="font-[family-name:var(--font-display)] text-4xl font-black tracking-tight">
          {c.q}
        </div>
        <div className="mt-1 text-[0.65rem] font-semibold uppercase tracking-[0.14em] text-white/40">
          {c.label}
        </div>
      </div>
      <ul className="md:col-span-9 md:flex md:flex-wrap md:items-center md:gap-x-8 md:gap-y-2">
        {c.skills.map((s) => (
          <li key={s} className="text-base text-white/70">
            {s}
          </li>
        ))}
      </ul>
    </div>
  );
}
