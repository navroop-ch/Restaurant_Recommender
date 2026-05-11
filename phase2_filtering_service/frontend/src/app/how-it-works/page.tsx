"use client";

import Link from "next/link";

export default function HowItWorksPage() {
  return (
    <div className="min-h-[calc(100vh-1px)] bg-zinc-50">
      <div className="mx-auto w-full max-w-4xl px-6 py-12">
        <div className="flex items-start justify-between gap-6 mb-8">
          <h1 className="text-3xl font-semibold tracking-tight text-zinc-900">
            How it works
          </h1>
          <Link
            href="/"
            className="text-sm font-medium text-zinc-700 hover:text-zinc-900"
          >
            ← Back
          </Link>
        </div>
        <ol className="mt-6 grid gap-3 text-sm text-zinc-700">
          <li className="rounded-2xl border border-zinc-200/70 bg-white p-5">
            <div className="font-semibold text-zinc-900">
              1) You share preferences
            </div>
            <div className="mt-1">
              Location, budget tier, cuisines, rating threshold, and optional
              constraints.
            </div>
          </li>
          <li className="rounded-2xl border border-zinc-200/70 bg-white p-5">
            <div className="font-semibold text-zinc-900">
              2) We shortlist candidates
            </div>
            <div className="mt-1">
              A deterministic filtering/scoring service narrows down the dataset
              to the best matches for your input.
            </div>
          </li>
          <li className="rounded-2xl border border-zinc-200/70 bg-white p-5">
            <div className="font-semibold text-zinc-900">
              3) You get readable results
            </div>
            <div className="mt-1">
              We show restaurant cards with the key facts and a transparent score
              breakdown.
            </div>
          </li>
        </ol>
      </div>
    </div>
  );
}

