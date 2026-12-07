import { byId, formatDate, oneDecimal, setText } from "./format.js";

function scoreRow(label, value) {
  return `<tr><td>${label}</td><td>${value.toFixed(2)} mg/L</td></tr>`;
}

export function renderSummary(data) {
  setText("lead", `Ask about the ${data.river}. Every answer shows the tools the agent called.`);
  setText("caption", `Last 90 days of readings, then next week's forecast. The shaded band is the typical miss, ${oneDecimal(data.forecast.miss)} mg/L.`);
  setText("score-note", `Average miss on ${data.days_tested} days of 2026 the model never saw. Smaller is better.`);
  setText("source", `Data: U.S. Geological Survey, station ${data.station}, latest reading ${formatDate(data.last_date)}. Readings are provisional.`);
  byId("scoreboard").innerHTML = scoreRow("Same as today", data.rival) + scoreRow("Tiny neural network", data.model_miss);
}
