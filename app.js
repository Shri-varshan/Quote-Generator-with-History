const fetchQuoteButton = document.getElementById("fetchQuoteButton");
const statusMessage = document.getElementById("statusMessage");
const currentQuote = document.getElementById("currentQuote");
const historyList = document.getElementById("historyList");

async function loadHistory() {
    try {
        const response = await fetch("/api/history");
        if (!response.ok) {
            throw new Error("Unable to load history.");
        }

        const history = await response.json();
        renderHistory(history);
    } catch (error) {
        statusMessage.textContent = error.message;
    }
}

function renderHistory(history) {
    if (history.length === 0) {
        historyList.innerHTML = "<p class=\"empty-state\">No history yet. Fetch a quote to start.</p>";
        return;
    }

    historyList.innerHTML = history
        .map((entry) => `
            <article class="history-card">
                <p class="quote-content">“${escapeHtml(entry.content)}”</p>
                <p class="quote-author">— ${escapeHtml(entry.author)}</p>
            </article>
        `)
        .join("");
}

function renderCurrentQuote(quote) {
    currentQuote.innerHTML = `
        <p class="quote-content">“${escapeHtml(quote.content)}”</p>
        <p class="quote-author">— ${escapeHtml(quote.author)}</p>
    `;
}

function escapeHtml(value) {
    const div = document.createElement("div");
    div.textContent = value;
    return div.innerHTML;
}

async function fetchQuote() {
    fetchQuoteButton.disabled = true;
    statusMessage.textContent = "Fetching quote...";

    try {
        const response = await fetch("/api/quote");
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Failed to fetch quote.");
        }

        renderCurrentQuote(result);
        await loadHistory();
        statusMessage.textContent = "Quote loaded.";
    } catch (error) {
        statusMessage.textContent = error.message;
    } finally {
        fetchQuoteButton.disabled = false;
    }
}

fetchQuoteButton.addEventListener("click", fetchQuote);
window.addEventListener("load", loadHistory);
