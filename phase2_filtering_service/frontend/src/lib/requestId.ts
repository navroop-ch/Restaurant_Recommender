export function createRequestId(): string {
  // Human-debuggable, not security-sensitive (used for tracing across logs).
  const now = Date.now().toString(36);
  const rand = Math.random().toString(36).slice(2, 10);
  return `req_${now}_${rand}`;
}

