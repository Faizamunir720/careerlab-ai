// static/js/main.js — CAREERLAB.AI UI + chat

document.addEventListener("DOMContentLoaded", function () {
    // Mobile nav
    const navToggle = document.getElementById("navToggle");
    const navLinks = document.getElementById("navLinks");
    if (navToggle && navLinks) {
        navToggle.addEventListener("click", () => {
            const open = navLinks.classList.toggle("is-open");
            navToggle.setAttribute("aria-expanded", open ? "true" : "false");
        });
    }

    // Vision scroll reveals
    const reveals = document.querySelectorAll(".reveal");
    if (reveals.length && "IntersectionObserver" in window) {
        const io = new IntersectionObserver(
            (entries) => {
                entries.forEach((e) => {
                    if (e.isIntersecting) e.target.classList.add("is-in");
                });
            },
            { threshold: 0.25 }
        );
        reveals.forEach((el) => io.observe(el));
    } else {
        reveals.forEach((el) => el.classList.add("is-in"));
    }

    // Interactive path list ↔ preview scenes
    const pathButtons = document.querySelectorAll("#pathList button");
    const pathScenes = document.querySelectorAll(".path-scene");
    function activateScene(name) {
        pathButtons.forEach((b) => b.classList.toggle("is-active", b.dataset.scene === name));
        pathScenes.forEach((s) => s.classList.toggle("is-active", s.dataset.scene === name));
    }
    pathButtons.forEach((btn) => {
        btn.addEventListener("mouseenter", () => activateScene(btn.dataset.scene));
        btn.addEventListener("focus", () => activateScene(btn.dataset.scene));
        btn.addEventListener("click", () => activateScene(btn.dataset.scene));
    });

    // Chat widget
    const chatInput = document.getElementById("chat-input");
    const chatBody = document.getElementById("chat-body");
    const chatSendBtn = document.getElementById("chat-send");
    const chatToggleBtn = document.getElementById("chat-toggle");
    const chatContainer = document.getElementById("chat-widget-container");

    let chatContext = {};

    const careerHeader = document.querySelector("h1.display-5.fw-bold, .page-hero h1");
    if (careerHeader) {
        chatContext.last_career = careerHeader.innerText.trim();
    } else {
        const cardHeader = document.querySelector(".card-header.bg-primary");
        if (cardHeader) chatContext.last_career = cardHeader.innerText.replace("Configuration", "").trim();
    }

    const scoreBadge = document.querySelector(".display-1.fw-bold.text-primary");
    if (scoreBadge) {
        chatContext.last_score = parseInt(scoreBadge.innerText.replace("%", ""), 10);
    }

    if (chatToggleBtn && chatContainer) {
        chatToggleBtn.addEventListener("click", () => {
            chatContainer.classList.toggle("d-none");
            if (!chatContainer.classList.contains("d-none") && chatInput) chatInput.focus();
        });
    }

    if (chatSendBtn && chatInput) {
        chatSendBtn.addEventListener("click", sendMessage);
        chatInput.addEventListener("keypress", (e) => {
            if (e.key === "Enter") sendMessage();
        });
    }

    function sendMessage() {
        if (!chatInput || !chatBody) return;
        const text = chatInput.value.trim();
        if (!text) return;

        appendMessage("You", text, "text-end");
        chatInput.value = "";

        const typingId = "typing-" + Date.now();
        appendMessage("AI", "...", "text-start", typingId);

        fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: text, context: chatContext }),
        })
            .then((r) => r.json())
            .then((data) => {
                removeMessage(typingId);
                let formatted = data.response.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>");
                formatted = formatted.replace(/\n/g, "<br>");
                appendMessage("AI Assistant", formatted, "text-start");
            })
            .catch(() => {
                removeMessage(typingId);
                appendMessage("System", "Error connecting to AI Reasoning Engine.", "text-danger");
            });
    }

    function appendMessage(sender, text, alignClass, id = null) {
        if (!chatBody) return;
        const msgDiv = document.createElement("div");
        msgDiv.className = `mb-3 ${alignClass}`;
        if (id) msgDiv.id = id;

        const bubbleColor = sender === "You" ? "bg-primary text-white shadow-sm" : "bg-light border text-dark";

        msgDiv.innerHTML = `
            <div class="d-inline-block p-2 px-3 rounded-3 ${bubbleColor}" style="max-width: 85%; text-align: left;">
                ${text}
            </div>
            <div class="clearfix"></div>
            <small class="text-muted d-block mt-1" style="font-size: 0.65rem; ${sender === "You" ? "text-align: right;" : ""}">${sender} • Just now</small>
        `;
        chatBody.appendChild(msgDiv);
        chatBody.scrollTop = chatBody.scrollHeight;
    }

    function removeMessage(id) {
        const el = document.getElementById(id);
        if (el) el.remove();
    }
});

function updateInput(name, delta, min = null, max = null, badgeId = null) {
    const inputs = document.getElementsByName(name);
    if (!inputs.length) return;
    const input = inputs[0];

    let val = parseFloat(input.value) || 0;
    const step = input.step ? parseFloat(input.step) : 1;

    val += delta * step;
    val = Math.round(val * 100) / 100;

    if (min !== null && val < min) val = min;
    if (max !== null && val > max) val = max;

    input.value = val;

    if (badgeId) {
        const badge = document.getElementById(badgeId);
        if (badge) badge.innerText = val;
    }
}
