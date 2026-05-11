import Link from "next/link";
import type { ComponentProps } from "react";

function NavLink(props: ComponentProps<typeof Link>) {
  return <Link {...props} />;
}

export default function Home() {
  return (
    <div className="flex flex-1 flex-col bg-zinc-50">
      <header className="border-b border-zinc-200/70 bg-white">
        <div className="mx-auto flex w-full max-w-6xl items-center justify-between px-6 py-4">
          <div className="flex items-center gap-2">
            <div className="grid h-9 w-9 place-items-center rounded-xl bg-indigo-600 text-white font-semibold">
              AI
            </div>
            <div className="leading-tight">
              <div className="text-sm font-semibold text-zinc-900">
                Restaurant Recs
              </div>
              <div className="text-xs text-zinc-500">
                Shortlist + explainability
              </div>
            </div>
          </div>
          <NavLink
            href="/recommend"
            className="rounded-xl bg-indigo-600 px-4 py-2 text-sm font-medium text-white hover:bg-indigo-700 transition-colors"
          >
            Get recommendations
          </NavLink>
        </div>
      </header>

      <main className="mx-auto w-full max-w-6xl flex-1 px-6 py-10">
        <div className="grid gap-8 lg:grid-cols-2 lg:gap-10">
          <section className="pt-6">
            <h1 className="text-4xl font-semibold tracking-tight text-zinc-900">
              Find restaurants you’ll love
            </h1>
            <p className="mt-4 text-lg leading-8 text-zinc-600">
              Tell us your location, budget, cuisines, and rating preference. We
              shortlist the best matches and return clear reasons for each.
            </p>
            <div className="mt-6 flex flex-wrap gap-3">
              <NavLink
                href="/recommend"
                className="rounded-xl bg-indigo-600 px-5 py-3 text-sm font-medium text-white hover:bg-indigo-700 transition-colors"
              >
                Get recommendations
              </NavLink>
              <NavLink
                href="/how-it-works"
                className="rounded-xl bg-white px-5 py-3 text-sm font-medium text-zinc-900 ring-1 ring-inset ring-zinc-200 hover:bg-zinc-50 transition-colors"
              >
                How it works
              </NavLink>
            </div>

            <div className="mt-10 rounded-2xl border border-zinc-200/70 bg-white p-5">
              <div className="text-sm font-semibold text-zinc-900">
                Example results
              </div>
              <div className="mt-4 grid gap-3">
                {[
                  {
                    name: "Cafe Aurora",
                    meta: "Indiranagar • Cafe, Italian",
                    why: "Great for Italian + coffee, strong ratings, mid-range cost.",
                  },
                  {
                    name: "Trattoria Verde",
                    meta: "Koramangala • Italian",
                    why: "High rating and fits your budget for a sit-down dinner.",
                  },
                  {
                    name: "Roast & Toast",
                    meta: "Indiranagar • Cafe",
                    why: "Quick bites with a relaxed vibe; consistently well-rated.",
                  },
                ].map((r) => (
                  <div
                    key={r.name}
                    className="rounded-xl border border-zinc-200/70 p-4"
                  >
                    <div className="flex items-start justify-between gap-3">
                      <div>
                        <div className="text-sm font-semibold text-zinc-900">
                          {r.name}
                        </div>
                        <div className="text-xs text-zinc-500">{r.meta}</div>
                      </div>
                      <div className="text-xs font-medium text-zinc-700">
                        Why:
                      </div>
                    </div>
                    <div className="mt-2 text-sm text-zinc-600">{r.why}</div>
                  </div>
                ))}
              </div>
            </div>
          </section>

          <section className="rounded-3xl border border-zinc-200/70 bg-white p-6 lg:p-8">
            <div className="text-sm font-semibold text-zinc-900">
              Quick start
            </div>
            <p className="mt-2 text-sm text-zinc-600">
              Jump straight into the preference form to generate your first
              shortlist.
            </p>
            <NavLink
              href="/recommend"
              className="mt-5 inline-flex w-full items-center justify-center rounded-xl bg-indigo-600 px-4 py-3 text-sm font-medium text-white hover:bg-indigo-700 transition-colors"
            >
              Open preferences form
            </NavLink>
            <div className="mt-6 rounded-2xl bg-zinc-50 p-4 text-xs text-zinc-600 ring-1 ring-inset ring-zinc-200">
              Tip: Set <span className="font-mono">NEXT_PUBLIC_API_BASE_URL</span>{" "}
              to your backend URL (defaults to{" "}
              <span className="font-mono">http://localhost:8000</span>).
            </div>
          </section>
        </div>
      </main>
    </div>
  );
}
