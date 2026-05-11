"use client";

import * as React from "react";
import Link from "next/link";
import { recommend } from "@/lib/api";
import type {
  BudgetTier,
  PreferenceRequest,
  RestaurantMatch,
  ShortlistResponse,
} from "@/lib/types";
import { Button } from "@/components/ui/Button";
import { Input } from "@/components/ui/Input";
import { Select } from "@/components/ui/Select";
import { ToggleChip } from "@/components/ui/ToggleChip";
import { Badge } from "@/components/ui/Badge";

type ViewState =
  | { kind: "idle" }
  | { kind: "loading"; requestId: string }
  | { kind: "error"; requestId: string; message: string }
  | { kind: "success"; requestId: string; data: ShortlistResponse };

const CUISINE_OPTIONS = [
  "North Indian",
  "South Indian",
  "Chinese",
  "Italian",
  "Cafe",
  "Fast Food",
  "Desserts",
] as const;

const EXTRA_OPTIONS = [
  "Family-friendly",
  "Pure Veg",
  "Outdoor seating",
  "Quick bites",
] as const;

function formatMoneyINR(value: number | null): string {
  if (value == null || Number.isNaN(value)) return "—";
  try {
    return new Intl.NumberFormat("en-IN", {
      style: "currency",
      currency: "INR",
      maximumFractionDigits: 0,
    }).format(value);
  } catch {
    return `₹${Math.round(value)}`;
  }
}

function getBudgetHint(tier: BudgetTier): string {
  switch (tier) {
    case "low":
      return "Typically ₹0–₹400";
    case "medium":
      return "Typically ₹400–₹900";
    case "high":
      return "Typically ₹900+";
  }
}

function validate(input: PreferenceRequest): Record<string, string> {
  const errors: Record<string, string> = {};
  if (!input.location.trim()) errors.location = "Location is required";
  if (input.minimum_rating < 0 || input.minimum_rating > 5) {
    errors.minimum_rating = "Rating must be between 0 and 5";
  }
  if (input.top_n < 1 || input.top_n > 50) {
    errors.top_n = "Top N must be between 1 and 50";
  }
  return errors;
}

function RestaurantCard({ r }: { r: RestaurantMatch }) {
  const ratingTone =
    r.rating != null && r.rating >= 4.2
      ? "success"
      : r.rating != null && r.rating < 3.5
        ? "warning"
        : "neutral";

  return (
    <div className="rounded-2xl border border-zinc-200/70 bg-white p-5">
      <div className="flex items-start justify-between gap-4">
        <div>
          <div className="text-base font-semibold text-zinc-900">
            {r.restaurant_name}
          </div>
          <div className="mt-1 text-sm text-zinc-600">
            {[r.location, r.cuisine].filter(Boolean).join(" • ") || "—"}
          </div>
        </div>
        <div className="flex flex-col items-end gap-2">
          <Badge tone={ratingTone}>
            Rating: {r.rating != null ? r.rating.toFixed(1) : "—"}
          </Badge>
          <div className="text-xs text-zinc-600">
            Cost: {formatMoneyINR(r.estimated_cost)}
          </div>
        </div>
      </div>

      <div className="mt-4 grid gap-2 rounded-xl bg-zinc-50 p-3 ring-1 ring-inset ring-zinc-200">
        <div className="flex items-center justify-between">
          <div className="text-xs font-semibold text-zinc-800">
            Shortlist score
          </div>
          <div className="text-xs font-medium text-zinc-800">
            {r.shortlist_score.toFixed(3)}
          </div>
        </div>
        <div className="text-xs text-zinc-600">
          Breakdown:{" "}
          <span className="font-mono">
            {JSON.stringify(r.score_breakdown)}
          </span>
        </div>
      </div>
    </div>
  );
}

function LoadingSkeleton() {
  return (
    <div className="grid gap-3">
      <div className="rounded-2xl border border-zinc-200/70 bg-white p-5">
        <div className="h-4 w-48 animate-pulse rounded bg-zinc-200" />
        <div className="mt-3 h-3 w-72 animate-pulse rounded bg-zinc-100" />
        <div className="mt-5 h-20 animate-pulse rounded-xl bg-zinc-100" />
      </div>
      <div className="rounded-2xl border border-zinc-200/70 bg-white p-5">
        <div className="h-4 w-56 animate-pulse rounded bg-zinc-200" />
        <div className="mt-3 h-3 w-64 animate-pulse rounded bg-zinc-100" />
        <div className="mt-5 h-20 animate-pulse rounded-xl bg-zinc-100" />
      </div>
    </div>
  );
}

export default function RecommendPage() {
  const [form, setForm] = React.useState<PreferenceRequest>({
    location: "Bengaluru / Indiranagar",
    budget: "medium",
    cuisines: ["Italian", "Cafe"],
    minimum_rating: 4.0,
    additional_preferences: [],
    top_n: 10,
  });

  const [errors, setErrors] = React.useState<Record<string, string>>({});
  const [state, setState] = React.useState<ViewState>({ kind: "idle" });

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    const nextErrors = validate(form);
    setErrors(nextErrors);
    if (Object.keys(nextErrors).length) return;

    // Show loading state with a placeholder requestId until the client creates it.
    setState({ kind: "loading", requestId: "…" });
    const res = await recommend(form);
    if (!res.ok) {
      setState({
        kind: "error",
        requestId: res.requestId,
        message: res.error.message,
      });
      return;
    }
    setState({ kind: "success", requestId: res.requestId, data: res.data });
  }

  const summary =
    state.kind === "success"
      ? `Returned ${state.data.returned_candidates} of ${state.data.total_candidates} candidates`
      : null;

  return (
    <div className="min-h-[calc(100vh-1px)] bg-zinc-50">
      <div className="mx-auto w-full max-w-6xl px-6 py-10">
        <div className="flex items-start justify-between gap-6">
          <div>
            <h1 className="text-3xl font-semibold tracking-tight text-zinc-900">
              Get recommendations
            </h1>
            <p className="mt-2 text-sm text-zinc-600">
              Fill your preferences. We’ll call the backend and show the top
              matches with a transparent score breakdown.
            </p>
            <div className="mt-3 text-xs text-zinc-500">
              Request tracing ID will appear after submit.
            </div>
          </div>
          <Link
            href="/"
            className="text-sm font-medium text-zinc-700 hover:text-zinc-900"
          >
            ← Back
          </Link>
        </div>

        <div className="mt-8 grid gap-8 lg:grid-cols-5">
          <section className="lg:col-span-2">
            <form
              onSubmit={onSubmit}
              className="rounded-3xl border border-zinc-200/70 bg-white p-6"
            >
              <div className="grid gap-5">
                <Input
                  label="Location"
                  placeholder="e.g., Bengaluru / Indiranagar"
                  value={form.location}
                  onChange={(e) =>
                    setForm((f) => ({ ...f, location: e.target.value }))
                  }
                  error={errors.location}
                />

                <Select
                  label="Budget tier"
                  value={form.budget}
                  onChange={(e) =>
                    setForm((f) => ({ ...f, budget: e.target.value as BudgetTier }))
                  }
                >
                  <option value="low">Low</option>
                  <option value="medium">Medium</option>
                  <option value="high">High</option>
                </Select>
                <div className="text-xs text-zinc-500">
                  {getBudgetHint(form.budget)}
                </div>

                <Select
                  label="Minimum rating"
                  value={String(form.minimum_rating)}
                  onChange={(e) =>
                    setForm((f) => ({
                      ...f,
                      minimum_rating: Number(e.target.value),
                    }))
                  }
                  error={errors.minimum_rating}
                >
                  {[0, 3, 3.5, 4, 4.2, 4.5].map((v) => (
                    <option key={v} value={String(v)}>
                      {v === 0 ? "Any" : `${v}+`}
                    </option>
                  ))}
                </Select>

                <div className="grid gap-2">
                  <div className="text-sm font-medium text-zinc-900">
                    Cuisines
                  </div>
                  <div className="flex flex-wrap gap-2">
                    {CUISINE_OPTIONS.map((c) => (
                      <ToggleChip
                        key={c}
                        label={c}
                        checked={form.cuisines.includes(c)}
                        onChange={(checked) =>
                          setForm((f) => ({
                            ...f,
                            cuisines: checked
                              ? Array.from(new Set([...f.cuisines, c]))
                              : f.cuisines.filter((x) => x !== c),
                          }))
                        }
                      />
                    ))}
                  </div>
                  <div className="text-xs text-zinc-500">
                    Optional. Leave empty to consider all cuisines.
                  </div>
                </div>

                <div className="grid gap-2">
                  <div className="text-sm font-medium text-zinc-900">
                    Additional preferences
                  </div>
                  <div className="flex flex-wrap gap-2">
                    {EXTRA_OPTIONS.map((x) => (
                      <ToggleChip
                        key={x}
                        label={x}
                        checked={form.additional_preferences.includes(x)}
                        onChange={(checked) =>
                          setForm((f) => ({
                            ...f,
                            additional_preferences: checked
                              ? Array.from(
                                  new Set([...f.additional_preferences, x]),
                                )
                              : f.additional_preferences.filter((p) => p !== x),
                          }))
                        }
                      />
                    ))}
                  </div>
                </div>

                <Input
                  label="Top N"
                  hint="1–50"
                  type="number"
                  min={1}
                  max={50}
                  value={String(form.top_n)}
                  onChange={(e) =>
                    setForm((f) => ({ ...f, top_n: Number(e.target.value) }))
                  }
                  error={errors.top_n}
                />

                <div className="grid gap-3 pt-2">
                  <Button type="submit">Recommend restaurants</Button>
                  <Button
                    type="button"
                    variant="secondary"
                    onClick={() => {
                      setErrors({});
                      setState({ kind: "idle" });
                    }}
                  >
                    Clear results
                  </Button>
                </div>
              </div>
            </form>
          </section>

          <section className="lg:col-span-3">
            <div className="rounded-3xl border border-zinc-200/70 bg-white p-6">
              <div className="flex items-start justify-between gap-4">
                <div>
                  <div className="text-sm font-semibold text-zinc-900">
                    Results
                  </div>
                  <div className="mt-1 text-sm text-zinc-600">
                    {summary ?? "Submit preferences to see recommendations."}
                  </div>
                </div>
                <div className="text-xs text-zinc-500">
                  Request ID:{" "}
                  <span className="font-mono">
                    {state.kind === "idle" ? "—" : state.requestId}
                  </span>
                </div>
              </div>

              <div className="mt-5">
                {state.kind === "loading" ? (
                  <>
                    <div className="mb-3 text-sm text-zinc-600">
                      Ranking the best options for you…
                    </div>
                    <LoadingSkeleton />
                  </>
                ) : null}

                {state.kind === "error" ? (
                  <div className="rounded-2xl border border-rose-200 bg-rose-50 p-4 text-sm text-rose-900">
                    <div className="font-semibold">Something went wrong</div>
                    <div className="mt-1 whitespace-pre-wrap">
                      {state.message}
                    </div>
                    <div className="mt-3">
                      <Button
                        onClick={async () => {
                          setState({ kind: "loading", requestId: "…" });
                          const res = await recommend(form);
                          if (!res.ok) {
                            setState({
                              kind: "error",
                              requestId: res.requestId,
                              message: res.error.message,
                            });
                            return;
                          }
                          setState({
                            kind: "success",
                            requestId: res.requestId,
                            data: res.data,
                          });
                        }}
                      >
                        Retry
                      </Button>
                    </div>
                  </div>
                ) : null}

                {state.kind === "success" && state.data.results.length === 0 ? (
                  <div className="rounded-2xl border border-zinc-200/70 bg-zinc-50 p-4 text-sm text-zinc-700">
                    No results found. Try broadening filters (lower minimum
                    rating, remove cuisine constraints, or change budget tier).
                  </div>
                ) : null}

                {state.kind === "success" && state.data.results.length > 0 ? (
                  <div className="grid gap-3">
                    <div className="flex flex-wrap items-center justify-between gap-3">
                      <div className="text-xs text-zinc-500">
                        Tip: add a consolidated backend later and set{" "}
                        <span className="font-mono">
                          NEXT_PUBLIC_RECOMMEND_PATH=/recommendations
                        </span>
                        .
                      </div>
                    </div>
                    {state.data.results.map((r) => (
                      <RestaurantCard key={r.restaurant_name} r={r} />
                    ))}
                  </div>
                ) : null}
              </div>
            </div>
          </section>
        </div>
      </div>
    </div>
  );
}

