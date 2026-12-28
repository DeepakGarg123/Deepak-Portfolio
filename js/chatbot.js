
const API_URL = "https://deepak-portfolio-api-m9yh.onrender.com/chat";

const toggleButton = document.getElementById("chatbot-toggle");
const closeButton = document.getElementById("chatbot-close");
const chatbotWindow = document.getElementById("chatbot-window");
const sendButton = document.getElementById("chatbot-send");
const input = document.getElementById("chatbot-input");
const messages = document.getElementById("chatbot-messages");

// Open chatbot
toggleButton.addEventListener("click", () => {
    chatbotWindow.classList.toggle("chatbot-hidden");
});

// Close chatbot
closeButton.addEventListener("click", () => {
    chatbotWindow.classList.add("chatbot-hidden");
});

// Display messages safely
function addMessage(text, className) {
    const message = document.createElement("div");

    message.className = className;
    message.textContent = text;

    messages.appendChild(message);
    messages.scrollTop = messages.scrollHeight;

    return message;
}

// Send question to FastAPI
async function sendMessage() {
    const question = input.value.trim();

    if (!question || sendButton.disabled) return;

    addMessage(question, "user-message");

    input.value = "";
    sendButton.disabled = true;

    const loadingMessage = addMessage(
        "Thinking...",
        "bot-message"
    );

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        if (!response.ok) {
            throw new Error("API request failed: " + response.status);
        }

        const data = await response.json();

        loadingMessage.textContent = data.answer;

    } catch (error) {
        console.error("Chatbot error:", error);

        loadingMessage.textContent =
            "Sorry, something went wrong. Please try again.";

    } finally {
        sendButton.disabled = false;
        input.focus();
    }
}

// Send button
sendButton.addEventListener("click", sendMessage);

// Enter key
input.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        sendMessage();
    }
});
