"use client";

import { useEffect, useState } from "react";
import { apiGet, apiPost } from "@/lib/api";
import { Loader2 } from "lucide-react";
import {
  EmptyState,
  Field,
  FormPanel,
  PageHeader,
  SegmentedControl,
  SelectField,
  SkillPicker,
} from "@/components/forms/FormKit";

type Hustle = {
  hustle_id: string;
  name: string;
  category: string;
  description: string;
  feasibility_score: number;
  rationale: string;
  potential_income: { min: number; max: number };
  difficulty: string;
};

export default function SideHustlePage() {
  const [allSkills, setAllSkills] = useState<string[]>([]);
  const [skills, setSkills] = useState<Record<string, number>>({});
  const [budget, setBudget] = useState("free");
  const [lifestyle, setLifestyle] = useState("one_hour_daily");
  const [goal, setGoal] = useState("quick_cash");
  const [results, setResults] = useState<Hustle[]>([]);
  const [suggestions, setSuggestions] = useState<string[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    apiGet<{ skills: string[] }>("/api/side-hustle/skills")
      .then((d) => setAllSkills(d.skills || []))
      .catch((e) => setError(e.message));
  }, []);

  function toggleSkill(name: string) {
    setSkills((prev) => {
      const next = { ...prev };
      if (next[name]) delete next[name];
      else next[name] = 1;
      return next;
    });
  }

  async function find() {
    const selected = Object.keys(skills);
    if (selected.length === 0) {
      setError("Select at least one skill");
      return;
    }
    setLoading(true);
    setError("");
    try {
      const data = await apiPost<{ recommendations: Hustle[]; suggestions: string[] }>(
        "/api/side-hustle/recommendations",
        { user_skills: selected, budget, lifestyle, goal }
      );
      setResults(data.recommendations || []);
      setSuggestions(data.suggestions || []);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="page-shell">
      <PageHeader
        eyebrow="Side hustles"
        title="Side hustle matcher"
        description="Match income ideas to skills, budget, lifestyle, and goal."
      />

      <div className="grid gap-10 lg:grid-cols-[380px_1fr]">
        <div className="h-fit space-y-5 lg:sticky lg:top-24">
          <FormPanel className="space-y-5">
            <Field label="Skills" hint={`${Object.keys(skills).length} selected`}>
              <SkillPicker
                skills={allSkills}
                selected={skills}
                onToggle={toggleSkill}
                loading={allSkills.length === 0 && !error}
              />
            </Field>
            <Field label="Budget">
              <SegmentedControl
                value={budget}
                onChange={setBudget}
                options={[
                  { value: "free", label: "Free" },
                  { value: "low", label: "Low" },
                  { value: "mid", label: "Mid" },
                  { value: "high", label: "High" },
                ]}
              />
            </Field>
            <Field label="Lifestyle">
              <SelectField
                value={lifestyle}
                onChange={setLifestyle}
                options={[
                  { value: "one_hour_daily", label: "One hour daily" },
                  { value: "weekend_warrior", label: "Weekend warrior" },
                  { value: "seasonal", label: "Seasonal" },
                  { value: "passive", label: "Passive" },
                ]}
              />
            </Field>
            <Field label="Goal">
              <SelectField
                value={goal}
                onChange={setGoal}
                options={[
                  { value: "quick_cash", label: "Quick cash" },
                  { value: "skill_building", label: "Skill building" },
                  { value: "high_dividend", label: "High dividend" },
                  { value: "portfolio_builder", label: "Portfolio builder" },
                ]}
              />
            </Field>
            {error && <p className="text-sm font-medium text-[#b42318]">{error}</p>}
            <button
              type="button"
              onClick={find}
              disabled={loading}
              className="btn-primary w-full shadow-[4px_4px_0_#0a0a0a]"
            >
              {loading ? <Loader2 className="animate-spin" size={18} /> : "Analyze"}
            </button>
          </FormPanel>
        </div>

        <div>
          {suggestions.length > 0 && (
            <div className="mb-6 rounded-2xl border-2 border-dashed border-black/20 bg-white p-5">
              <h4 className="mb-3 text-[0.7rem] font-semibold uppercase tracking-[0.14em] text-black/40">
                Related skills
              </h4>
              <div className="flex flex-wrap gap-2">
                {suggestions.map((s) => (
                  <button
                    key={s}
                    type="button"
                    onClick={() =>
                      toggleSkill(s.toLowerCase().replace(/ /g, "_"))
                    }
                    className="rounded-full border-2 border-[#0a0a0a] px-3 py-1 text-xs font-semibold hover:bg-[#0a0a0a] hover:text-white"
                  >
                    + {s}
                  </button>
                ))}
              </div>
            </div>
          )}

          {results.length === 0 ? (
            <EmptyState>Select skills and analyze to see matched hustles.</EmptyState>
          ) : (
            <div className="grid gap-4 sm:grid-cols-2">
              {results.map((h) => (
                <div
                  key={h.hustle_id}
                  className="rounded-2xl border-2 border-[#0a0a0a] bg-white p-5 shadow-[4px_4px_0_#0a0a0a]"
                >
                  <div className="mb-2 flex justify-between gap-2">
                    <div>
                      <h3 className="font-[family-name:var(--font-display)] font-bold tracking-tight">
                        {h.name}
                      </h3>
                      <span className="text-xs text-black/40">{h.category}</span>
                    </div>
                    <div className="flex h-10 w-10 items-center justify-center rounded-full bg-[#0a0a0a] text-xs font-bold text-white">
                      {Math.round(h.feasibility_score)}%
                    </div>
                  </div>
                  <p className="mb-2 text-sm text-black/55">{h.description}</p>
                  <p className="mb-3 text-sm font-medium">{h.rationale}</p>
                  <div className="flex justify-between border-t border-black/10 pt-3 text-xs text-black/40">
                    <span>
                      ${h.potential_income.min}–${h.potential_income.max}/mo
                    </span>
                    <span>{h.difficulty}</span>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
