import { loadStatus } from "./api.js";
import { renderChart } from "./chart.js";
import { startChat } from "./chat.js";
import { renderModels } from "./models.js";
import { renderSummary } from "./summary.js";

async function start() {
  const data = await loadStatus();
  renderSummary(data);
  renderChart(data);
  await renderModels();
  startChat();
}

start();
