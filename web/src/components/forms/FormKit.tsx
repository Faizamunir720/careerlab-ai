"use client";

import { AnimatePresence, motion, useReducedMotion } from "framer-motion";
import { Check, ChevronDown, Minus, Plus, Search, X } from "lucide-react";
import { useMemo, useState, type ReactNode } from "react";

const ease = [0.22, 1, 0.36, 1] as const;

export function PageHeader({
  eyebrow,
  title,
  description,
}: {
  eyebrow: string;
  title: string;
  description: string;
}) {
  return (
    <div className="mb-12 max-w-2xl">
      <p className="mb-3 text-[0.7rem] font-semibold uppercase tracking-[0.18em] text-black/45">
        {eyebrow}
      </p>
      <h1 className="mb-4 font-[family-name:var(--font-display)] text-[clamp(2.2rem,4.5vw,3.2rem)] font-black leading-[0.95] tracking-[-0.045em] text-[#0a0a0a]">
        {title}
      </h1>
      <p className="text-[1.05rem] leading-relaxed text-black/55">{description}</p>
    </div>
  );
}

export function FormPanel({
  children,
  className = "",
}: {
  children: ReactNode;
  className?: string;
}) {
  return (
    <div
      className={`rounded-[1.35rem] border-2 border-[#0a0a0a] bg-white p-5 shadow-[6px_6px_0_#0a0a0a] md:p-6 ${className}`}
    >
      {children}
    </div>
  );
}

export function Field({
  label,
  hint,
  children,
}: {
  label: string;
  hint?: string;
  children: ReactNode;
}) {
  return (
    <div className="space-y-2">
      <div className="flex items-baseline justify-between gap-3">
        <label className="text-[0.7rem] font-semibold uppercase tracking-[0.14em] text-black/50">
          {label}
        </label>
        {hint ? <span className="text-[0.7rem] font-medium text-black/35">{hint}</span> : null}
      </div>
      {children}
    </div>
  );
}

export function NumberStepper({
  value,
  onChange,
  min = 0.5,
  max = 10,
  step = 0.5,
  suffix,
}: {
  value: number;
  onChange: (n: number) => void;
  min?: number;
  max?: number;
  step?: number;
  suffix?: string;
}) {
  const reduce = useReducedMotion();
  const clamp = (n: number) => Math.min(max, Math.max(min, Math.round(n / step) * step));

  return (
    <div className="flex items-center gap-2 rounded-2xl border-2 border-[#0a0a0a] bg-[#f0eee8] p-1.5">
      <button
        type="button"
        aria-label="Decrease"
        onClick={() => onChange(clamp(value - step))}
        className="flex h-11 w-11 items-center justify-center rounded-xl bg-white text-[#0a0a0a] transition hover:bg-[#0a0a0a] hover:text-white"
      >
        <Minus size={16} strokeWidth={2.5} />
      </button>
      <motion.div
        key={value}
        initial={reduce ? false : { opacity: 0.4, y: 4 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.2, ease }}
        className="flex flex-1 items-baseline justify-center gap-1.5"
      >
        <span className="font-[family-name:var(--font-display)] text-2xl font-black tracking-tight">
          {value}
        </span>
        {suffix ? (
          <span className="text-xs font-semibold uppercase tracking-[0.12em] text-black/40">
            {suffix}
          </span>
        ) : null}
      </motion.div>
      <button
        type="button"
        aria-label="Increase"
        onClick={() => onChange(clamp(value + step))}
        className="flex h-11 w-11 items-center justify-center rounded-xl bg-white text-[#0a0a0a] transition hover:bg-[#0a0a0a] hover:text-white"
      >
        <Plus size={16} strokeWidth={2.5} />
      </button>
    </div>
  );
}

export function SegmentedControl({
  value,
  onChange,
  options,
}: {
  value: string;
  onChange: (v: string) => void;
  options: { value: string; label: string; hint?: string }[];
}) {
  return (
    <div className="grid gap-2" style={{ gridTemplateColumns: `repeat(${Math.min(options.length, 4)}, 1fr)` }}>
      {options.map((opt) => {
        const active = opt.value === value;
        return (
          <button
            key={opt.value}
            type="button"
            onClick={() => onChange(opt.value)}
            className={`rounded-2xl border-2 px-3 py-3 text-left transition ${
              active
                ? "border-[#0a0a0a] bg-[#0a0a0a] text-white shadow-[3px_3px_0_rgba(0,0,0,0.15)]"
                : "border-black/15 bg-[#f0eee8] text-[#0a0a0a] hover:border-black/35"
            }`}
          >
            <span className="block text-sm font-bold tracking-tight">{opt.label}</span>
            {opt.hint ? (
              <span
                className={`mt-0.5 block text-[0.65rem] font-medium ${
                  active ? "text-white/55" : "text-black/40"
                }`}
              >
                {opt.hint}
              </span>
            ) : null}
          </button>
        );
      })}
    </div>
  );
}

export function SelectField({
  value,
  onChange,
  options,
}: {
  value: string;
  onChange: (v: string) => void;
  options: { value: string; label: string }[];
}) {
  return (
    <div className="relative">
      <select
        value={value}
        onChange={(e) => onChange(e.target.value)}
        className="w-full appearance-none rounded-2xl border-2 border-[#0a0a0a] bg-[#f0eee8] px-4 py-3.5 pr-11 text-sm font-semibold text-[#0a0a0a] outline-none transition focus:bg-white"
      >
        {options.map((o) => (
          <option key={o.value} value={o.value}>
            {o.label}
          </option>
        ))}
      </select>
      <ChevronDown
        size={16}
        className="pointer-events-none absolute right-4 top-1/2 -translate-y-1/2 text-black/40"
      />
    </div>
  );
}

/** Searchable multi-select skill chips — replaces bare checkbox lists. */
export function SkillPicker({
  skills,
  selected,
  onToggle,
  loading,
}: {
  skills: string[];
  selected: Record<string, number>;
  onToggle: (name: string) => void;
  loading?: boolean;
}) {
  const [query, setQuery] = useState("");
  const reduce = useReducedMotion();
  const selectedKeys = Object.keys(selected);

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return skills;
    return skills.filter((s) => s.toLowerCase().includes(q));
  }, [skills, query]);

  return (
    <div className="space-y-3">
      <div className="relative">
        <Search size={15} className="pointer-events-none absolute left-3.5 top-1/2 -translate-y-1/2 text-black/35" />
        <input
          type="search"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search skills…"
          className="w-full rounded-2xl border-2 border-black/12 bg-[#f0eee8] py-3 pl-10 pr-3 text-sm font-medium outline-none transition placeholder:text-black/30 focus:border-[#0a0a0a] focus:bg-white"
        />
      </div>

      {selectedKeys.length > 0 && (
        <div className="flex flex-wrap gap-1.5">
          <AnimatePresence initial={false}>
            {selectedKeys.map((s) => (
              <motion.button
                key={s}
                type="button"
                layout
                initial={reduce ? false : { opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                exit={{ opacity: 0, scale: 0.9 }}
                onClick={() => onToggle(s)}
                className="inline-flex items-center gap-1.5 rounded-full border-2 border-[#0a0a0a] bg-[#0a0a0a] px-2.5 py-1 text-[0.7rem] font-semibold text-white"
              >
                {s}
                <X size={12} strokeWidth={2.5} />
              </motion.button>
            ))}
          </AnimatePresence>
        </div>
      )}

      <div className="max-h-56 space-y-1 overflow-y-auto rounded-2xl border-2 border-black/10 bg-[#fafaf8] p-2">
        {loading && (
          <p className="px-3 py-6 text-center text-sm text-black/40">Loading skills…</p>
        )}
        {!loading && filtered.length === 0 && (
          <p className="px-3 py-6 text-center text-sm text-black/40">No matches</p>
        )}
        {filtered.map((s) => {
          const on = !!selected[s];
          return (
            <button
              key={s}
              type="button"
              onClick={() => onToggle(s)}
              className={`flex w-full items-center gap-3 rounded-xl px-3 py-2.5 text-left text-sm font-medium transition ${
                on
                  ? "bg-[#0a0a0a] text-white"
                  : "text-[#0a0a0a] hover:bg-white"
              }`}
            >
              <span
                className={`flex h-5 w-5 shrink-0 items-center justify-center rounded-md border-2 ${
                  on ? "border-white bg-white text-[#0a0a0a]" : "border-black/20"
                }`}
              >
                {on ? <Check size={12} strokeWidth={3} /> : null}
              </span>
              {s}
            </button>
          );
        })}
      </div>
    </div>
  );
}

export function EmptyState({ children }: { children: ReactNode }) {
  return (
    <div className="flex min-h-[280px] items-center justify-center rounded-[1.35rem] border-2 border-dashed border-black/15 bg-white/60 px-8 py-16 text-center">
      <p className="max-w-xs text-sm leading-relaxed text-black/45">{children}</p>
    </div>
  );
}

export function TextInput({
  value,
  onChange,
  placeholder,
  type = "text",
  required,
}: {
  value?: string;
  onChange?: (v: string) => void;
  placeholder?: string;
  type?: string;
  required?: boolean;
}) {
  return (
    <input
      type={type}
      value={value}
      required={required}
      onChange={onChange ? (e) => onChange(e.target.value) : undefined}
      placeholder={placeholder}
      className="w-full rounded-2xl border-2 border-[#0a0a0a] bg-[#f0eee8] px-4 py-3.5 text-sm font-semibold text-[#0a0a0a] outline-none transition placeholder:font-medium placeholder:text-black/30 focus:bg-white"
    />
  );
}

export function TextArea({
  placeholder,
  required,
  rows = 5,
}: {
  placeholder?: string;
  required?: boolean;
  rows?: number;
}) {
  return (
    <textarea
      required={required}
      rows={rows}
      placeholder={placeholder}
      className="w-full resize-y rounded-2xl border-2 border-[#0a0a0a] bg-[#f0eee8] px-4 py-3.5 text-sm font-medium text-[#0a0a0a] outline-none transition placeholder:text-black/30 focus:bg-white"
    />
  );
}

/** Compact level steppers for planner skill ratings. */
export function SkillLevelGrid({
  skills,
  levels,
  onChange,
  loading,
}: {
  skills: string[];
  levels: Record<string, number>;
  onChange: (name: string, level: number) => void;
  loading?: boolean;
}) {
  const [query, setQuery] = useState("");
  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    const list = q ? skills.filter((s) => s.toLowerCase().includes(q)) : skills;
    return list.slice(0, 60);
  }, [skills, query]);

  return (
    <div className="space-y-3">
      <div className="relative">
        <Search size={15} className="pointer-events-none absolute left-3.5 top-1/2 -translate-y-1/2 text-black/35" />
        <input
          type="search"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search skills…"
          className="w-full rounded-2xl border-2 border-black/12 bg-[#f0eee8] py-3 pl-10 pr-3 text-sm font-medium outline-none transition placeholder:text-black/30 focus:border-[#0a0a0a] focus:bg-white"
        />
      </div>
      <div className="max-h-56 space-y-1 overflow-y-auto rounded-2xl border-2 border-black/10 bg-[#fafaf8] p-2">
        {loading && <p className="px-3 py-6 text-center text-sm text-black/40">Loading…</p>}
        {filtered.map((s) => {
          const n = levels[s] || 0;
          return (
            <div
              key={s}
              className="flex items-center justify-between gap-3 rounded-xl px-3 py-2 hover:bg-white"
            >
              <span className="min-w-0 truncate text-sm font-medium">{s}</span>
              <div className="flex shrink-0 items-center gap-1">
                <button
                  type="button"
                  aria-label={`Decrease ${s}`}
                  onClick={() => onChange(s, Math.max(0, n - 1))}
                  className="flex h-8 w-8 items-center justify-center rounded-lg border border-black/15 bg-white text-[#0a0a0a] hover:bg-[#0a0a0a] hover:text-white"
                >
                  <Minus size={12} strokeWidth={2.5} />
                </button>
                <span className="w-7 text-center font-[family-name:var(--font-display)] text-sm font-bold">
                  {n}
                </span>
                <button
                  type="button"
                  aria-label={`Increase ${s}`}
                  onClick={() => onChange(s, Math.min(10, n + 1))}
                  className="flex h-8 w-8 items-center justify-center rounded-lg border border-black/15 bg-white text-[#0a0a0a] hover:bg-[#0a0a0a] hover:text-white"
                >
                  <Plus size={12} strokeWidth={2.5} />
                </button>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}

export function ResultCard({
  title,
  meta,
  score,
  body,
}: {
  title: string;
  meta: string;
  score: number;
  body: string;
}) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, ease }}
      className="rounded-2xl border-2 border-[#0a0a0a] bg-white p-5 shadow-[4px_4px_0_#0a0a0a]"
    >
      <div className="mb-2 flex items-start justify-between gap-3">
        <h3 className="font-[family-name:var(--font-display)] text-lg font-bold tracking-tight">
          {title}
        </h3>
        <span className="shrink-0 rounded-full bg-[#0a0a0a] px-2.5 py-1 text-xs font-bold text-white">
          {score}%
        </span>
      </div>
      <p className="text-xs font-medium text-black/40">{meta}</p>
      <p className="mt-3 text-sm leading-relaxed text-black/60">{body}</p>
    </motion.div>
  );
}
