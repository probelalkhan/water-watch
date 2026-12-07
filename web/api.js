async function getJson(url) {
  const response = await fetch(url);
  return response.json();
}

export function loadStatus() {
  return getJson("/api/status");
}

export async function loadModels() {
  return (await getJson("/api/models")).models;
}

export async function askQuestion(question, model) {
  const response = await fetch("/api/ask", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question, model }),
  });
  return response.json();
}
