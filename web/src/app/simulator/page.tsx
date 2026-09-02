"use client";

import { useEffect, useState } from "react";
import { apiGet, apiPost, type Meta } from "@/lib/api";
import { Loader2 } from "lucide-react";
import {
  EmptyState,
  Field,
  FormPanel,
  PageHeader,
  SelectField,
} from "@/components/forms/FormKit";

const EVENTS = [
  ["Failed_Subject", "Failed subject"],
  ["Health_Break", "Health break"],
  ["Burnout", "Burnout"],
  ["Part_Time_Job", "Part-time job"],
  ["Budget_Cut", "Budget cut"],
  ["Hiring_Freeze", "Hiring freeze"],
  ["Automation_Risk", "Automation risk"],
];

type SimResult = {
  event: string;
  message: string;
  risk_label: string;
  before: { feasibility: number; timeline: string };
  after: { feasibility: number; timeline: string };
  actions: string[];
};

export default function SimulatorPage() {
  const [meta, setMeta] = useState<Meta | null>(null);
  const [career, setCareer] = useState("");
  const [event, setEvent] = useState("Burnout");
  const [result, setResult] = useState<SimResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    apiGet<Meta>("/api/meta")
      .then((m) => {
        setMeta(m);
        setCareer(m.careers[0] || "");
      })
      .catch((e) => setError(e.message));
  }, []);

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    setError("");
    try {
      const data = await apiPost<SimResult>("/api/simulator", { career, event });
      setResult(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page-shell">
      <PageHeader
        eyebrow="Disruption"
        title="Simulator"
        description="Stress-test a career path against setbacks and market shocks."
      />

      <div className="grid gap-10 lg:grid-cols-[360px_1fr]">
        <form onSubmit={onSubmit} className="h-fit lg:sticky lg:top-24">
          <FormPanel className="space-y-5">
            <Field label="Career">
              <SelectField
                value={career}
                onChange={setCareer}
                options={(meta?.careers ?? []).map((c) => ({ value: c, label: c }))}
              />
            </Field>
            <Field label="Event">
              <SelectField
                value={event}
                onChange={setEvent}
                options={EVENTS.map(([v, l]) => ({ value: v, label: l }))}
              />
            </Field>
            {error && <p className="text-sm font-medium text-[#b42318]">{error}</p>}
            <button type="submit" disabled={loading} className="btn-primary w-full shadow-[4px_4px_0_#0a0a0a]">
              {loading ? <Loader2 className="animate-spin" size={18} /> : "Simulate"}
            </button>
          </FormPanel>
        </form>

        {!result ? (
          <EmptyState>Pick a career and disruption event to see feasibility shifts.</EmptyState>
        ) : (
          <div className="space-y-6 rounded-[1.35rem] border-2 border-[#0a0a0a] bg-white p-6 shadow-[6px_6px_0_#0a0a0a] md:p-8">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="font-[family-name:var(--font-display)] text-2xl font-black tracking-tight">
                {result.event}
              </h2>
              <span className="rounded-full border-2 border-[#0a0a0a] px-3 py-1 text-xs font-bold">
                {result.risk_label} risk
              </span>
            </div>
            <p className="text-black/60">{result.message}</p>
            <div className="grid gap-3 sm:grid-cols-2">
              <div className="rounded-2xl border border-black/10 bg-[#f0eee8] p-5">
                <div className="text-[0.7rem] font-semibold uppercase tracking-[0.14em] text-black/40">
                  Before
                </div>
                <div className="mt-1 font-[family-name:var(--font-display)] text-3xl font-black">
                  {result.before.feasibility}%
                </div>
                <div className="mt-1 text-sm text-black/45">{result.before.timeline}</div>
              </div>
              <div className="rounded-2xl border-2 border-[#0a0a0a] bg-[#0a0a0a] p-5 text-white">
                <div className="text-[0.7rem] font-semibold uppercase tracking-[0.14em] text-white/45">
                  After
                </div>
                <div className="mt-1 font-[family-name:var(--font-display)] text-3xl font-black">
                  {result.after.feasibility}%
                </div>
                <div className="mt-1 text-sm text-white/45">{result.after.timeline}</div>
              </div>
            </div>
            <ul className="space-y-2 border-t border-black/10 pt-4">
              {result.actions.map((a) => (
                <li key={a} className="text-sm text-black/60">
                  · {a}
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </div>
  );
}
