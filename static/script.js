const form = document.getElementById("chat-form");
const input = document.getElementById("message-input");
const messages = document.getElementById("messages");
const loading = document.getElementById("loading");
const sendButton = document.getElementById("send-button");
const clearButton = document.getElementById("clear-chat");

function addMessage(text, sender) {
    const row = document.createElement("div");
    row.className = `message-row ${sender === "user" ? "user-row" : "assistant-row"}`;

    const bubble = document.createElement("div");
    bubble.className = `bubble ${sender === "user" ? "user-bubble" : "assistant-bubble"}`;
    bubble.textContent = text;

    row.appendChild(bubble);
    messages.appendChild(row);
    messages.scrollTop = messages.scrollHeight;
}

function showSendCelebration() {
    const previousCelebration = form.querySelector(".send-celebration");
    if (previousCelebration) {
        previousCelebration.remove();
    }

    const celebration = document.createElement("span");
    celebration.className = "send-celebration";
    celebration.setAttribute("aria-hidden", "true");

    const shield = document.createElement("img");
    shield.src = "/static/images/hersafecyber-logo.svg";
    shield.alt = "";

    const label = document.createElement("span");
    label.className = "send-celebration-label";
    label.textContent = "Her Safety";

    celebration.append(shield, label);
    form.appendChild(celebration);
    celebration.addEventListener("animationend", (event) => {
        if (event.target === celebration && event.animationName === "send-blessing") {
            celebration.remove();
        }
    });
}

function setLoading(isLoading) {
    loading.hidden = !isLoading;
    sendButton.disabled = isLoading;
    input.disabled = isLoading;
    form.classList.toggle(
        "is-engaged",
        !isLoading && (document.activeElement === input || input.value.trim().length > 0)
    );
    messages.setAttribute("aria-busy", String(isLoading));
    if (isLoading) {
        messages.scrollTop = messages.scrollHeight;
    }
}

input.addEventListener("focus", () => {
    form.classList.add("is-engaged");
});

input.addEventListener("blur", () => {
    form.classList.toggle("is-engaged", input.value.trim().length > 0);
});

input.addEventListener("input", () => {
    form.classList.toggle(
        "is-engaged",
        document.activeElement === input || input.value.trim().length > 0
    );
});

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const message = input.value.trim();
    if (!message) {
        input.focus();
        return;
    }

    showSendCelebration();
    addMessage(message, "user");
    input.value = "";
    setLoading(true);

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message })
        });

        const data = await response.json();
        if (!response.ok) {
            throw new Error(data.error || "Unable to contact the chatbot.");
        }

        addMessage(data.reply, "assistant");
    } catch (error) {
        addMessage(error.message || "An unexpected error occurred.", "assistant");
    } finally {
        setLoading(false);
        input.focus();
    }
});

clearButton.addEventListener("click", async () => {
    clearButton.disabled = true;

    try {
        const response = await fetch("/clear", {
            method: "POST"
        });
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to clear the chat.");
        }

        messages.replaceChildren();
        addMessage("Hello! I’m your AI Assistant. How can I help you today?", "assistant");
    } catch (error) {
        addMessage(error.message || "Unable to clear the chat.", "assistant");
    } finally {
        clearButton.disabled = false;
    }
});

