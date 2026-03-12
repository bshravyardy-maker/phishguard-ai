const API_BASE = "http://localhost:8000/api";
const VERDICT_STYLES = {
  PHISHING: { color: "#FF4757", bg: "#1a0a0a", emoji: "🚨" },
  SUSPICIOUS: { color: "#FFD60A", bg: "#1a1a0a", emoji: "⚠️" },
  SAFE: { color: "#00FF9C", bg: "#0a1a0f", emoji: "✅" },
};

async function scanContent(content, type) {
  const res = await fetch(`${API_BASE}/scan`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ content, type }),
  });
  return res.json();
}

function showResult(data) {
  const resultEl = document.getElementById("result");
  const cfg = VERDICT_STYLES[data.verdict];
  resultEl.style.display = "block";
  resultEl.style.borderColor = cfg.color;
  resultEl.style.background = cfg.bg;
  resultEl.innerHTML = `
    <div class="verdict" style="color:${cfg.color}">${cfg.emoji} ${data.verdict}</div>
    <div class="explanation">${data.explanation}</div>
    ${data.flags.length > 0 ? `
      <div class="flags">
        ${data.flags.map(f => `<span class="flag">${f}</span>`).join("")}
      </div>` : ""}
    <div style="margin-top:8px; font-size:0.7rem; color:#475569;">
      Confidence: ${(data.confidence * 100).toFixed(1)}% · ${data.scan_time_ms}ms
    </div>
  `;
}

function showError(msg) {
  const resultEl = document.getElementById("result");
  resultEl.style.display = "block";
  resultEl.style.borderColor = "#FF4757";
  resultEl.style.background = "#1a0a0a";
  resultEl.innerHTML = `<div style="color:#FF4757; font-size:0.85rem;">${msg}</div>`;
}

// Load current tab URL
chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
  const url = tabs[0]?.url || "";
  document.getElementById("currentUrl").textContent = url || "Unknown";

  document.getElementById("scanBtn").addEventListener("click", async () => {
    const btn = document.getElementById("scanBtn");
    btn.disabled = true;
    btn.textContent = "Scanning...";
    try {
      const result = await scanContent(url, "url");
      showResult(result);
    } catch (e) {
      showError("Cannot connect to PhishGuard API. Make sure the backend is running.");
    }
    btn.disabled = false;
    btn.textContent = "🔍 Scan This Page";
  });
});

// Custom input scan
document.getElementById("customScanBtn").addEventListener("click", async () => {
  const input = document.getElementById("customInput").value.trim();
  if (!input) return;
  const type = input.startsWith("http") ? "url" : input.includes("@") ? "email" : "sms";
  try {
    const result = await scanContent(input, type);
    showResult(result);
  } catch (e) {
    showError("Cannot connect to PhishGuard API.");
  }
});
