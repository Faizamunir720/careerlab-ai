"use client";

import { useRef } from "react";
import { useScroll, useTransform, type MotionValue } from "framer-motion";

/**
 * Maps vertical scroll through a tall section to 0–1 progress.
 * Pair with a sticky inner viewport (CSS sticky) for pin-scrub scenes.
 */
export function useSectionProgress() {
  const ref = useRef<HTMLDivElement>(null);
  const { scrollYProgress } = useScroll({
    target: ref,
    offset: ["start start", "end end"],
  });
  return { ref, progress: scrollYProgress };
}

/** Clamp a global 0–1 progress into a local segment, remapped to 0–1. */
export function useSegment(
  progress: MotionValue<number>,
  from: number,
  to: number
): MotionValue<number> {
  return useTransform(progress, [from, to], [0, 1], { clamp: true });
}
