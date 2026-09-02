"use client";

import {
  motion,
  useMotionValue,
  useReducedMotion,
  useSpring,
  useTransform,
  type MotionValue,
} from "framer-motion";
import { useState, type MouseEvent } from "react";
import { revealEase } from "@/components/ScrollReveal";

type DeckCard = {
  title: string;
  badge: string;
  meta: string;
  score: number;
  rows: { q: string; label: string; tag: string; w: string }[];
  unlock: string;
};

const DECK: DeckCard[] = [
  {
    title: "Data Analyst",
    badge: "Ideal path",
    meta: "4 quarters · 11 skills · CSP locked",
    score: 86,
    rows: [
      { q: "Q1", label: "SQL + spreadsheets", tag: "Core", w: "72%" },
      { q: "Q2", label: "Python for analysis", tag: "Build", w: "54%" },
      { q: "Q3", label: "Stats & viz", tag: "Stretch", w: "38%" },
      { q: "Q4", label: "Portfolio + interviews", tag: "Ship", w: "22%" },
    ],
    unlock: "Tableau dashboards",
  },
  {
    title: "ML Engineer",
    badge: "Stretch path",
    meta: "5 quarters · 14 skills · high infra",
    score: 71,
    rows: [
      { q: "Q1", label: "Python + linear algebra", tag: "Core", w: "80%" },
      { q: "Q2", label: "ML foundations", tag: "Build", w: "58%" },
      { q: "Q3", label: "PyTorch + training", tag: "Stretch", w: "40%" },
      { q: "Q4", label: "Deploy + MLOps", tag: "Ship", w: "25%" },
    ],
    unlock: "Feature stores",
  },
  {
    title: "Product Analyst",
    badge: "Fast track",
    meta: "3 quarters · 9 skills · reuse heavy",
    score: 91,
    rows: [
      { q: "Q1", label: "SQL + metrics", tag: "Core", w: "78%" },
      { q: "Q2", label: "Experiment design", tag: "Build", w: "60%" },
      { q: "Q3", label: "Dashboard systems", tag: "Ship", w: "45%" },
      { q: "Q4", label: "Stakeholder reviews", tag: "Ship", w: "30%" },
    ],
    unlock: "Amplitude funnels",
  },
  {
    title: "Data Engineer",
    badge: "Core path",
    meta: "4 quarters · 12 skills · pipeline focus",
    score: 78,
    rows: [
      { q: "Q1", label: "SQL + modeling", tag: "Core", w: "70%" },
      { q: "Q2", label: "Python + ETL", tag: "Build", w: "52%" },
      { q: "Q3", label: "Airflow + dbt", tag: "Stretch", w: "36%" },
      { q: "Q4", label: "Cloud pipelines", tag: "Ship", w: "20%" },
    ],
    unlock: "Spark jobs",
  },
];

const REST = [
  { x: -16, y: 12, r: -7, s: 0.93 },
  { x: -5, y: 7, r: -2.5, s: 0.96 },
  { x: 5, y: 3, r: 2, s: 0.98 },
  { x: 0, y: 0, r: 0, s: 1 },
];

const FAN = [
  { x: -78, y: 12, r: -11, s: 0.94 },
  { x: -30, y: -6, r: -4, s: 0.97 },
  { x: 30, y: -6, r: 4, s: 0.97 },
  { x: 78, y: 10, r: 11, s: 1 },
];

function PreviewFace({ card }: { card: DeckCard }) {
  return (
    <div className="flex h-full flex-col p-5 md:p-6">
      <div className="mb-4 flex items-center justify-between gap-3">
        <span className="text-[0.65rem] font-semibold uppercase tracking-[0.18em] text-white/55">
          Live preview
        </span>
        <span className="shrink-0 rounded-full bg-white px-2.5 py-1 text-[0.65rem] font-bold text-black">
          {card.badge}
        </span>
      </div>
      <h2 className="font-[family-name:var(--font-display)] text-[1.45rem] font-bold leading-tight tracking-tight text-white md:text-[1.65rem]">
        {card.title}
      </h2>
      <p className="mt-1.5 text-sm text-white/60">{card.meta}</p>
      <div className="mt-5 flex-1 space-y-3">
        {card.rows.map((row) => (
          <div key={row.q}>
            <div className="mb-1 flex items-baseline justify-between gap-2">
              <div className="flex min-w-0 items-baseline gap-2">
                <span className="text-xs font-bold text-white/45">{row.q}</span>
                <span className="truncate text-sm font-medium text-white/90">{row.label}</span>
              </div>
              <span className="shrink-0 text-[0.6rem] font-semibold uppercase tracking-[0.12em] text-white/45">
                {row.tag}
              </span>
            </div>
            <div className="h-1 overflow-hidden rounded-full bg-white/15">
              <div className="h-full rounded-full bg-white/75" style={{ width: row.w }} />
            </div>
          </div>
        ))}
      </div>
      <div className="mt-5 flex items-center justify-between border-t border-white/15 pt-3">
        <span className="text-xs font-medium text-white/55">Feasibility</span>
        <span className="font-[family-name:var(--font-display)] text-2xl font-bold text-white">
          {card.score}%
        </span>
      </div>
      <div className="mt-4 rounded-xl bg-white px-3.5 py-2.5 text-[#0a0a0a]">
        <div className="text-[0.6rem] font-semibold uppercase tracking-[0.14em] text-black/45">
          Next unlock
        </div>
        <div className="mt-0.5 text-sm font-bold leading-snug">{card.unlock}</div>
      </div>
    </div>
  );
}

function DeckCardItem({
  card,
  index,
  hovered,
  scrollProgress,
}: {
  card: DeckCard;
  index: number;
  hovered: boolean;
  scrollProgress: MotionValue<number>;
}) {
  const pose = hovered ? FAN[index] : REST[index];
  const exitX = useTransform(scrollProgress, [0, 0.5, 1], [0, 50 + index * 30, 240 + index * 55]);
  const exitY = useTransform(scrollProgress, [0, 0.5, 1], [0, -30 - index * 14, -180 - index * 40]);
  const exitR = useTransform(scrollProgress, [0, 0.5, 1], [0, 8 + index * 4, 22 + index * 9]);
  const exitOp = useTransform(scrollProgress, [0.4, 0.9], [1, 0]);

  return (
    <motion.div
      className="absolute inset-x-0 top-0 mx-auto h-[min(480px,68vw)] w-[min(360px,92%)] will-change-transform"
      style={{ zIndex: index + 1, x: exitX, y: exitY, rotate: exitR, opacity: exitOp }}
    >
      <motion.div
        className="h-full overflow-hidden rounded-[1.4rem] border-2 border-[#0a0a0a] bg-[#111] text-white shadow-[8px_8px_0_#0a0a0a]"
        animate={{
          x: pose.x,
          y: pose.y,
          rotate: pose.r,
          scale: pose.s,
        }}
        transition={{ type: "spring", stiffness: 170, damping: 20 }}
      >
        <motion.div
          className="h-full"
          animate={!hovered && index === 3 ? { y: [0, -5, 0] } : { y: 0 }}
          transition={
            !hovered && index === 3
              ? { duration: 3.4, repeat: Infinity, ease: "easeInOut" }
              : { duration: 0.25 }
          }
        >
          <PreviewFace card={card} />
        </motion.div>
      </motion.div>
    </motion.div>
  );
}

/** Stacked fan deck: idle bob, hover spread, scroll arc-dismiss. */
export function HeroCardDeck({
  scrollProgress,
}: {
  scrollProgress: MotionValue<number>;
}) {
  const reduce = useReducedMotion();
  const [hovered, setHovered] = useState(false);
  const mx = useMotionValue(0);
  const my = useMotionValue(0);
  const springX = useSpring(mx, { stiffness: 120, damping: 18 });
  const springY = useSpring(my, { stiffness: 120, damping: 18 });

  function onMove(e: MouseEvent<HTMLDivElement>) {
    if (reduce) return;
    const r = e.currentTarget.getBoundingClientRect();
    mx.set(((e.clientX - r.left) / r.width - 0.5) * 8);
    my.set(((e.clientY - r.top) / r.height - 0.5) * 6);
  }

  if (reduce) {
    return (
      <div className="relative mx-auto w-full max-w-[380px] lg:ml-auto">
        <div className="overflow-hidden rounded-[1.4rem] border-2 border-[#0a0a0a] bg-[#111] text-white shadow-[8px_8px_0_#0a0a0a]">
          <PreviewFace card={DECK[0]} />
        </div>
      </div>
    );
  }

  return (
    <motion.div
      className="relative mx-auto h-[min(520px,72vw)] w-full max-w-[400px] lg:ml-auto"
      style={{ x: springX, y: springY }}
      onMouseMove={onMove}
      onMouseEnter={() => setHovered(true)}
      onMouseLeave={() => {
        setHovered(false);
        mx.set(0);
        my.set(0);
      }}
      initial={{ opacity: 0, y: 28 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 1.05, delay: 0.2, ease: revealEase }}
    >
      {DECK.map((card, i) => (
        <DeckCardItem
          key={card.title}
          card={card}
          index={i}
          hovered={hovered}
          scrollProgress={scrollProgress}
        />
      ))}
    </motion.div>
  );
}
