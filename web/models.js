import { loadModels } from "./api.js";
import { byId } from "./format.js";

const ADD_LINK = '<a href="models.html">Knowledge base</a>';

export async function renderModels() {
  const names = await loadModels();
  byId("model").innerHTML = names.map((name) => `<option>${name}</option>`).join("");
  byId("model-note").innerHTML = names.length ? `Need another model? ${ADD_LINK}` : `No model yet. Add one in the ${ADD_LINK}.`;
}
