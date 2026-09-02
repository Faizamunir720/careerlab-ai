"use client";

import { useEffect, useState } from "react";
import { apiGet, apiPost, type Meta } from "@/lib/api";
import { Loader2 } from "lucide-react";
import { Field, FormPanel, PageHeader, SelectField } from "@/components/forms/FormKit";

type Row = {
  name: string;
  salary: string;
  stress: number;
  automation: number;
  prob: number;
  trend: string;
  learning_curve: string;
  min_years: number;
  core_skills: string[];
};

export default function ComparePage() {
  const [meta, setMeta] = useState<Meta | null>(null);
  const [c1, setC1] = useState("");
  const [c2, setC2] = useState("");
  const [c3, setC3] = useState("");
  const [rows, setRows] = useState<Row[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    apiGet<Meta>("/api/meta")
      .then((m) => {
        setMeta(m);
        setC1(m.careers[0] || "");
        setC2(m.careers[1] || "");
        setC3(m.careers[2] || "");
      })
      .catch((e) => setError(e.message));
  }, []);

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    setError("");
    try {
      const data = await apiPost<{ comparison: Row[] }>("/api/compare", {
        careers: [c1, c2, c3].filter(Boolean),
      });
      setRows(data.comparison);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed");
    } finally {
      setLoading(false);
    }
  }

  const careerOpts = [
    { value: "", label: "—" },
    ...(meta?.careers ?? []).map((c) => ({ value: c, label: c })),
  ];

  return (
    <div className="page-shell">
      <PageHeader
        eyebrow="Compare"
        title="Compare roles"
        description="Salary, stress, automation risk, and core skills side-by-side."
      />

      <form onSubmit={onSubmit} className="mb-10">
        <FormPanel>
          <div className="grid gap-5 md:grid-cols-4">
            <Field label="Role A">
              <SelectField value={c1} onChange={setC1} options={careerOpts} />
            </Field>
            <Field label="Role B">
              <SelectField value={c2} onChange={setC2} options={careerOpts} />
            </Field>
            <Field label="Role C">
              <SelectField value={c3} onChange={setC3} options={careerOpts} />
            </Field>
            <div className="flex items-end">
              <button type="submit" disabled={loading} className="btn-primary w-full shadow-[4px_4px_0_#0a0a0a]">
                {loading ? <Loader2 className="animate-spin" size={18} /> : "Compare"}
              </button>
            </div>
          </div>
        </FormPanel>
      </form>
      {error && <p className="mb-4 text-sm font-medium text-[#b42318]">{error}</p>}

      {rows.length > 0 && (
        <div className="overflow-x-auto rounded-[1.35rem] border-2 border-[#0a0a0a] bg-white shadow-[6px_6px_0_#0a0a0a]">
          <table className="w-full min-w-[640px] text-left text-sm">
            <thead className="border-b-2 border-[#0a0a0a] bg-[#f0eee8] text-[0.7rem] uppercase tracking-[0.12em] text-black/45">
              <tr>
                <th className="p-4 font-semibold">Metric</th>
                {rows.map((r) => (
                  <th
                    key={r.name}
                    className="p-4 font-[family-name:var(--font-display)] text-sm normal-case tracking-tight text-[#0a0a0a]"
                  >
                    {r.name}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {[
                ["Salary", (r: Row) => r.salary],
                ["Job probability", (r: Row) => `${Math.round(r.prob * 100)}%`],
                ["Stress", (r: Row) => `${r.stress}/10`],
                ["Automation risk", (r: Row) => `${Math.round(r.automation * 100)}%`],
                ["Trend", (r: Row) => r.trend],
                ["Learning curve", (r: Row) => r.learning_curve],
                ["Years to entry", (r: Row) => String(r.min_years)],
                ["Core skills", (r: Row) => r.core_skills.join(", ")],
              ].map(([label, fn]) => (
                <tr key={label as string} className="border-b border-black/10">
                  <td className="p-4 font-medium text-black/45">{label as string}</td>
                  {rows.map((r) => (
                    <td key={r.name} className="p-4 font-medium">
                      {(fn as (r: Row) => string)(r)}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
