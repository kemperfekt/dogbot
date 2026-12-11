// WuffChat (ADR-010): one page for POST /chat. Only the session id is kept in this
// browser tab; the conversation history stays on the server (ADR-002).
"use strict";

const chat = document.getElementById("chat");
const form = document.getElementById("form");
const input = document.getElementById("message");
const send = document.getElementById("send");
const KEY = "wuffchat-session";

const ERRORS = {
  400: "Die Nachricht konnte nicht gelesen werden.",
  404: "Das Gespräch ist abgelaufen. Schreib einfach weiter, ein neues beginnt.",
  409: "Balu antwortet noch, oder das Gespräch ist lang genug. Starte sonst ein neues.",
  413: "Die Nachricht ist zu lang (höchstens 1.000 Zeichen).",
  429: "Balu braucht eine Pause. Bitte versuch es gleich noch einmal.",
  502: "Balu kann gerade nicht antworten. Bitte versuch es später noch einmal.",
};

// After the trial conversation (one per person), a note with a link to get in touch.
const TRIAL_OVER =
  "Danke fürs Ausprobieren! WuffChat ist eine kostenlose Vorschau mit einem Gespräch " +
  "pro Person. Wenn du weitermachen möchtest, melde dich gern bei mir.";
const CONTACT = "https://attentionmatters.dev/#about";

class TrialOver extends Error {}

function showTrialOver() {
  const div = document.createElement("div");
  div.className = "msg info";
  div.textContent = TRIAL_OVER + " ";
  const link = document.createElement("a");
  link.href = CONTACT;
  link.rel = "noopener";
  link.textContent = "Kontakt";
  div.appendChild(link);
  chat.appendChild(div);
  div.scrollIntoView({ behavior: "smooth", block: "end" });
  input.disabled = true;
  send.disabled = true;
}

function show(text, kind) {
  const div = document.createElement("div");
  div.className = "msg " + kind;
  div.textContent = text; // never innerHTML: answers are shown as plain text
  chat.appendChild(div);
  div.scrollIntoView({ behavior: "smooth", block: "end" });
}

async function ask(message) {
  const body = { message };
  const session = sessionStorage.getItem(KEY);
  if (session) body.session_id = session;
  const response = await fetch("/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (response.status === 404) sessionStorage.removeItem(KEY);
  if (response.status === 403) throw new TrialOver();
  if (!response.ok) throw new Error(ERRORS[response.status] || ERRORS[502]);
  const data = await response.json();
  sessionStorage.setItem(KEY, data.session_id);
  return data.answer;
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const message = input.value.trim();
  if (!message) return;
  show(message, "user");
  input.value = "";
  send.disabled = true;
  try {
    show(await ask(message), "balu");
  } catch (error) {
    if (error instanceof TrialOver) return showTrialOver();
    show(error.message || ERRORS[502], "info");
  }
  send.disabled = false;
  input.focus();
});

input.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) form.requestSubmit();
});

document.getElementById("restart").addEventListener("click", () => {
  sessionStorage.removeItem(KEY);
  chat.replaceChildren();
  show("Neues Gespräch. Wuff!", "info");
});
