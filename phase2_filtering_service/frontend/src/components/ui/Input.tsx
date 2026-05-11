import * as React from "react";

export function Input({
  label,
  hint,
  error,
  ...props
}: React.InputHTMLAttributes<HTMLInputElement> & {
  label: string;
  hint?: string;
  error?: string;
}) {
  return (
    <label className="grid gap-1.5">
      <div className="flex items-baseline justify-between gap-3">
        <span className="text-sm font-medium text-zinc-900">{label}</span>
        {hint ? <span className="text-xs text-zinc-500">{hint}</span> : null}
      </div>
      <input
        {...props}
        className={`h-10 rounded-xl bg-white px-3 text-sm text-zinc-900 shadow-sm ring-1 ring-inset outline-none transition focus:ring-2 focus:ring-indigo-500/30 ${
          error ? "ring-rose-300" : "ring-zinc-200"
        } ${props.className ?? ""}`}
      />
      {error ? <span className="text-xs text-rose-600">{error}</span> : null}
    </label>
  );
}

