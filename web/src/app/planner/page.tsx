"use client";

import { useEffect, useState } from "react";
import { apiGet, apiPost, type Meta } from "@/lib/api";
import { Loader2 } from "lucide-react";
import {
  Field,
  FormPanel,
  NumberStepper,
  PageHeader,
  SegmentedControl,
  SelectField,
  SkillLevelGrid,
} from "@/components/forms/FormKit";

type PlannerResult = {
  career: string;
  feasibility: number;
  rationale: string;
  missing: string[];
  reasoning: string;
  tracks: Record<
    string,
    Array<{
      quarter: number;
      skills: Array<{ name: string; course: string; project: string }>;
    }>
  >;
};

export default function PlannerPage() {
  const [meta, setMeta] = useState<Meta | null>(null);
  const [career, setCareer] = useState("");
  const [time, setTime] = useState(2);
  const [pace, setPace] = useState("Balanced");
  const [skills, setSkills] = useState<Record<string, number>>({});
  const [result, setResult] = useState<PlannerResult | null>(null);
  const [activeTrack, setActiveTrack] = useState("Ideal");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    apiGet<Meta>("/api/meta")
      .then((m) => {
        setMeta(m);
        if (m.careers[0]) setCareer(m.careers[0]);
      })
      .catch((e) => setError(e.message));
  }, []);

  function setSkillLevel(name: string, level: number) {
    setSkills((prev) => {
      const next = { ...prev };
      if (level <= 0) delete next[name];
      else next[name] = level;
      return next;
    });
  }

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    setError("");
    try {
      const data = await apiPost<PlannerResult>("/api/planner", {
        career,
        user_skills: skills,
        time,
        pace,
      });
      setResult(data);
      setActiveTrack("Ideal");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Request failed");
    } finally {
      setLoading(false);
    }
  }

  const trackKeys = result ? Object.keys(result.tracks) : [];

  return (
    <div className="page-shell">
      <PageHeader
        eyebrow="Planner"
        title="Design your path"
        description="Configure constraints, rate skills, generate Ideal / Fast / Core roadmaps."
      />

      <form onSubmit={onSubmit} className="mb-10">
        <FormPanel className="space-y-6">
          <div className="grid gap-5 md:grid-cols-3">
            <Field label="Target career">
              <SelectField
                value={career}
                onChange={setCareer}
                options={(meta?.careers ?? []).map((c) => ({ value: c, label: c }))}
              />
            </Field>
            <Field label="Years available">
              <NumberStepper value={time} onChange={setTime} min={0.5} max={8} step={0.5} suffix="yrs" />
            </Field>
            <Field label="Pace">
              <SegmentedControl
                value={pace}
                onChange={setPace}
                options={[
                  { value: "Balanced", label: "Balanced" },
                  { value: "Fast", label: "Fast" },
                  { value: "Deep", label: "Deep" },
                ]}
              />
            </Field>
          </div>

          <Field label="Skill levels" hint="0–10">
            <SkillLevelGrid
              skills={meta?.skills ?? []}
              levels={skills}
              onChange={setSkillLevel}
              loading={!meta && !error}
            />
          </Field>

          {error && <p className="text-sm font-medium text-[#b42318]">{error}</p>}
          <button
            type="submit"
            disabled={loading || !career}
            className="btn-primary shadow-[4px_4px_0_#0a0a0a]"
          >
            {loading ? <Loader2 className="animate-spin" size={18} /> : "Generate roadmap"}
          </button>
        </FormPanel>
      </form>

      {result && (
        <div className="space-y-8">
          <div className="flex flex-wrap items-end justify-between gap-6 border-b border-black/15 pb-8">
            <div className="max-w-xl">
              <h2 className="font-[family-name:var(--font-display)] text-3xl font-black tracking-tight">
                {result.career}
              </h2>
              <p
                className="mt-2 text-sm leading-relaxed text-black/55"
                dangerouslySetInnerHTML={{ __html: result.reasoning }}
              />
            </div>
            <div className="text-right">
              <div className="font-[family-name:var(--font-display)] text-5xl font-black tracking-tight">
                {result.feasibility}%
              </div>
              <div className="mt-1 text-[0.7rem] font-semibold uppercase tracking-[0.14em] text-black/40">
                {result.rationale}
              </div>
            </div>
          </div>

          <div className="flex flex-wrap gap-2">
            {trackKeys.map((k) => (
              <button
                key={k}
                type="button"
                onClick={() => setActiveTrack(k)}
                className={`rounded-full border-2 px-4 py-2 text-sm font-semibold transition ${
                  activeTrack === k
                    ? "border-[#0a0a0a] bg-[#0a0a0a] text-white"
                    : "border-black/15 bg-white text-black/55 hover:border-black/40"
                }`}
              >
                {k.replace("_", " ")}
              </button>
            ))}
          </div>

          <div className="space-y-4">
            {(result.tracks[activeTrack] || []).map((q) => (
              <div
                key={q.quarter}
                className="rounded-2xl border-2 border-[#0a0a0a] bg-white p-5 shadow-[4px_4px_0_#0a0a0a]"
              >
                <h3 className="mb-4 text-[0.7rem] font-semibold uppercase tracking-[0.14em] text-black/40">
                  Quarter {q.quarter}
                </h3>
                <div className="grid gap-3 sm:grid-cols-2">
                  {q.skills.map((sk) => (
                    <div key={sk.name} className="border-t border-black/10 pt-3">
                      <div className="font-semibold">{sk.name}</div>
                      <div className="mt-0.5 text-xs text-black/40">{sk.course}</div>
                    </div>
                  ))}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
