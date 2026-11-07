const chatForm = document.getElementById("chatForm");
const userInput = document.getElementById("userInput");
const sendButton = document.getElementById("sendButton");
const chatMessages = document.getElementById("chatMessages");
const diagramImage = document.getElementById("diagramImage");
const placeholder = document.getElementById("placeholder");
const spinner = document.getElementById("spinner");
const themeButtons = document.querySelectorAll(".theme-button");

/* ---------- Переключение темы ---------- */
function applyTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);

    themeButtons.forEach((btn) => {
        btn.classList.toggle("active", btn.dataset.themeValue === theme);
    });

    localStorage.setItem("theme", theme);
}

themeButtons.forEach((btn) => {
    btn.addEventListener("click", () => applyTheme(btn.dataset.themeValue));
});

/* Восстанавливаем тему при загрузке */
const savedTheme = localStorage.getItem("theme");
if (savedTheme === "dark" || savedTheme === "light") {
    applyTheme(savedTheme);
}

/* ---------- Чат ---------- */
function addMessage(text, role) {
    const wrapper = document.createElement("div");
    wrapper.className = `message ${
        role === "user" ? "user-message" : role === "error" ? "error-message" : "bot-message"
    }`;

    const bubble = document.createElement("div");
    bubble.className = "message-bubble";
    bubble.textContent = text;

    wrapper.appendChild(bubble);
    chatMessages.appendChild(wrapper);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function showLoading() {
    placeholder.classList.add("hidden");
    diagramImage.classList.add("hidden");
    spinner.classList.remove("hidden");
    sendButton.disabled = true;
    userInput.disabled = true;
}

function showImage(blob) {
    spinner.classList.add("hidden");
    diagramImage.classList.remove("hidden");
    diagramImage.src = URL.createObjectURL(blob);
    sendButton.disabled = false;
    userInput.disabled = false;
}

function showError() {
    spinner.classList.add("hidden");
    placeholder.classList.remove("hidden");
    sendButton.disabled = false;
    userInput.disabled = false;
}

chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const text = userInput.value.trim();
    if (!text) return;

    addMessage(text, "user");
    userInput.value = "";
    showLoading();

    try {
        const response = await fetch("/generate", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ description: text }),
        });

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        const blob = await response.blob();
        showImage(blob);
        addMessage("Готово! Диаграмма обновлена слева.", "bot");
    } catch (error) {
        console.error(error);
        showError();
        addMessage("Не удалось сгенерировать диаграмму. Попробуйте ещё раз.", "error");
    }
});