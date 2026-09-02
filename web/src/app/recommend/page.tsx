"use client";

import { useEffect, useState } from "react";
import { apiGet, apiPost, type Meta } from "@/lib/api";
import { Loader2 } from "lucide-react";
import {
  EmptyState,
  Field,
  FormPanel,
  NumberStepper,
  PageHeader,
  ResultCard,
  SegmentedControl,
  SkillPicker,
} from "@/components/forms/FormKit";

type Tracks = Record<
  string,
  Array<{
    name: string;
    score: number;
    salary: number;
    time: number;
    category: string;
    reason: string;
    prob: number;
  }>
>;

export default function RecommendPage() {
  const [meta, setMeta] = useState<Meta | null>(null);
  const [skills, setSkills] = useState<Record<string, number>>({});
  const [time, setTime] = useState(2);
  const [finance, setFinance] = useState("Medium");
  const [tracks, setTracks] = useState<Tracks | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    apiGet<Meta>("/api/meta").then(setMeta).catch((e) => setError(e.message));
  }, []);

  function toggleSkill(name: string) {
    setSkills((prev) => {
      const next = { ...prev };
      if (next[name]) delete next[name];
      else next[name] = 5;
      return next;
    });
  }

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    setError("");
    try {
      const data = await apiPost<{ tracks: Tracks }>("/api/recommend", {
        user_skills: skills,
        time,
        finance,
      });
      setTracks(data.tracks);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Request failed");
    } finally {
      setLoading(false);
    }
  }

  const count = Object.keys(skills).length;

  return (
    <div className="page-shell">
      <PageHeader
        eyebrow="Discover"
        title="Career discovery"
        description="Rank roles into Immediate, Stretch, and Safe tracks from your skills and constraints."
      />

      <div className="grid gap-10 lg:grid-cols-[380px_1fr] lg:gap-12">
        <form onSubmit={onSubmit} className="h-fit lg:sticky lg:top-24">
          <FormPanel className="space-y-5">
            <Field label="Max years" hint="How long you can invest">
              <NumberStepper value={time} onChange={setTime} min={0.5} max={8} step={0.5} suffix="yrs" />
            </Field>

            <Field label="Salary floor">
              <SegmentedControl
                value={finance}
                onChange={setFinance}
                options={[
                  { value: "Medium", label: "Medium", hint: "$60k+" },
                  { value: "High", label: "High", hint: "$100k+" },
                ]}
              />
            </Field>

            <Field label="Skills" hint={`${count} selected`}>
              <SkillPicker
                skills={meta?.skills ?? []}
                selected={skills}
                onToggle={toggleSkill}
                loading={!meta && !error}
              />
            </Field>

            {error && <p className="text-sm font-medium text-[#b42318]">{error}</p>}

            <button type="submit" disabled={loading} className="btn-primary w-full shadow-[4px_4px_0_#0a0a0a]">
              {loading ? <Loader2 className="animate-spin" size={18} /> : "Discover careers"}
            </button>
          </FormPanel>
        </form>

        <div className="space-y-10">
          {!tracks && (
            <EmptyState>Select skills and run discovery to see ranked tracks.</EmptyState>
          )}
          {tracks &&
            Object.entries(tracks).map(([bucket, items]) => (
              <div key={bucket}>
                <div className="mb-4 flex items-baseline justify-between gap-3 border-b border-black/15 pb-3">
                  <h2 className="font-[family-name:var(--font-display)] text-2xl font-black tracking-tight">
                    {bucket}
                  </h2>
                  <span className="text-[0.7rem] font-semibold uppercase tracking-[0.14em] text-black/40">
                    {items.length} roles
                  </span>
                </div>
                <div className="grid gap-4 sm:grid-cols-2">
                  {items.map((c) => (
                    <ResultCard
                      key={c.name}
                      title={c.name}
                      score={c.score}
                      meta={`${c.category} · $${c.salary.toLocaleString()} · ${c.time} yrs`}
                      body={c.reason}
                    />
                  ))}
                </div>
              </div>
            ))}
        </div>
      </div>
    </div>
  );
}
