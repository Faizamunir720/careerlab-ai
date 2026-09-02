import type { Metadata } from "next";
import "./globals.css";
import { SiteNav } from "@/components/SiteNav";
import { ConditionalFooter } from "@/components/ConditionalFooter";
import { SmoothScroll } from "@/components/SmoothScroll";

export const metadata: Metadata = {
  title: "CAREERLAB.AI — Engineer Your Career",
  description:
    "Constraint-aware career planning with Prolog rules, CSP scheduling, and genetic path variants.",
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" className="h-full antialiased">
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
        <link
          rel="stylesheet"
          href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap"
        />
        <link
          rel="stylesheet"
          href="https://api.fontshare.com/v2/css?f[]=satoshi@400,500,600,700,900&display=swap"
        />
      </head>
      <body className="min-h-full font-[family-name:var(--font-body)]">
        <SmoothScroll>
          <SiteNav />
          <div className="curtain-panel relative z-10 min-h-screen bg-[#f0eee8]">
            <main className="min-h-[60vh]">{children}</main>
          </div>
          <ConditionalFooter />
        </SmoothScroll>
      </body>
    </html>
  );
}
