import { THEMES, applyTheme, getThemeForPromptCount, shouldRotateTheme } from "./theme-system.js";

const STORAGE_KEY = "trtt.diamond-king-chat-board.v1";
const $ = (selector) => document.querySelector(selector);
const elements = {
  list: $("#conversation-list"),
  search: $("#conversation-search"),
  newChat: $("#new-chat"),
  title: $("#active-title"),
  welcome: $("#welcome"),
  messages: $("#messages"),
  composer: $("#composer"),
  input: $("#message-input"),
  status: $("#status"),
  themeLabel: $("#theme-label"),
  exportButton: $("#export-data"),
  deleteButton: $("#delete-chat")
};

function makeId() {
  return globalThis.crypto?.randomUUID?.() ?? `chat-${Date.now()}-${Math.random().toString(16).slice(2)}`;
}

function createConversation() {
  return { id: makeId(), title: "New conversation", createdAt: new Date().toISOString(), updatedAt: new Date().toISOString(), messages: [] };
}

function loadState() {
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "null");
    if (saved && saved.version === 1 && Array.isArray(saved.conversations)) {
      const conversations = saved.conversations.filter((item) => item && typeof item.id === "string" && Array.isArray(item.messages));
      if (conversations.length) return { version: 1, promptCount: Number.isSafeInteger(saved.promptCount) ? saved.promptCount : 0, activeId: conversations.some((item) => item.id === saved.activeId) ? saved.activeId : conversations[0].id, conversations };
    }
  } catch {
    // Invalid or unavailable local storage falls back to a clean in-memory workspace.
  }
  const first = createConversation();
  return { version: 1, promptCount: 0, activeId: first.id, conversations: [first] };
}

let state = loadState();

function activeConversation() {
  return state.conversations.find((item) => item.id === state.activeId) ?? state.conversations[0];
}

function persist() {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    return true;
  } catch {
    elements.status.textContent = "Browser storage is unavailable or full. Export your conversations before leaving this page.";
    return false;
  }
}

function renderMessages() {
  const conversation = activeConversation();
  elements.messages.replaceChildren();
  elements.welcome.hidden = conversation.messages.length > 0;
  for (const message of conversation.messages) {
    const article = document.createElement("article");
    article.className = `message ${message.role === "user" ? "user" : "assistant"}`;
    const avatar = document.createElement("div");
    avatar.className = "message-avatar";
    avatar.setAttribute("aria-hidden", "true");
    avatar.textContent = message.role === "user" ? "Y" : "◇";
    const body = document.createElement("div");
    body.className = "message-body";
    const meta = document.createElement("div");
    meta.className = "message-meta";
    const author = document.createElement("span");
    author.textContent = message.role === "user" ? "YOU" : "DIAMOND KING";
    const time = document.createElement("time");
    time.dateTime = message.createdAt;
    time.textContent = new Date(message.createdAt).toLocaleString();
    const text = document.createElement("div");
    text.className = "message-text";
    text.textContent = message.content;
    meta.append(author, time);
    body.append(meta, text);
    article.append(avatar, body);
    elements.messages.append(article);
  }
  if (conversation.messages.some((item) => item.role === "user")) {
    const note = document.createElement("p");
    note.className = "system-note";
    note.textContent = "Your message is saved locally. An AI provider is not connected in this foundation build, so no generated answer is being simulated.";
    elements.messages.append(note);
  }
  elements.messages.scrollTop = elements.messages.scrollHeight;
}

function renderList() {
  const query = elements.search.value.trim().toLowerCase();
  elements.list.replaceChildren();
  const conversations = [...state.conversations].sort((a, b) => b.updatedAt.localeCompare(a.updatedAt));
  for (const conversation of conversations.filter((item) => item.title.toLowerCase().includes(query) || item.messages.some((message) => message.content.toLowerCase().includes(query)))) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "conversation-item";
    button.textContent = conversation.title;
    button.setAttribute("aria-current", String(conversation.id === state.activeId));
    button.addEventListener("click", () => {
      state.activeId = conversation.id;
      persist();
      render();
    });
    elements.list.append(button);
  }
}

function renderTheme() {
  const theme = getThemeForPromptCount(state.promptCount);
  applyTheme(document.documentElement, theme);
  elements.themeLabel.textContent = theme.name;
  document.querySelector('meta[name="theme-color"]')?.setAttribute("content", theme.canvas);
}

function render() {
  const conversation = activeConversation();
  elements.title.textContent = conversation.title;
  renderList();
  renderMessages();
  renderTheme();
}

function startConversation() {
  const conversation = createConversation();
  state.conversations.push(conversation);
  state.activeId = conversation.id;
  persist();
  render();
  elements.input.focus();
}

function sendMessage(content) {
  const clean = content.trim();
  if (!clean) return;
  const conversation = activeConversation();
  const now = new Date().toISOString();
  conversation.messages.push({ id: makeId(), role: "user", content: clean, createdAt: now });
  if (conversation.title === "New conversation") conversation.title = clean.length > 42 ? `${clean.slice(0, 39)}…` : clean;
  conversation.updatedAt = now;
  state.promptCount += 1;
  const rotated = shouldRotateTheme(state.promptCount);
  persist();
  render();
  elements.status.textContent = rotated
    ? `Prompt ${state.promptCount}: theme changed to ${getThemeForPromptCount(state.promptCount).name}. This theme asset is versioned in the GitHub repository; this browser does not write to GitHub.`
    : "Message saved on this device. AI provider and cloud sync are not connected yet.";
}

elements.newChat.addEventListener("click", startConversation);
elements.search.addEventListener("input", renderList);
elements.composer.addEventListener("submit", (event) => {
  event.preventDefault();
  sendMessage(elements.input.value);
  elements.input.value = "";
  elements.input.style.height = "auto";
});
elements.input.addEventListener("keydown", (event) => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    elements.composer.requestSubmit();
  }
});
elements.input.addEventListener("input", () => {
  elements.input.style.height = "auto";
  elements.input.style.height = `${Math.min(elements.input.scrollHeight, 180)}px`;
});
elements.deleteButton.addEventListener("click", () => {
  const conversation = activeConversation();
  if (!conversation || !globalThis.confirm("Delete this conversation from this browser?")) return;
  state.conversations = state.conversations.filter((item) => item.id !== conversation.id);
  if (!state.conversations.length) state.conversations.push(createConversation());
  state.activeId = state.conversations[0].id;
  persist();
  render();
  elements.status.textContent = "Conversation deleted from this browser.";
});
elements.exportButton.addEventListener("click", () => {
  const blob = new Blob([JSON.stringify({ exportedAt: new Date().toISOString(), ...state }, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "diamond-king-chat-board-export.json";
  link.click();
  URL.revokeObjectURL(url);
  elements.status.textContent = "Conversation export prepared. Keep the downloaded file private.";
});

render();
