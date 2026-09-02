"use client";

import { useEffect, useState } from "react";
import { apiGet, apiPost, type Meta } from "@/lib/api";
import { Loader2 } from "lucide-react";
import {
  Field,
  FormPanel,
  NumberStepper,
  PageHeader,
  SelectField,
} from "@/components/forms/FormKit";

type Pivot = {
  name: string;
  score: number;
  difficulty: string;
  risk_label: string;
  transferable: string[];
  salary_diff: number;
  explanation: string;
  prolog_verified: boolean;
};

export default function PivotPage() {
  const [meta, setMeta] = useState<Meta | null>(null);
  const [career, setCareer] = useState("");
  const [years, setYears] = useState(2);
  const [pivots, setPivots] = useState<Pivot[]>([]);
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
      const data = await apiPost<{ pivots: Pivot[] }>("/api/pivot", {
        current_career: career,
        years,
      });
      setPivots(data.pivots);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page-shell">
      <PageHeader
        eyebrow="Pivot"
        title="Career pivot"
        description="Find parallel tracks that reuse your skills — scored and rule-verified."
      />

      <form onSubmit={onSubmit} className="mb-10">
        <FormPanel>
          <div className="grid gap-5 md:grid-cols-3">
            <Field label="Current career">
              <SelectField
                value={career}
                onChange={setCareer}
                options={(meta?.careers ?? []).map((c) => ({ value: c, label: c }))}
              />
            </Field>
            <Field label="Years experience">
              <NumberStepper value={years} onChange={setYears} min={0} max={20} step={0.5} suffix="yrs" />
            </Field>
            <div className="flex items-end">
              <button type="submit" disabled={loading} className="btn-primary w-full shadow-[4px_4px_0_#0a0a0a]">
                {loading ? <Loader2 className="animate-spin" size={18} /> : "Find pivots"}
              </button>
            </div>
          </div>
        </FormPanel>
      </form>
      {error && <p className="mb-4 text-sm font-medium text-[#b42318]">{error}</p>}

      <div className="grid gap-4 md:grid-cols-2">
        {pivots.map((p) => (
          <div
            key={p.name}
            className="rounded-2xl border-2 border-[#0a0a0a] bg-white p-5 shadow-[4px_4px_0_#0a0a0a]"
          >
            <div className="mb-3 flex items-start justify-between gap-2">
              <h3 className="font-[family-name:var(--font-display)] text-lg font-bold tracking-tight">
                {p.name}
              </h3>
              <span className="rounded-full bg-[#0a0a0a] px-2.5 py-1 text-xs font-bold text-white">
                {p.score}
              </span>
            </div>
            <div className="mb-3 flex flex-wrap gap-2 text-[0.65rem] font-semibold uppercase tracking-[0.1em]">
              <span className="rounded-full border border-black/15 px-2.5 py-1 text-black/50">
                {p.difficulty}
              </span>
              <span className="rounded-full border border-black/15 px-2.5 py-1 text-black/50">
                {p.risk_label} risk
              </span>
              {p.prolog_verified && (
                <span className="rounded-full bg-[#0a0a0a] px-2.5 py-1 text-white">Verified</span>
              )}
            </div>
            <p
              className="mb-3 text-sm leading-relaxed text-black/60"
              dangerouslySetInnerHTML={{ __html: p.explanation }}
            />
            <p className="text-xs text-black/40">
              Transferable: {p.transferable.join(", ") || "—"} · Salary Δ $
              {p.salary_diff.toLocaleString()}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}
