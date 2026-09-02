"use client";

import { useReducedMotion } from "framer-motion";
import { useEffect, useRef } from "react";
import { LineReveal } from "@/components/LineReveal";

type Node = { x: number; y: number; r: number; phase: number };
type Edge = { a: number; b: number };

function buildGraph(count: number, w: number, h: number) {
  const nodes: Node[] = [];
  const edges: Edge[] = [];
  for (let i = 0; i < count; i++) {
    nodes.push({
      x: 40 + Math.random() * (w - 80),
      y: 40 + Math.random() * (h - 80),
      r: 2 + Math.random() * 2.5,
      phase: Math.random() * Math.PI * 2,
    });
  }
  for (let i = 0; i < count; i++) {
    for (let j = i + 1; j < count; j++) {
      const dx = nodes[i].x - nodes[j].x;
      const dy = nodes[i].y - nodes[j].y;
      if (dx * dx + dy * dy < 110 * 110 && Math.random() > 0.72) {
        edges.push({ a: i, b: j });
      }
    }
  }
  return { nodes, edges };
}

/** Section D — ambient skill knowledge-graph canvas. */
export function SkillConstellation() {
  const canvasRef = useRef<HTMLCanvasElement>(null);
  const wrapRef = useRef<HTMLElement>(null);
  const reduce = useReducedMotion();
  const running = useRef(false);
  const pathProgress = useRef(0);

  useEffect(() => {
    const canvas = canvasRef.current;
    const wrap = wrapRef.current;
    if (!canvas || !wrap) return;

    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let raf = 0;
    let graph = { nodes: [] as Node[], edges: [] as Edge[] };
    let pathIdx = [0, 1, 2, 3, 4, 5, 6, 7];
    let t0 = performance.now();

    const resize = () => {
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const { width, height } = wrap.getBoundingClientRect();
      canvas.width = Math.floor(width * dpr);
      canvas.height = Math.floor(height * dpr);
      canvas.style.width = `${width}px`;
      canvas.style.height = `${height}px`;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      graph = buildGraph(48, width, height);
      pathIdx = Array.from({ length: 9 }, () => Math.floor(Math.random() * graph.nodes.length));
    };

    const draw = (now: number) => {
      if (!running.current) return;
      const { width, height } = wrap.getBoundingClientRect();
      const elapsed = (now - t0) / 1000;
      ctx.clearRect(0, 0, width, height);

      if (!reduce) {
        pathProgress.current = Math.min(1, pathProgress.current + 0.004);
      } else {
        pathProgress.current = 1;
      }

      ctx.strokeStyle = "rgba(255,255,255,0.06)";
      ctx.lineWidth = 1;
      for (const e of graph.edges) {
        const a = graph.nodes[e.a];
        const b = graph.nodes[e.b];
        const ax = a.x + Math.sin(elapsed * 0.4 + a.phase) * 3;
        const ay = a.y + Math.cos(elapsed * 0.35 + a.phase) * 3;
        const bx = b.x + Math.sin(elapsed * 0.4 + b.phase) * 3;
        const by = b.y + Math.cos(elapsed * 0.35 + b.phase) * 3;
        ctx.beginPath();
        ctx.moveTo(ax, ay);
        ctx.lineTo(bx, by);
        ctx.stroke();
      }

      const steps = Math.floor(pathProgress.current * (pathIdx.length - 1));
      ctx.strokeStyle = "rgba(11,79,255,0.75)";
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      for (let i = 0; i <= steps; i++) {
        const n = graph.nodes[pathIdx[i]];
        if (!n) continue;
        const x = n.x + Math.sin(elapsed * 0.4 + n.phase) * 3;
        const y = n.y + Math.cos(elapsed * 0.35 + n.phase) * 3;
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();

      for (let i = 0; i < graph.nodes.length; i++) {
        const n = graph.nodes[i];
        const onPath = pathIdx.includes(i) && pathIdx.indexOf(i) <= steps;
        const x = n.x + (reduce ? 0 : Math.sin(elapsed * 0.4 + n.phase) * 3);
        const y = n.y + (reduce ? 0 : Math.cos(elapsed * 0.35 + n.phase) * 3);
        ctx.beginPath();
        ctx.arc(x, y, onPath ? n.r * 1.8 : n.r, 0, Math.PI * 2);
        ctx.fillStyle = onPath ? "rgba(255,255,255,0.9)" : "rgba(255,255,255,0.18)";
        ctx.fill();
      }

      raf = requestAnimationFrame(draw);
    };

    resize();
    const io = new IntersectionObserver(
      ([e]) => {
        const was = running.current;
        running.current = e.isIntersecting;
        if (e.isIntersecting) {
          if (pathProgress.current >= 1) pathProgress.current = 0.12;
          if (!was) raf = requestAnimationFrame(draw);
        }
      },
      { threshold: 0.12 }
    );
    io.observe(wrap);
    window.addEventListener("resize", resize);
    if (reduce) {
      running.current = true;
      pathProgress.current = 1;
    }
    raf = requestAnimationFrame(draw);

    return () => {
      cancelAnimationFrame(raf);
      io.disconnect();
      window.removeEventListener("resize", resize);
    };
  }, [reduce]);

  return (
    <section ref={wrapRef} className="relative min-h-[min(90vh,820px)] overflow-hidden bg-[#070707] px-5 py-28 md:py-36">
      <canvas ref={canvasRef} className="pointer-events-none absolute inset-0 h-full w-full" aria-hidden />
      <div className="relative mx-auto grid w-[min(1180px,100%)] grid-cols-1 gap-10 lg:grid-cols-12">
        <div className="lg:col-span-7">
          <p className="mb-6 text-[0.7rem] font-semibold uppercase tracking-[0.16em] text-white/50">
            Knowledge graph
          </p>
          <LineReveal
            lines={["130+ skills.", "One path that fits you."]}
            className="font-[family-name:var(--font-display)] text-[clamp(2.6rem,6vw,5rem)] font-black leading-[0.95] tracking-[-0.05em] text-white"
          />
        </div>
        <p className="max-w-sm self-end text-[1.05rem] leading-relaxed text-white/55 lg:col-span-4 lg:col-start-9">
          A living map of relationships. We light the route that matches your constraints, not a random playlist of courses.
        </p>
      </div>
    </section>
  );
}
