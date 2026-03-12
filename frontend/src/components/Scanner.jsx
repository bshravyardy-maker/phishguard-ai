import { useState } from "react";

const API_BASE = "http://localhost:8000/api";

const VERDICT_CONFIG = {
  PHISHING: { color: "#FF4757", emoji: "🚨", bg: "#1a0a0a" },
  SUSPICIOUS: { color: "#FFD60A", emoji: "⚠️", bg: "#1a1a0a" },
  SAFE: { color: "#00FF9C", emoji: "✅", bg: "#0a1a0f" },
};

export default function Scanner() {
  const [content, setContent] = useState("");
  const [type, setType] = useState("url");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const scan = async () => {
    if (!content.trim()) return;
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const res = await fetch(`${API_BASE}/scan`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ content, type }),
      });
      const data = await res.json();
      setResult(data);
    } catch (e) {
      setError("Could not connect to PhishGuard API. Is the backend running?");
    }
    setLoading(false);
  };

  const cfg = result ? VERDICT_CONFIG[result.verdict] : null;

  return (
    <div className="scanner">
      <h2>Scan for Phishing</h2>
      <p className="subtitle">Paste a URL, email, or SMS message below to analyze it instantly.</p>

      <div className="type-toggle">
        {["url", "email", "sms"].map((t) => (
          <button key={t} className={type === t ? "active" : ""} onClick={() => setType(t)}>
            {t === "url" ? "🔗 URL" : t === "email" ? "📧 Email" : "💬 SMS"}
          </button>
        ))}
      </div>

      <textarea
        className="input-box"
        rows={type === "url" ? 2 : 6}
        placeholder={
          type === "url" ? "Paste a suspicious URL here..." :
          type === "email" ? "Paste the full email content here..." :
          "Paste the SMS message here..."
        }
        value={content}
        onChange={(e) => setContent(e.target.value)}
      />

      <button className="scan-btn" onClick={scan} disabled={loading || !content.trim()}>
        {loading ? "Scanning..." : "🔍 Scan Now"}
      </button>

      {error && <div className="error-box">{error}</div>}

      {result && (
        <div className="result-card" style={{ background: cfg.bg, borderColor: cfg.color }}>
          <div className="verdict" style={{ color: cfg.color }}>
            {cfg.emoji} {result.verdict}
          </div>

          <div className="metrics">
            <div className="metric">
              <span className="metric-label">Confidence</span>
              <span className="metric-value" style={{ color: cfg.color }}>
                {(result.confidence * 100).toFixed(1)}%
              </span>
            </div>
            <div className="metric">
              <span className="metric-label">Risk Score</span>
              <span className="metric-value" style={{ color: cfg.color }}>
                {(result.risk_score * 100).toFixed(0)}/100
              </span>
            </div>
            <div className="metric">
              <span className="metric-label">Scan Time</span>
              <span className="metric-value">{result.scan_time_ms}ms</span>
            </div>
          </div>

          <div className="explanation">
            <h4>🧠 Why this verdict?</h4>
            <p>{result.explanation}</p>
          </div>

          {result.flags.length > 0 && (
            <div className="flags">
              <h4>🚩 Flags Detected</h4>
              <div className="flag-list">
                {result.flags.map((flag, i) => (
                  <span key={i} className="flag-tag">{flag}</span>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
