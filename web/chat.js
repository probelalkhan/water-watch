import { askQuestion } from "./api.js";
import { byId } from "./format.js";

const STARTER_QUESTION = "What will the oxygen be next week?";

function addDiv(parent, className, html = "") {
  const element = document.createElement("div");
  element.className = className;
  element.innerHTML = html;
  parent.appendChild(element);
  return element;
}

function addUserMessage(question) {
  addDiv(byId("thread"), "user-message").textContent = question;
}

function addAssistantMessage() {
  const message = addDiv(byId("thread"), "assistant-message",
    `<div class="avatar">W</div>
     <div class="assistant-body"><div class="tool-calls"></div><div class="answer"></div></div>`);
  return {
    message,
    calls: message.querySelector(".tool-calls"),
    answer: message.querySelector(".answer"),
  };
}

function addToolCall(container, [name, result]) {
  addDiv(container, "tool-call",
    `<div class="tool-name">${name}</div><div class="tool-result">returned ${result}</div>`);
}

function failure(error) {
  return { text: String(error), calls: [] };
}

async function ask(question) {
  byId("starters").innerHTML = "";
  addUserMessage(question);
  const reply = addAssistantMessage();
  reply.answer.textContent = "Thinking...";
  const answer = await askQuestion(question, byId("model").value).catch(failure);
  answer.calls.forEach((call) => addToolCall(reply.calls, call));
  reply.answer.textContent = answer.text;
  reply.message.scrollIntoView({ behavior: "smooth", block: "end" });
}

function submitTyped(event) {
  event.preventDefault();
  const input = byId("question");
  const question = input.value.trim();
  input.value = "";
  if (question) ask(question);
}

export function startChat() {
  byId("starters").innerHTML = `<button type="button">${STARTER_QUESTION}</button>`;
  byId("starters").addEventListener("click", () => ask(STARTER_QUESTION));
  byId("composer").addEventListener("submit", submitTyped);
}
