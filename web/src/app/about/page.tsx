import Link from "next/link";
import { ArrowRight } from "lucide-react";

export default function AboutPage() {
  return (
    <div>
      <section className="border-b border-[var(--line)] bg-white px-5 py-24">
        <div className="mx-auto max-w-3xl">
          <p className="mb-3 text-[0.7rem] font-semibold uppercase tracking-[0.18em] text-black/45">About</p>
          <h1 className="mb-5 font-[family-name:var(--font-display)] text-[clamp(2.2rem,4.5vw,3.4rem)] font-bold leading-tight tracking-tight">
            Career paths as systems — constraints, dependencies, search.
          </h1>
          <p className="text-lg leading-relaxed text-[var(--ink-soft)]">
            CAREERLAB combines a curated role knowledge base with symbolic reasoning, constraint scheduling, and evolutionary path search so plans stay coherent.
          </p>
        </div>
      </section>

      <section className="page-shell grid gap-4 md:grid-cols-3">
        {[
          ["Prolog rules", "Requirements and pivot options live in a rule base."],
          ["CSP solver", "Places skills into quarters without breaking prerequisites."],
          ["Genetic optimizer", "Evolves Ideal, Fast, and Core roadmap variants."],
        ].map(([t, d]) => (
          <div key={t} className="form-card">
            <h3 className="mb-2 font-[family-name:var(--font-display)] text-lg font-bold">{t}</h3>
            <p className="text-sm text-[var(--muted)]">{d}</p>
          </div>
        ))}
      </section>

      <div className="pb-16 text-center">
        <Link href="/recommend" className="btn-primary">
          Try discovery <ArrowRight size={16} />
        </Link>
      </div>
    </div>
  );
}
