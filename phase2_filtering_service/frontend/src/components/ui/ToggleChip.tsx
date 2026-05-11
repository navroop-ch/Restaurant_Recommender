import * as React from "react";

export function ToggleChip({
  label,
  checked,
  onChange,
}: {
  label: string;
  checked: boolean;
  onChange: (next: boolean) => void;
}) {
  return (
    <button
      type="button"
      onClick={() => onChange(!checked)}
      className={`inline-flex items-center rounded-full px-3 py-1.5 text-sm font-medium ring-1 ring-inset transition ${
        checked
          ? "bg-indigo-600 text-white ring-indigo-600"
          : "bg-white text-zinc-800 ring-zinc-200 hover:bg-zinc-50"
      }`}
      aria-pressed={checked}
    >
      {label}
    </button>
  );
}

