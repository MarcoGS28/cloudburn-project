// Cliente HTTP ligero hacia Amazon API Gateway (HTTP API).
const API_BASE_URL = (
  import.meta.env.VITE_API_URL ||
  "https://cb7qzjwkbj.execute-api.us-east-2.amazonaws.com"
).replace(/\/$/, "");

async function requestJson(path, options = {}) {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
    ...options,
  });

  const data = await response.json().catch(() => ({}));
  if (!response.ok) {
    throw new Error(data.error || `Error HTTP ${response.status}`);
  }
  return data;
}

export function fetchScenarios(mode = "daily") {
  return requestJson(`/scenarios?mode=${encodeURIComponent(mode)}`);
}

export function submitRun(payload) {
  return requestJson("/runs", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function fetchLeaderboard(limit = 10) {
  return requestJson(`/leaderboard?limit=${limit}`);
}

export function fetchStats() {
  return requestJson("/stats");
}

export function requestPostMortem(payload) {
  return requestJson("/postmortem", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}
