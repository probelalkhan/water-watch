export function byId(id) {
  return document.getElementById(id);
}

export function setText(id, text) {
  byId(id).textContent = text;
}

export function oneDecimal(value) {
  return value.toFixed(1);
}

export function formatDate(iso) {
  const date = new Date(iso + "T00:00:00");
  return date.toLocaleDateString("en-GB", { day: "numeric", month: "short" });
}
