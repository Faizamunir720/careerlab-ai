"use client";

import { motion, useReducedMotion } from "framer-motion";
import type { ReactNode } from "react";

/** Cinematic ease — slow slide-deck feel (~0.9–1.1s). */
export const revealEase = [0.22, 1, 0.36, 1] as const;
export const REVEAL_DURATION = 1.0;

type RevealProps = {
  children: ReactNode;
  className?: string;
  /** Delay in ms (matches data-reveal-delay convention). */
  delay?: number;
  /** Fade + scale settle (for CTAs). */
  settle?: boolean;
  /** Opacity-only — avoids Lenis jitter from translateY. */
  fadeOnly?: boolean;
};

/**
 * Shared one-shot scroll reveal — mirrors data-reveal / .is-visible semantics.
 * once: true, ~15% threshold, respects prefers-reduced-motion.
 */
export function ScrollReveal({
  children,
  className = "",
  delay = 0,
  settle = false,
  fadeOnly = false,
}: RevealProps) {
  const reduce = useReducedMotion();

  if (reduce) {
    return <div className={className}>{children}</div>;
  }

  const initial = fadeOnly
    ? { opacity: 0 }
    : settle
      ? { opacity: 0, y: 20, scale: 0.95 }
      : { opacity: 0, y: 24 };

  const visible = fadeOnly
    ? { opacity: 1 }
    : settle
      ? { opacity: 1, y: 0, scale: 1 }
      : { opacity: 1, y: 0 };

  return (
    <motion.div
      className={className}
      initial={initial}
      whileInView={visible}
      viewport={{ once: true, amount: 0.15, margin: "-10% 0px" }}
      transition={{
        duration: REVEAL_DURATION,
        delay: delay / 1000,
        ease: revealEase,
      }}
    >
      {children}
    </motion.div>
  );
}
