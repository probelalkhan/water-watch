import { byId, formatDate, oneDecimal } from "./format.js";

const SIZE = { width: 340, height: 230, left: 24, right: 92, top: 16, bottom: 28 };
const RANGE = { low: 7, high: 14 };

function daysBetween(fromIso, toIso) {
  return Math.round((new Date(toIso) - new Date(fromIso)) / 86400000);
}

function makeScales(data) {
  const first = data.history[0].d;
  const span = daysBetween(first, data.forecast.date);
  const plotWidth = SIZE.width - SIZE.left - SIZE.right;
  const plotHeight = SIZE.height - SIZE.top - SIZE.bottom;
  return {
    x: (iso) => SIZE.left + (daysBetween(first, iso) / span) * plotWidth,
    y: (value) => SIZE.top + (1 - (value - RANGE.low) / (RANGE.high - RANGE.low)) * plotHeight,
  };
}

function axisLabels(data, scales) {
  const bottom = SIZE.height - 6;
  const ticks = [8, 12].map((tick) => `<text class="chart-axis" x="0" y="${scales.y(tick) + 4}">${tick}</text>`);
  const start = `<text class="chart-axis" x="${scales.x(data.history[0].d)}" y="${bottom}">${formatDate(data.history[0].d)}</text>`;
  const end = `<text class="chart-axis" x="${scales.x(data.forecast.date)}" y="${bottom}" text-anchor="end">${formatDate(data.forecast.date)}</text>`;
  return ticks.join("") + start + end;
}

function alertLine(data, scales) {
  const y = scales.y(data.threshold);
  const right = SIZE.width - SIZE.right;
  return `<line class="chart-threshold" x1="${SIZE.left}" x2="${right}" y1="${y}" y2="${y}"/>
    <text class="chart-axis" x="${right}" y="${y + 16}" text-anchor="end">Alert level (demo)</text>`;
}

function historyLine(data, scales) {
  const points = data.history.map((p) => `${scales.x(p.d)},${scales.y(p.v)}`).join(" ");
  return `<polyline class="chart-history" points="${points}"/>`;
}

function forecastMarks(data, scales) {
  const { forecast, latest } = data;
  const x0 = scales.x(data.last_date);
  const y0 = scales.y(latest.oxygen);
  const x1 = scales.x(forecast.date);
  const y1 = scales.y(forecast.oxygen);
  const band = `${x0},${y0} ${x1},${scales.y(forecast.oxygen + forecast.miss)} ${x1},${scales.y(forecast.oxygen - forecast.miss)}`;
  return `<polygon class="chart-band" points="${band}"/>
    <line class="chart-forecast" x1="${x0}" y1="${y0}" x2="${x1}" y2="${y1}"/>
    <circle class="chart-rival" cx="${x1}" cy="${y0}" r="4"/>
    <circle class="chart-point" cx="${x1}" cy="${y1}" r="5"/>
    <text class="chart-tag" x="${x1 + 12}" y="${y1 + 4}">Forecast ${oneDecimal(forecast.oxygen)}</text>
    <text class="chart-tag quiet" x="${x1 + 12}" y="${y0 + 4}">Same as today</text>`;
}

export function renderChart(data) {
  const scales = makeScales(data);
  byId("chart").innerHTML = `<svg viewBox="0 0 ${SIZE.width} ${SIZE.height}" role="img"
    aria-label="Dissolved oxygen for the last 90 days and the forecast for next week">
    ${alertLine(data, scales)}${axisLabels(data, scales)}${historyLine(data, scales)}${forecastMarks(data, scales)}</svg>`;
}
