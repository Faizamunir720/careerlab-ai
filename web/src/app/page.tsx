"use client";

import Link from "next/link";
import { ArrowUpRight } from "lucide-react";
import {
  motion,
  useReducedMotion,
  useScroll,
  useTransform,
} from "framer-motion";
import { useRef } from "react";
import { HeroCardDeck } from "@/components/HeroCardDeck";
import { ScrollReveal, revealEase } from "@/components/ScrollReveal";
import { LineReveal } from "@/components/LineReveal";
import { EngineRoom } from "@/components/scenes/EngineRoom";
import { RoadmapTimeline } from "@/components/scenes/RoadmapTimeline";
import { SkillConstellation } from "@/components/scenes/SkillConstellation";
import { DisruptionDemo } from "@/components/scenes/DisruptionDemo";
import { CompareSplit } from "@/components/scenes/CompareSplit";

const WORK = [
  {
    href: "/recommend",
    num: "01",
    title: "Discover",
    blurb: "Rank careers into Immediate, Stretch, and Safe tracks from your skills and time.",
  },
  {
    href: "/planner",
    num: "02",
    title: "Planner",
    blurb: "Close skill gaps into Ideal, Fast, and Core quarter roadmaps.",
  },
  {
    href: "/simulator",
    num: "03",
    title: "Disruption",
    blurb: "Stress-test a path against burnout, budget cuts, and market shocks.",
  },
  {
    href: "/pivot",
    num: "04",
    title: "Pivot",
    blurb: "Find overlapping careers that reuse what you already know.",
  },
];

const MANIFESTO_LINES = [
  "Career advice is loud.",
  "Plans should be precise.",
  "We sequence skills under real",
  "constraints: time, prerequisites,",
  "and path risk, so you leave with a",
  "roadmap, not a mood board.",
];

export default function HomePage() {
  const heroRef = useRef<HTMLElement>(null);
  const reduce = useReducedMotion();

  const { scrollYProgress } = useScroll({
    target: heroRef,
    offset: ["start start", "end start"],
  });

  // Light parallax only
  const titleY = useTransform(scrollYProgress, [0, 1], [0, -48]);
  const shapeA = useTransform(scrollYProgress, [0, 1], [0, -24]);
  const shapeB = useTransform(scrollYProgress, [0, 1], [0, -18]);

  const load = (delayMs: number) =>
    reduce
      ? undefined
      : {
          initial: { opacity: 0, y: 20 } as const,
          animate: { opacity: 1, y: 0 } as const,
          transition: {
            duration: 0.9,
            delay: delayMs / 1000,
            ease: revealEase,
          },
        };

  return (
    <div className="text-[#0a0a0a]">
      {/* ========== HERO ========== */}
      <section
        ref={heroRef}
        className="relative min-h-[100svh] overflow-x-clip bg-[#f0eee8] px-5 pb-28 pt-28 md:pb-32 md:pt-32"
      >
        <div className="structural-grid pointer-events-none absolute inset-0" aria-hidden />
        <div className="hero-grain pointer-events-none absolute inset-0 opacity-[0.4]" aria-hidden />

        <motion.div
          aria-hidden
          style={{ y: reduce ? 0 : shapeA }}
          className="pointer-events-none absolute left-[6%] top-[42%] h-16 w-40 rounded-full border-2 border-black/10 bg-[#d9d5cc]/80 md:h-20 md:w-52"
        />
        <motion.div
          aria-hidden
          style={{ y: reduce ? 0 : shapeB }}
          className="pointer-events-none absolute right-[18%] top-[18%] h-14 w-28 rounded-full border-2 border-black/10 bg-black/[0.04] md:right-[22%]"
        />

        <div className="relative z-10 mx-auto w-[min(1180px,100%)]">
          <div className="grid grid-cols-1 gap-x-8 gap-y-6 lg:grid-cols-12 lg:gap-y-0">
            <motion.p
              className="max-w-[240px] text-[0.8rem] leading-relaxed text-black/50 lg:col-span-4 lg:col-start-1"
              {...load(0)}
            >
              Constraint-aware career systems for people who want a plan, not a pep talk.
            </motion.p>
            <motion.p
              className="text-[0.7rem] font-semibold uppercase tracking-[0.18em] text-black/40 lg:col-span-3 lg:col-start-10 lg:text-right"
              {...load(80)}
            >
              Est. roadmap engine
            </motion.p>

            <motion.div
              style={{ y: reduce ? 0 : titleY }}
              className="mt-10 lg:col-span-7 lg:col-start-1 lg:mt-14"
            >
              <h1 className="font-[family-name:var(--font-display)] text-[clamp(3.8rem,13.5vw,10.5rem)] font-black leading-[0.78] tracking-[-0.065em]">
                <span className="block overflow-hidden pb-[0.04em]">
                  <motion.span
                    className="block"
                    initial={reduce ? false : { opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.9, delay: 0.15, ease: revealEase }}
                  >
                    CAREER
                  </motion.span>
                </span>
                <span className="block overflow-hidden pb-[0.04em]">
                  <motion.span
                    className="block"
                    initial={reduce ? false : { opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    transition={{ duration: 0.9, delay: 0.25, ease: revealEase }}
                  >
                    LAB
                  </motion.span>
                </span>
              </h1>

              <motion.p
                className="mt-8 max-w-md text-[1.05rem] leading-relaxed text-black/65"
                {...load(400)}
              >
                Turn skill gaps into sequenced quarters. Prerequisites respected. Paths you can
                execute.
              </motion.p>

              <motion.div
                className="mt-8 flex flex-wrap gap-3"
                initial={reduce ? false : { opacity: 0, y: 20, scale: 0.95 }}
                animate={{ opacity: 1, y: 0, scale: 1 }}
                transition={{ duration: 0.9, delay: 0.55, ease: revealEase }}
              >
                <Link href="/recommend" className="btn-primary shadow-[4px_4px_0_#0a0a0a]">
                  Start free <ArrowUpRight size={16} />
                </Link>
                <Link href="/planner" className="btn-secondary shadow-[4px_4px_0_#0a0a0a]">
                  Open planner
                </Link>
              </motion.div>
            </motion.div>

            <div className="relative z-30 mt-12 lg:col-span-5 lg:col-start-8 lg:mt-8 lg:self-center">
              <HeroCardDeck scrollProgress={scrollYProgress} />
            </div>
          </div>
        </div>
      </section>

      {/* ========== MANIFESTO — scroll-scrubbed lines ========== */}
      <section className="relative bg-[#0a0a0a] px-5 py-32 text-white md:min-h-[90vh] md:py-40">
        <div className="relative mx-auto flex w-[min(1100px,100%)] flex-col justify-center md:min-h-[70vh]">
          <div className="grid grid-cols-1 gap-8 lg:grid-cols-12">
            <p className="text-[0.75rem] font-semibold uppercase tracking-[0.18em] text-white/50 lg:col-span-3">
              Manifesto
            </p>
            <div className="lg:col-span-9">
              <LineReveal
                lines={MANIFESTO_LINES}
                className="font-[family-name:var(--font-display)] text-[clamp(2.2rem,5vw,4rem)] font-black leading-[1.12] tracking-[-0.045em] text-white"
              />
            </div>
          </div>
          <div className="mt-20 grid grid-cols-3 gap-6 border-t border-white/15 pt-10 md:gap-12">
            {[
              { k: "3", v: "engines" },
              { k: "CSP", v: "scheduling" },
              { k: "GA", v: "path search" },
            ].map((s, i) => (
              <ScrollReveal key={s.v} delay={i * 100} fadeOnly>
                <div>
                  <div className="font-[family-name:var(--font-display)] text-[clamp(2rem,4vw,3.2rem)] font-black tracking-[-0.05em] text-white">
                    {s.k}
                  </div>
                  <div className="mt-2 text-[0.7rem] font-semibold uppercase tracking-[0.14em] text-white/45">
                    {s.v}
                  </div>
                </div>
              </ScrollReveal>
            ))}
          </div>
        </div>
      </section>

      {/* ========== A. ENGINE ROOM (replaces static Reason/Schedule/Optimize) ========== */}
      <EngineRoom />

      {/* ========== B. ROADMAP TIMELINE ========== */}
      <RoadmapTimeline />

      {/* ========== D. SKILL CONSTELLATION (breather) ========== */}
      <SkillConstellation />

      {/* ========== WORK — editorial index, not a card grid ========== */}
      <section className="relative overflow-hidden bg-[#f0eee8] px-5 py-28 md:py-36">
        <div className="structural-grid pointer-events-none absolute inset-0" aria-hidden />
        <div className="hero-grain pointer-events-none absolute inset-0 opacity-[0.3]" aria-hidden />

        <div className="relative mx-auto w-[min(1180px,100%)]">
          <ScrollReveal className="mb-16 grid grid-cols-1 gap-6 lg:grid-cols-12 lg:items-end">
            <div className="lg:col-span-7">
              <p className="mb-3 text-[0.75rem] font-semibold uppercase tracking-[0.18em] text-black/40">
                Surfaces
              </p>
              <h2 className="font-[family-name:var(--font-display)] text-[clamp(2.8rem,6vw,5rem)] font-black leading-[0.92] tracking-[-0.05em]">
                Our work
              </h2>
            </div>
            <Link
              href="/about"
              className="text-sm font-semibold underline underline-offset-4 lg:col-span-4 lg:col-start-9 lg:text-right"
            >
              How the engines work
            </Link>
          </ScrollReveal>

          <div className="border-t border-black/15">
            {WORK.map((w, i) => (
              <ScrollReveal key={w.href} delay={i * 80} fadeOnly>
                <Link
                  href={w.href}
                  className="group grid grid-cols-1 items-baseline gap-3 border-b border-black/15 py-8 transition md:grid-cols-12 md:gap-6 md:py-10"
                >
                  <span className="font-[family-name:var(--font-display)] text-sm font-bold text-black/30 md:col-span-1">
                    {w.num}
                  </span>
                  <h3 className="font-[family-name:var(--font-display)] text-[clamp(2rem,4vw,3.2rem)] font-black tracking-[-0.04em] transition group-hover:translate-x-1 md:col-span-4">
                    {w.title}
                  </h3>
                  <p className="max-w-md text-[0.95rem] leading-relaxed text-black/50 md:col-span-5">
                    {w.blurb}
                  </p>
                  <span className="flex items-center gap-1 text-xs font-semibold uppercase tracking-[0.14em] text-black/35 transition group-hover:text-[#0a0a0a] md:col-span-2 md:justify-end">
                    Open <ArrowUpRight size={14} className="transition group-hover:translate-x-0.5 group-hover:-translate-y-0.5" />
                  </span>
                </Link>
              </ScrollReveal>
            ))}
          </div>
        </div>
      </section>

      {/* ========== C. DISRUPTION DEMO ========== */}
      <DisruptionDemo />

      {/* ========== E. COMPARE SPLIT ========== */}
      <CompareSplit />

      {/* ========== CTA ========== */}
      <section className="relative overflow-hidden bg-[#0a0a0a] px-5 py-28 text-white md:min-h-[70vh] md:py-36">
        <ScrollReveal className="relative mx-auto grid w-[min(1180px,100%)] grid-cols-1 gap-12 lg:grid-cols-12 lg:items-end">
          <div className="lg:col-span-8">
            <p className="mb-5 text-[0.75rem] font-semibold uppercase tracking-[0.18em] text-white/45">
              Next step
            </p>
            <h2 className="font-[family-name:var(--font-display)] text-[clamp(3rem,8vw,6.5rem)] font-black leading-[0.88] tracking-[-0.06em] text-white">
              Ready when
              <br />
              you are.
            </h2>
          </div>
          <div className="flex flex-wrap gap-3 lg:col-span-4 lg:justify-end">
            <Link href="/recommend" className="btn-on-dark shadow-[4px_4px_0_#fff]">
              Discover careers <ArrowUpRight size={16} />
            </Link>
            <Link href="/contact" className="btn-ghost-on-dark">
              Contact
            </Link>
          </div>
        </ScrollReveal>
        <p className="relative mx-auto mt-20 w-[min(1180px,100%)] text-[0.7rem] uppercase tracking-[0.2em] text-white/25">
          Keep scrolling
        </p>
      </section>
    </div>
  );
}
