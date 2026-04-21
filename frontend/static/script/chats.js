const appShell = document.querySelector(".app-shell");
const menuButton = document.getElementById("menuButton");
const sidebarScrim = document.getElementById("sidebarScrim");
const themeToggle = document.getElementById("themeToggle");
const pageData = document.body.dataset;
const protocol = window.location.protocol === "https:" ? "wss:" : "ws:";
const socket = new WebSocket(`${protocol}//${window.location.host}/ws`);
const username = JSON.parse(pageData.username || '""');
const initialMessages = JSON.parse(pageData.messages || "[]");
const themeStorageKey = "college-chat-theme";
const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

function closeMenu() {
    appShell.classList.remove("menu-open");
}

function openMenu() {
    appShell.classList.add("menu-open");
}

function applyTheme(theme) {
    document.documentElement.dataset.theme = theme;
    localStorage.setItem(themeStorageKey, theme);
    themeToggle.textContent = theme === "dark" ? "Light" : "Dark";
}

function swapTheme(theme) {
    if (!prefersReducedMotion.matches && document.startViewTransition) {
        document.startViewTransition(() => {
            applyTheme(theme);
        });
        return;
    }

    applyTheme(theme);
}

const savedTheme = localStorage.getItem(themeStorageKey);
const preferredTheme = window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
applyTheme(savedTheme || preferredTheme);

themeToggle.addEventListener("click", () => {
    const currentTheme = document.documentElement.dataset.theme === "dark" ? "dark" : "light";
    swapTheme(currentTheme === "dark" ? "light" : "dark");
});

menuButton.addEventListener("click", () => {
    if (appShell.classList.contains("menu-open")) {
        closeMenu();
        return;
    }
    openMenu();
});

sidebarScrim.addEventListener("click", closeMenu);

window.addEventListener("resize", () => {
    if (window.innerWidth > 700) {
        closeMenu();
    }
});

socket.onmessage = (event) => {
    const payload = JSON.parse(event.data);

    if (payload.type === "history") {
        renderHistory(payload.messages || initialMessages);
        return;
    }

    if (payload.type === "message" && payload.message) {
        addMessage(payload.message);
    }
};

socket.onopen = () => {
    renderHistory(initialMessages);
};

function renderHistory(messages) {
    const messagesDiv = document.getElementById("messages");
    messagesDiv.innerHTML = "";
    messages.forEach(addMessage);
}

function addMessage(msg) {
    const messagesDiv = document.getElementById("messages");

    const div = document.createElement("div");
    div.className = "message " + (msg.user === username ? "me" : "other");

    const meta = document.createElement("div");
    meta.className = "meta";
    meta.innerText = `${msg.user} • ${msg.time}`;

    const text = document.createElement("div");
    text.innerText = msg.text;

    div.appendChild(meta);
    div.appendChild(text);
    messagesDiv.appendChild(div);

    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

function sendMessage() {
    const input = document.getElementById("messageInput");
    const text = input.value.trim();
    if (!text) return;

    const msg = {
        user: username,
        text,
        time: new Date().toLocaleTimeString()
    };

    socket.send(JSON.stringify(msg));
    input.value = "";
    closeMenu();
}

document.getElementById("messageInput").addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
        e.preventDefault();
        sendMessage();
    }
});
