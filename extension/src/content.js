/**
 * PhishGuard AI - Content Script
 * Scans all links on the current page and highlights suspicious ones.
 */

const API_BASE = "http://localhost:8000/api";
const SUSPICIOUS_PATTERNS = [
  /bit\.ly|tinyurl|goo\.gl/i,
  /\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}/,
  /@.*\.(ru|cn|tk|ml|ga|cf)/i,
  /paypa1|arnazon|microsofit|g00gle/i,
];

function isSuspiciousUrl(url) {
  return SUSPICIOUS_PATTERNS.some((p) => p.test(url));
}

function highlightLink(el, verdict) {
  const color = verdict === "PHISHING" ? "#FF4757" : "#FFD60A";
  el.style.outline = `2px solid ${color}`;
  el.style.borderRadius = "3px";
  el.title = `⚠️ PhishGuard AI: ${verdict} detected`;
}

// Quick local check (no API call needed for obvious ones)
document.querySelectorAll("a[href]").forEach((link) => {
  const href = link.href;
  if (isSuspiciousUrl(href)) {
    highlightLink(link, "SUSPICIOUS");
  }
});

// Listen for messages from popup
chrome.runtime.onMessage.addListener((msg) => {
  if (msg.action === "highlight_threats") {
    document.querySelectorAll("a[href]").forEach(async (link) => {
      try {
        const res = await fetch(`${API_BASE}/scan`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ content: link.href, type: "url" }),
        });
        const data = await res.json();
        if (data.verdict !== "SAFE") {
          highlightLink(link, data.verdict);
        }
      } catch (_) {}
    });
  }
});
