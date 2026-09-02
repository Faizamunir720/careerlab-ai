"use client";

import {
  motion,
  useReducedMotion,
  useScroll,
  useTransform,
  type MotionValue,
} from "framer-motion";
import { useRef } from "react";

function ScrubLine({
  children,
  progress,
  index,
  total,
}: {
  children: string;
  progress: MotionValue<number>;
  index: number;
  total: number;
}) {
  const start = index / total;
  const end = Math.min(1, start + 0.75 / total);
  // Opacity only — no translateY (Lenis + transform = shaky)
  const opacity = useTransform(progress, [start, end], [0.1, 1]);

  return (
    <motion.span style={{ opacity }} className="block will-change-[opacity]">
      {children}
    </motion.span>
  );
}

/**
 * Scroll-scrubbed line illumination.
 * Each line brightens as you scroll through the block — no enter/exit y motion.
 */
export function LineReveal({
  lines,
  className = "",
}: {
  lines: string[];
  className?: string;
  lineClassName?: string;
  staggerMs?: number;
}) {
  const ref = useRef<HTMLDivElement>(null);
  const reduce = useReducedMotion();

  const { scrollYProgress } = useScroll({
    target: ref,
    offset: ["start 0.85", "center 0.3"],
  });

  if (reduce) {
    return (
      <div className={className}>
        {lines.map((line) => (
          <span key={line} className="block">
            {line}
          </span>
        ))}
      </div>
    );
  }

  return (
    <div ref={ref} className={className}>
      {lines.map((line, i) => (
        <ScrubLine
          key={`${i}-${line.slice(0, 24)}`}
          progress={scrollYProgress}
          index={i}
          total={lines.length}
        >
          {line}
        </ScrubLine>
      ))}
    </div>
  );
}
