
// static/js/main.js

document.addEventListener("DOMContentLoaded", function () {
    console.log("CAREERLAB-AI Initialized");

    // Chat Widget Logic
    const chatInput = document.getElementById("chat-input");
    const chatBody = document.getElementById("chat-body");
    const chatSendBtn = document.getElementById("chat-send");
    const chatToggleBtn = document.getElementById("chat-toggle");
    const chatContainer = document.getElementById("chat-widget-container");

    // Global Context (Updated by Template potentially, or scraped from DOM)
    let chatContext = {};

    // Try to scrape Planner context if available
    // Updated selectors to match new Hero/Card UI
    const careerHeader = document.querySelector("h1.display-5.fw-bold"); // Hero H1 or similar
    if (careerHeader) {
        chatContext.last_career = careerHeader.innerText.trim();
    } else {
        // Fallback to card header if Hero is missing
        const cardHeader = document.querySelector(".card-header.bg-primary");
        if (cardHeader) chatContext.last_career = cardHeader.innerText.replace("Configuration", "").trim();
    }

    // Score badge usually in Result Panel
    const scoreBadge = document.querySelector(".display-1.fw-bold.text-primary");
    if (scoreBadge) {
        chatContext.last_score = parseInt(scoreBadge.innerText.replace('%', ''));
    }

    if (chatToggleBtn) {
        chatToggleBtn.addEventListener("click", () => {
            chatContainer.classList.toggle("d-none");
            if (!chatContainer.classList.contains("d-none")) {
                chatInput.focus();
            }
        });
    }

    if (chatSendBtn && chatInput) {
        chatSendBtn.addEventListener("click", sendMessage);
        chatInput.addEventListener("keypress", (e) => {
            if (e.key === "Enter") sendMessage();
        });
    }

    function sendMessage() {
        const text = chatInput.value.trim();
        if (!text) return;

        appendMessage("You", text, "text-end");
        chatInput.value = "";

        // Show typing indicator
        const typingId = "typing-" + Date.now();
        appendMessage("AI", "...", "text-start", typingId);

        fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                message: text,
                context: chatContext
            })
        })
            .then(r => r.json())
            .then(data => {
                removeMessage(typingId);
                // Simple markdown-ish to HTML
                let formatted = data.response.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
                formatted = formatted.replace(/\n/g, '<br>');
                appendMessage("AI Assistant", formatted, "text-start");
            })
            .catch(err => {
                removeMessage(typingId);
                appendMessage("System", "Error connecting to AI Reasoning Engine.", "text-danger");
            });
    }

    function appendMessage(sender, text, alignClass, id = null) {
        const msgDiv = document.createElement("div");
        msgDiv.className = `mb-3 ${alignClass}`;
        if (id) msgDiv.id = id;

        const bubbleColor = sender === 'You' ? 'bg-primary text-white shadow-sm' : 'bg-light border text-dark';
        const float = sender === 'You' ? 'float-end' : 'float-start';

        msgDiv.innerHTML = `
            <div class="d-inline-block p-2 px-3 rounded-3 ${bubbleColor}" style="max-width: 85%; text-align: left;">
                ${text}
            </div>
            <div class="clearfix"></div>
            <small class="text-muted d-block mt-1" style="font-size: 0.65rem; ${sender === 'You' ? 'text-align: right;' : ''}">${sender} • Just now</small>
        `;
        chatBody.appendChild(msgDiv);
        chatBody.scrollTop = chatBody.scrollHeight;
    }

    function removeMessage(id) {
        const el = document.getElementById(id);
        if (el) el.remove();
    }
});

// Global UI Helpers
function updateInput(name, delta, min = null, max = null, badgeId = null) {
    const inputs = document.getElementsByName(name);
    if (!inputs.length) return;
    const input = inputs[0];

    let val = parseFloat(input.value) || 0;
    const step = input.step ? parseFloat(input.step) : 1;

    val += delta * step;

    // Float precision fix
    val = Math.round(val * 100) / 100;

    if (min !== null && val < min) val = min;
    if (max !== null && val > max) val = max;

    input.value = val;

    if (badgeId) {
        const badge = document.getElementById(badgeId);
        if (badge) badge.innerText = val;
    }
}
