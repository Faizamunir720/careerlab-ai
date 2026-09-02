import Link from "next/link";

/** Curtain-reveal footer — sits under the main panel and unveils on final scroll. */
export function SiteFooter() {
  return (
    <footer className="curtain-footer sticky bottom-0 z-0 flex min-h-[min(72vh,640px)] flex-col justify-end bg-[#0b4fff] text-white">
      <div className="mx-auto grid w-[min(1100px,calc(100%-2rem))] flex-1 content-center gap-12 py-16 md:grid-cols-[1.4fr_1fr_1fr_1fr]">
        <div>
          <div className="mb-4 font-[family-name:var(--font-display)] text-[clamp(2rem,5vw,3.5rem)] font-black leading-[0.95] tracking-[-0.05em]">
            CAREER
            <br />
            LAB
          </div>
          <p className="max-w-xs text-sm leading-relaxed text-white/70">
            Constraint-aware career planning. Skill gaps sequenced into roadmaps you can follow.
          </p>
        </div>
        <div>
          <div className="mb-3 text-[0.7rem] font-semibold uppercase tracking-[0.14em] text-white/45">
            Product
          </div>
          <ul className="space-y-2 text-sm text-white/85">
            <li>
              <Link className="transition hover:text-white" href="/recommend">
                Discover
              </Link>
            </li>
            <li>
              <Link className="transition hover:text-white" href="/planner">
                Planner
              </Link>
            </li>
            <li>
              <Link className="transition hover:text-white" href="/simulator">
                Disruption
              </Link>
            </li>
            <li>
              <Link className="transition hover:text-white" href="/side-hustle">
                Side Hustles
              </Link>
            </li>
          </ul>
        </div>
        <div>
          <div className="mb-3 text-[0.7rem] font-semibold uppercase tracking-[0.14em] text-white/45">
            Explore
          </div>
          <ul className="space-y-2 text-sm text-white/85">
            <li>
              <Link className="transition hover:text-white" href="/compare">
                Compare
              </Link>
            </li>
            <li>
              <Link className="transition hover:text-white" href="/pivot">
                Pivot
              </Link>
            </li>
            <li>
              <Link className="transition hover:text-white" href="/about">
                About
              </Link>
            </li>
          </ul>
        </div>
        <div>
          <div className="mb-3 text-[0.7rem] font-semibold uppercase tracking-[0.14em] text-white/45">
            Contact
          </div>
          <ul className="space-y-2 text-sm text-white/85">
            <li>
              <Link className="transition hover:text-white" href="/contact">
                Support
              </Link>
            </li>
            <li>
              <Link className="btn-on-dark mt-4 !bg-white !text-[#0b4fff]" href="/recommend">
                Start free
              </Link>
            </li>
          </ul>
        </div>
      </div>
      <div className="mx-auto flex w-[min(1100px,calc(100%-2rem))] flex-wrap justify-between gap-2 border-t border-white/15 py-5 text-xs text-white/50">
        <span>© 2026 CAREERLAB</span>
        <span>Engineered paths</span>
      </div>
    </footer>
  );
}
