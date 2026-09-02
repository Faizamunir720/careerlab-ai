"use client";

import { motion, useReducedMotion, useTransform } from "framer-motion";
import {
  Braces,
  Cloud,
  Code2,
  Database,
  GitBranch,
  LineChart,
  Server,
  Sheet,
  Terminal,
  Workflow,
} from "lucide-react";
import { useSectionProgress } from "@/hooks/useSectionProgress";

const SKILLS = [
  { label: "Python", Icon: Code2 },
  { label: "SQL", Icon: Database },
  { label: "Tableau", Icon: LineChart },
  { label: "Docker", Icon: Server },
  { label: "Git", Icon: GitBranch },
  { label: "Excel", Icon: Sheet },
  { label: "AWS", Icon: Cloud },
  { label: "Airflow", Icon: Workflow },
  { label: "dbt", Icon: Braces },
  { label: "Linux", Icon: Terminal },
  { label: "Pandas", Icon: Code2 },
  { label: "Spark", Icon: Server },
  { label: "Stats", Icon: LineChart },
  { label: "R", Icon: Code2 },
  { label: "Kafka", Icon: Workflow },
  { label: "Looker", Icon: LineChart },
];

const SCATTER = [
  { x: 8, y: 18 }, { x: 24, y: 10 }, { x: 42, y: 22 }, { x: 58, y: 8 },
  { x: 76, y: 16 }, { x: 90, y: 28 }, { x: 12, y: 42 }, { x: 30, y: 48 },
  { x: 48, y: 38 }, { x: 66, y: 46 }, { x: 84, y: 52 }, { x: 18, y: 68 },
  { x: 38, y: 74 }, { x: 56, y: 66 }, { x: 72, y: 78 }, { x: 88, y: 70 },
];

const QUARTERS = [
  { title: "01", focus: "Foundations", skills: ["SQL", "Excel", "Git", "Linux"] },
  { title: "02", focus: "Analysis", skills: ["Python", "Pandas", "Stats", "R"] },
  { title: "03", focus: "Visualization", skills: ["Tableau", "Looker", "dbt"] },
  { title: "04", focus: "Production", skills: ["Docker", "AWS", "Airflow", "Spark"] },
];

const TRACKS = [
  {
    name: "Ideal",
    score: 94,
    weeks: "42 wks",
    note: "Full depth · strongest hire signal",
    pills: ["SQL", "Python", "Tableau", "Docker", "AWS"],
  },
  {
    name: "Fast-Track",
    score: 81,
    weeks: "28 wks",
    note: "Reuse-heavy · earlier ship date",
    pills: ["SQL", "Python", "Looker", "Git"],
  },
  {
    name: "Core",
    score: 88,
    weeks: "36 wks",
    note: "Balanced risk · CSP locked",
    pills: ["SQL", "Excel", "Python", "Stats", "Tableau"],
  },
];

const HEADLINES = [
  "We check what's valid.",
  "We sequence it by quarter.",
  "We evolve it into multiple paths.",
];

/** Hero-grade composition: type + live diagram, not a nested card stage. */
export function EngineRoom() {
  const { ref, progress } = useSectionProgress();
  const reduce = useReducedMotion();

  const reasonOp = useTransform(progress, [0, 0.26, 0.34], [1, 1, 0]);
  const scheduleOp = useTransform(progress, [0.3, 0.38, 0.56, 0.66], [0, 1, 1, 0]);
  const optimizeOp = useTransform(progress, [0.62, 0.72, 1], [0, 1, 1]);
  const h0 = useTransform(progress, [0, 0.26, 0.3], [1, 1, 0]);
  const h1 = useTransform(progress, [0.3, 0.34, 0.58, 0.64], [0, 1, 1, 0]);
  const h2 = useTransform(progress, [0.64, 0.7, 1], [0, 1, 1]);
  const headlines = [h0, h1, h2];
  const fill0 = useTransform(progress, [0.36, 0.5], ["0%", "100%"]);
  const fill1 = useTransform(progress, [0.4, 0.54], ["0%", "100%"]);
  const fill2 = useTransform(progress, [0.44, 0.58], ["0%", "100%"]);
  const fill3 = useTransform(progress, [0.48, 0.62], ["0%", "100%"]);
  const fills = [fill0, fill1, fill2, fill3];

  return (
    <div ref={ref} role="region" aria-label="The engine room" className="relative h-[280vh] bg-[#f0eee8]">
      <div className="sticky top-0 flex h-[100svh] flex-col justify-center overflow-hidden">
        <div className="structural-grid pointer-events-none absolute inset-0" aria-hidden />
        <div className="hero-grain pointer-events-none absolute inset-0 opacity-[0.35]" aria-hidden />

        <div className="relative mx-auto grid w-[min(1180px,100%)] grid-cols-1 gap-10 px-5 py-16 lg:grid-cols-12 lg:gap-8 lg:py-20">
          <div className="lg:col-span-5 lg:self-center">
            <p className="mb-4 text-[0.7rem] font-semibold uppercase tracking-[0.18em] text-black/40">
              The engine room
            </p>

            {reduce ? (
              <h2 className="font-[family-name:var(--font-display)] text-[clamp(2.2rem,4.5vw,3.6rem)] font-black leading-[0.95] tracking-[-0.05em] text-[#0a0a0a]">
                {HEADLINES[2]}
              </h2>
            ) : (
              <div className="relative min-h-[4.2em]">
                {HEADLINES.map((text, i) => (
                  <motion.h2
                    key={text}
                    style={{ opacity: headlines[i] }}
                    className="absolute inset-x-0 font-[family-name:var(--font-display)] text-[clamp(2.2rem,4.5vw,3.6rem)] font-black leading-[0.95] tracking-[-0.05em] text-[#0a0a0a]"
                  >
                    {text}
                  </motion.h2>
                ))}
              </div>
            )}

            <p className="mt-8 max-w-sm text-[1.05rem] leading-relaxed text-black/55">
              Prolog rules, CSP quarters, genetic path variants: the same pipeline that powers the tools.
            </p>
          </div>

          <div className="relative min-h-[min(420px,52vh)] lg:col-span-7">
            {reduce ? (
              <div className="flex h-full flex-col justify-center gap-8 border-t border-black/15 pt-8">
                {TRACKS.map((t) => (
                  <TrackRow key={t.name} t={t} />
                ))}
              </div>
            ) : (
              <>
                <motion.div className="absolute inset-0" style={{ opacity: reasonOp }}>
                  <svg className="absolute inset-0 h-full w-full" aria-hidden>
                    {SCATTER.slice(0, 8).map((a, i) => {
                      const b = SCATTER[(i + 5) % SCATTER.length];
                      return (
                        <line
                          key={i}
                          x1={`${a.x}%`}
                          y1={`${a.y}%`}
                          x2={`${b.x}%`}
                          y2={`${b.y}%`}
                          stroke="rgba(10,10,10,0.12)"
                          strokeWidth="1"
                          strokeDasharray="3 5"
                        />
                      );
                    })}
                  </svg>
                  {SKILLS.map((s, i) => {
                    const p = SCATTER[i % SCATTER.length];
                    const Icon = s.Icon;
                    return (
                      <span
                        key={s.label}
                        className="engine-pill absolute inline-flex items-center gap-1.5 whitespace-nowrap rounded-full border border-black/15 bg-white/90 px-2.5 py-1 text-[0.7rem] font-semibold text-[#0a0a0a] backdrop-blur-sm"
                        style={{
                          left: `${p.x}%`,
                          top: `${p.y}%`,
                          transform: "translate(-50%, -50%)",
                          animationDelay: `${(i % 6) * 0.3}s`,
                        }}
                      >
                        <Icon size={12} strokeWidth={2.2} className="opacity-50" />
                        {s.label}
                      </span>
                    );
                  })}
                </motion.div>

                <motion.div
                  className="absolute inset-0 grid grid-cols-2 gap-x-6 gap-y-8 border-t border-black/15 pt-6 md:grid-cols-4 md:gap-x-8"
                  style={{ opacity: scheduleOp }}
                >
                  {QUARTERS.map((q, qi) => (
                    <div key={q.title} className="flex flex-col">
                      <div className="font-[family-name:var(--font-display)] text-[clamp(2.5rem,5vw,3.5rem)] font-black leading-none tracking-[-0.06em] text-[#0a0a0a]">
                        {q.title}
                      </div>
                      <div className="mt-2 text-[0.65rem] font-semibold uppercase tracking-[0.14em] text-black/40">
                        {q.focus}
                      </div>
                      <ul className="mt-4 space-y-2 border-t border-black/10 pt-3">
                        {q.skills.map((name) => (
                          <li key={name} className="text-sm font-medium text-black/70">
                            {name}
                          </li>
                        ))}
                      </ul>
                      <div className="mt-auto pt-4">
                        <div className="h-px overflow-hidden bg-black/10">
                          <motion.div className="h-full bg-[#0a0a0a]" style={{ width: fills[qi] }} />
                        </div>
                      </div>
                    </div>
                  ))}
                </motion.div>

                <motion.div
                  className="absolute inset-0 flex flex-col justify-center gap-0 border-t border-black/15"
                  style={{ opacity: optimizeOp }}
                >
                  {TRACKS.map((t) => (
                    <TrackRow key={t.name} t={t} />
                  ))}
                </motion.div>
              </>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

function TrackRow({ t }: { t: (typeof TRACKS)[number] }) {
  return (
    <div className="grid grid-cols-[1fr_auto] items-end gap-4 border-b border-black/15 py-5 first:border-t md:grid-cols-[minmax(0,1.1fr)_auto_minmax(0,1.4fr)] md:items-center">
      <div>
        <div className="font-[family-name:var(--font-display)] text-2xl font-bold tracking-tight md:text-3xl">
          {t.name}
        </div>
        <div className="mt-1 text-[0.65rem] font-semibold uppercase tracking-[0.12em] text-black/40">
          {t.weeks} · {t.note}
        </div>
      </div>
      <div className="text-right">
        <div className="font-[family-name:var(--font-display)] text-[clamp(2.4rem,4vw,3.2rem)] font-black leading-none tracking-[-0.05em]">
          {t.score}
        </div>
        <div className="mt-1 text-[0.6rem] font-semibold uppercase tracking-[0.12em] text-black/40">
          Fitness
        </div>
      </div>
      <div className="col-span-2 mt-3 flex flex-wrap gap-x-3 gap-y-1 md:col-span-1 md:mt-0 md:justify-end">
        {t.pills.map((s) => (
          <span key={s} className="text-sm font-medium text-black/55">
            {s}
          </span>
        ))}
      </div>
    </div>
  );
}
