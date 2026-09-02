"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import { Menu, X } from "lucide-react";
import { AnimatePresence, motion, useMotionValueEvent, useScroll } from "framer-motion";
import { clsx } from "clsx";

const LINKS = [
  { href: "/recommend", label: "Discover" },
  { href: "/planner", label: "Planner" },
  { href: "/compare", label: "Compare" },
  { href: "/simulator", label: "Disruption" },
  { href: "/pivot", label: "Pivot" },
  { href: "/side-hustle", label: "Side Hustles" },
  { href: "/about", label: "About" },
];

export function SiteNav() {
  const pathname = usePathname();
  const isHome = pathname === "/";
  const [open, setOpen] = useState(false);
  const [scrolled, setScrolled] = useState(!isHome);
  const { scrollY } = useScroll();

  useEffect(() => {
    setScrolled(!isHome || window.scrollY > 80);
  }, [isHome]);

  useMotionValueEvent(scrollY, "change", (y) => {
    if (!isHome) {
      setScrolled(true);
      return;
    }
    setScrolled(y > 80);
  });

  return (
    <header
      className={clsx(
        "site-nav fixed inset-x-0 top-0 z-50",
        scrolled || open ? "site-nav--solid" : "site-nav--clear"
      )}
    >
      <div className="mx-auto flex h-[64px] w-[min(1280px,calc(100%-2rem))] items-center justify-between gap-4">
        <Link
          href="/"
          className="font-[family-name:var(--font-display)] text-[0.85rem] font-bold uppercase tracking-[0.08em]"
        >
          CAREERLAB
        </Link>

        <nav className="hidden items-center gap-1 md:flex">
          {LINKS.map((l) => (
            <Link
              key={l.href}
              href={l.href}
              className={clsx(
                "site-nav__link rounded-full px-3 py-1.5 text-[0.78rem] font-medium tracking-wide",
                pathname === l.href && "site-nav__link--active"
              )}
            >
              {l.label}
            </Link>
          ))}
        </nav>

        <div className="flex items-center gap-2">
          <Link
            href="/recommend"
            className="btn-primary hidden !px-4 !py-2 !text-[0.78rem] sm:inline-flex"
          >
            Start free
          </Link>
          <button
            type="button"
            className="rounded-full border border-black/15 p-2 md:hidden"
            aria-label="Menu"
            onClick={() => setOpen((v) => !v)}
          >
            {open ? <X size={18} /> : <Menu size={18} />}
          </button>
        </div>
      </div>

      <AnimatePresence>
        {open && (
          <motion.div
            initial={{ opacity: 0, y: -8 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: -8 }}
            transition={{ duration: 0.35, ease: [0.22, 1, 0.36, 1] }}
            className="border-t border-black/10 bg-[#fafafa] md:hidden"
          >
            <div className="flex flex-col gap-1 px-4 py-4">
              {LINKS.map((l) => (
                <Link
                  key={l.href}
                  href={l.href}
                  onClick={() => setOpen(false)}
                  className="rounded-xl px-3 py-3 text-sm font-medium"
                >
                  {l.label}
                </Link>
              ))}
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </header>
  );
}
