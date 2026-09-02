"use client";

import { AnimatePresence, motion, useInView, useReducedMotion } from "framer-motion";
import { useEffect, useRef, useState } from "react";
import { revealEase } from "@/components/ScrollReveal";

type Shock = "Burnout" | "Hiring freeze" | "Budget cut" | "Part-time";

type Quarter = { q: string; skills: string[]; status: "ok" | "shift" | "add" };

const BASE: Quarter[] = [
  { q: "Q1", skills: ["SQL", "Excel"], status: "ok" },
  { q: "Q2", skills: ["Python", "Pandas"], status: "ok" },
  { q: "Q3", skills: ["Tableau", "dbt"], status: "ok" },
  { q: "Q4", skills: ["Portfolio"], status: "ok" },
];

const SCENARIOS: Record<Shock, { score: number; note: string; quarters: Quarter[] }> = {
  Burnout: {
    score: 61,
    note: "+1 quarter added · weekly hours capped",
    quarters: [
      { q: "Q1", skills: ["SQL", "Excel"], status: "ok" },
      { q: "Q2", skills: ["Python"], status: "shift" },
      { q: "Q3", skills: ["Pandas", "Tableau"], status: "shift" },
      { q: "Q4", skills: ["dbt"], status: "shift" },
      { q: "Q5", skills: ["Portfolio"], status: "add" },
    ],
  },
  "Hiring freeze": {
    score: 68,
    note: "Ship delayed · portfolio moved earlier",
    quarters: [
      { q: "Q1", skills: ["SQL", "Excel"], status: "ok" },
      { q: "Q2", skills: ["Python", "Portfolio"], status: "shift" },
      { q: "Q3", skills: ["Pandas", "Tableau"], status: "ok" },
      { q: "Q4", skills: ["Interview drills"], status: "shift" },
    ],
  },
  "Budget cut": {
    score: 74,
    note: "Paid tools dropped · open-source substitutes",
    quarters: [
      { q: "Q1", skills: ["SQL", "Excel"], status: "ok" },
      { q: "Q2", skills: ["Python", "Pandas"], status: "ok" },
      { q: "Q3", skills: ["Matplotlib", "dbt"], status: "shift" },
      { q: "Q4", skills: ["Portfolio"], status: "ok" },
    ],
  },
  "Part-time": {
    score: 57,
    note: "Capacity halved · span stretches to 6Q",
    quarters: [
      { q: "Q1", skills: ["SQL"], status: "ok" },
      { q: "Q2", skills: ["Excel"], status: "shift" },
      { q: "Q3", skills: ["Python"], status: "shift" },
      { q: "Q4", skills: ["Pandas"], status: "shift" },
      { q: "Q5", skills: ["Tableau"], status: "add" },
      { q: "Q6", skills: ["Portfolio"], status: "add" },
    ],
  },
};

function Count({ value, active }: { value: number; active: boolean }) {
  const [n, setN] = useState(value);
  useEffect(() => {
    if (!active) {
      setN(value);
      return;
    }
    let raf = 0;
    const from = n;
    const start = performance.now();
    const tick = (t: number) => {
      const p = Math.min(1, (t - start) / 700);
      const eased = 1 - Math.pow(1 - p, 3);
      setN(Math.round(from + (value - from) * eased));
      if (p < 1) raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [value, active]);
  return <>{n}</>;
}

/** Interactive composition — type + timeline rows, no nested card stage. */
export function DisruptionDemo() {
  const ref = useRef<HTMLElement>(null);
  const inView = useInView(ref, { once: true, amount: 0.35 });
  const reduce = useReducedMotion();
  const [shock, setShock] = useState<Shock | null>(null);

  useEffect(() => {
    if (!inView) return;
    const t = window.setTimeout(() => setShock("Burnout"), reduce ? 0 : 650);
    return () => window.clearTimeout(t);
  }, [inView, reduce]);

  const scene = shock ? SCENARIOS[shock] : null;
  const quarters = scene?.quarters ?? BASE;
  const score = scene?.score ?? 86;

  return (
    <section ref={ref} className="relative overflow-hidden bg-[#f0eee8] px-5 py-28 md:py-36">
      <div className="structural-grid pointer-events-none absolute inset-0" aria-hidden />
      <div className="hero-grain pointer-events-none absolute inset-0 opacity-[0.3]" aria-hidden />

      <div className="relative mx-auto grid w-[min(1180px,100%)] grid-cols-1 gap-14 lg:grid-cols-12 lg:gap-10">
        <div className="lg:col-span-5">
          <p className="mb-4 text-[0.7rem] font-semibold uppercase tracking-[0.18em] text-black/40">
            Disruption simulator
          </p>
          <h2 className="font-[family-name:var(--font-display)] text-[clamp(2.4rem,4.8vw,3.8rem)] font-black leading-[0.95] tracking-[-0.05em]">
            Watch a path absorb a shock.
          </h2>
          <p className="mt-6 max-w-sm text-[1.05rem] leading-relaxed text-black/55">
            Flip a constraint and the roadmap reshapes. Scripted demo of the simulator.
          </p>

          <div className="mt-10 flex flex-col gap-2">
            {(Object.keys(SCENARIOS) as Shock[]).map((s) => (
              <button
                key={s}
                type="button"
                onClick={() => setShock(s)}
                className={`border-b border-black/15 py-3 text-left text-lg font-semibold transition ${
                  shock === s ? "text-[#0a0a0a]" : "text-black/35 hover:text-black/60"
                }`}
              >
                <span className="mr-3 font-[family-name:var(--font-display)] text-sm text-black/30">
                  {shock === s ? "→" : "·"}
                </span>
                {s}
              </button>
            ))}
          </div>
        </div>

        <div className="lg:col-span-7 lg:self-center">
          <div className="mb-8 flex items-end justify-between gap-4 border-b border-black/15 pb-6">
            <div>
              <div className="text-[0.65rem] font-semibold uppercase tracking-[0.14em] text-black/40">
                Feasibility
              </div>
              <div className="mt-1 font-[family-name:var(--font-display)] text-[clamp(3.5rem,8vw,5.5rem)] font-black leading-none tracking-[-0.06em]">
                <Count value={score} active={inView} />
                <span className="text-[0.35em] text-black/30">%</span>
              </div>
            </div>
            {scene && (
              <motion.p
                key={scene.note}
                initial={reduce ? false : { opacity: 0, y: 6 }}
                animate={{ opacity: 1, y: 0 }}
                className="max-w-[14rem] text-right text-sm font-medium leading-snug text-black/50"
              >
                {scene.note}
              </motion.p>
            )}
          </div>

          <AnimatePresence mode="popLayout">
            <motion.div
              key={shock ?? "base"}
              className="space-y-0"
              initial={reduce ? false : { opacity: 0.35 }}
              animate={{ opacity: 1 }}
              transition={{ duration: 0.4 }}
            >
              {quarters.map((r, i) => (
                <motion.div
                  key={`${r.q}-${shock}`}
                  layout
                  initial={reduce ? false : { opacity: 0, y: 8 }}
                  animate={{ opacity: 1, y: 0 }}
                  transition={{ duration: 0.4, delay: i * 0.04, ease: revealEase }}
                  className="grid grid-cols-[4rem_1fr_auto] items-baseline gap-4 border-b border-black/10 py-4"
                >
                  <span
                    className={`font-[family-name:var(--font-display)] text-xl font-bold ${
                      r.status === "add" ? "text-[#0a0a0a]" : "text-black/35"
                    }`}
                  >
                    {r.q}
                  </span>
                  <div className="flex flex-wrap gap-x-4 gap-y-1">
                    {r.skills.map((s) => (
                      <span key={s} className="text-base font-medium text-black/75">
                        {s}
                      </span>
                    ))}
                  </div>
                  {r.status !== "ok" && (
                    <span className="text-[0.6rem] font-semibold uppercase tracking-[0.12em] text-black/40">
                      {r.status === "add" ? "Added" : "Shifted"}
                    </span>
                  )}
                </motion.div>
              ))}
            </motion.div>
          </AnimatePresence>
        </div>
      </div>
    </section>
  );
}
