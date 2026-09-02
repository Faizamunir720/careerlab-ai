"use client";

import { usePathname } from "next/navigation";
import { SiteFooter } from "@/components/SiteFooter";

/** Curtain footer only on the marketing home page — tool pages stay clean. */
export function ConditionalFooter() {
  const pathname = usePathname();
  if (pathname !== "/") return null;
  return <SiteFooter />;
}
