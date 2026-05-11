import * as React from "react";

export function Select({
  label,
  error,
  children,
  ...props
}: React.SelectHTMLAttributes<HTMLSelectElement> & {
  label: string;
  error?: string;
  children: React.ReactNode;
}) {
  return (
    <label className="grid gap-1.5">
      <span className="text-sm font-medium text-zinc-900">{label}</span>
      <select
        {...props}
        className={`h-10 rounded-xl bg-white px-3 text-sm text-zinc-900 shadow-sm ring-1 ring-inset outline-none transition focus:ring-2 focus:ring-indigo-500/30 ${
          error ? "ring-rose-300" : "ring-zinc-200"
        } ${props.className ?? ""}`}
      >
        {children}
      </select>
      {error ? <span className="text-xs text-rose-600">{error}</span> : null}
    </label>
  );
}

