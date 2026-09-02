"use client";

import { motion, useReducedMotion } from "framer-motion";
import { revealEase } from "@/components/ScrollReveal";

const GENERIC = [
  "Learn some Python",
  "Build a portfolio",
  "Network more",
  "Maybe get a certification",
  "Stay consistent",
];

const LAB = [
  { q: "Q1", item: "SQL + spreadsheets · Core" },
  { q: "Q2", item: "Python for analysis · Build" },
  { q: "Q3", item: "Stats & Tableau · Stretch" },
  { q: "Q4", item: "Portfolio + interviews · Ship" },
];

/** Full-bleed split: vague advice vs locked path — no dual card panels. */
export function CompareSplit() {
  const reduce = useReducedMotion();

  return (
    <section className="relative overflow-hidden">
      <div className="grid min-h-[min(85vh,720px)] md:grid-cols-2">
        <div className="relative flex flex-col justify-center bg-[#e4e1d8] px-5 py-20 md:px-10 md:py-28 lg:px-16">
          <p className="mb-6 text-[0.7rem] font-semibold uppercase tracking-[0.18em] text-black/35">
            Generic advice
          </p>
          <h2 className="mb-10 max-w-sm font-[family-name:var(--font-display)] text-[clamp(1.8rem,3.2vw,2.6rem)] font-bold leading-[1.1] tracking-[-0.04em] text-black/40">
            Same goal. Different motion.
          </h2>
          <ul className="space-y-5">
            {GENERIC.map((line, i) => (
              <motion.li
                key={line}
                initial={reduce ? false : { opacity: 0, x: -10 }}
                whileInView={{ opacity: 0.5, x: 0 }}
                viewport={{ once: true, amount: 0.4 }}
                transition={{
                  duration: 0.8 + (i % 3) * 0.2,
                  delay: 0.06 * i,
                  ease: "easeInOut",
                }}
                className="font-[family-name:var(--font-display)] text-[clamp(1.15rem,2vw,1.45rem)] font-medium leading-snug text-black/45"
              >
                {line}
              </motion.li>
            ))}
          </ul>
        </div>

        <div className="relative flex flex-col justify-center bg-[#0a0a0a] px-5 py-20 text-white md:px-10 md:py-28 lg:px-16">
          <p className="mb-6 text-[0.7rem] font-semibold uppercase tracking-[0.18em] text-white/45">
            CAREERLAB output
          </p>
          <div className="space-y-0 border-t border-white/15">
            {LAB.map((row, i) => (
              <motion.div
                key={row.q}
                initial={reduce ? false : { opacity: 0, y: 14 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true, amount: 0.4 }}
                transition={{ duration: 0.55, delay: 0.08 * i, ease: revealEase }}
                className="grid grid-cols-[3.5rem_1fr] items-baseline gap-4 border-b border-white/15 py-5"
              >
                <span className="font-[family-name:var(--font-display)] text-sm font-bold text-white/35">
                  {row.q}
                </span>
                <span className="text-lg font-semibold tracking-tight md:text-xl">{row.item}</span>
              </motion.div>
            ))}
          </div>
          <motion.div
            initial={reduce ? false : { opacity: 0 }}
            whileInView={{ opacity: 1 }}
            viewport={{ once: true }}
            transition={{ duration: 0.6, delay: 0.45, ease: revealEase }}
            className="mt-10 font-[family-name:var(--font-display)] text-[clamp(2.5rem,5vw,3.8rem)] font-black leading-none tracking-[-0.05em]"
          >
            86%
            <span className="mt-2 block text-[0.28em] font-semibold uppercase tracking-[0.16em] text-white/40">
              Feasibility · CSP locked
            </span>
          </motion.div>
        </div>
      </div>
    </section>
  );
}
