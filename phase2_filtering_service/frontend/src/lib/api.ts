import { createRequestId } from "@/lib/requestId";
import type { PreferenceRequest, ShortlistResponse } from "@/lib/types";

export type ApiResult<T> =
  | { ok: true; data: T; requestId: string }
  | {
      ok: false;
      error: { message: string; status?: number };
      requestId: string;
    };

function getApiBaseUrl(): string {
  const base = process.env.NEXT_PUBLIC_API_BASE_URL?.trim();
  if (base) return base.replace(/\/+$/, "");
  return "http://localhost:8000";
}

function getRecommendPath(): string {
  // Phase 3.5 describes /recommendations; current backend in this repo exposes /shortlist.
  const p = process.env.NEXT_PUBLIC_RECOMMEND_PATH?.trim();
  if (p) return p.startsWith("/") ? p : `/${p}`;
  return "/shortlist";
}

export async function recommend(
  input: PreferenceRequest,
): Promise<ApiResult<ShortlistResponse>> {
  const requestId = createRequestId();

  const url = `${getApiBaseUrl()}${getRecommendPath()}`;

  try {
    const res = await fetch(url, {
      method: "POST",
      headers: {
        "content-type": "application/json",
        "x-request-id": requestId,
      },
      body: JSON.stringify(input),
    });

    if (!res.ok) {
      const text = await res.text().catch(() => "");
      return {
        ok: false,
        requestId,
        error: {
          status: res.status,
          message: text || `Request failed (${res.status})`,
        },
      };
    }

    const data = (await res.json()) as ShortlistResponse;
    return { ok: true, requestId, data };
  } catch (err) {
    return {
      ok: false,
      requestId,
      error: {
        message: err instanceof Error ? err.message : "Network error",
      },
    };
  }
}

