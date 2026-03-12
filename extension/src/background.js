// PhishGuard AI - Background Service Worker
// Handles context menu and background scanning

chrome.runtime.onInstalled.addListener(() => {
  chrome.contextMenus.create({
    id: "phishguard-scan",
    title: "🛡️ Scan with PhishGuard AI",
    contexts: ["link", "selection"],
  });
});

chrome.contextMenus.onClicked.addListener(async (info) => {
  const content = info.linkUrl || info.selectionText;
  const type = info.linkUrl ? "url" : "sms";

  if (!content) return;

  try {
    const res = await fetch("http://localhost:8000/api/scan", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ content, type }),
    });
    const data = await res.json();

    const emoji = data.verdict === "PHISHING" ? "🚨" : data.verdict === "SUSPICIOUS" ? "⚠️" : "✅";
    chrome.notifications?.create({
      type: "basic",
      iconUrl: "icons/icon48.png",
      title: `PhishGuard AI: ${emoji} ${data.verdict}`,
      message: data.explanation.slice(0, 120),
    });
  } catch (_) {}
});
