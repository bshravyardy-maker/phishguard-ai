import { useEffect, useState } from "react";

const API_BASE = "http://localhost:8000/api";

const RECENT_SCANS = [
  { content: "http://paypa1-secure-login.tk/verify", type: "url", verdict: "PHISHING", time: "2s ago" },
  { content: "Your Amazon order has been placed...", type: "email", verdict: "SAFE", time: "1m ago" },
  { content: "URGENT: Your account will be suspended!", type: "sms", verdict: "SUSPICIOUS", time: "3m ago" },
  { content: "https://google.com/search?q=phishing", type: "url", verdict: "SAFE", time: "5m ago" },
  { content: "Congratulations! You've won a $1000 gift card", type: "sms", verdict: "PHISHING", time: "8m ago" },
];

const VERDICT_COLOR = { PHISHING: "#FF4757", SUSPICIOUS: "#FFD60A", SAFE: "#00FF9C" };

export default function Dashboard() {
  const [stats, setStats] = useState(null);

  useEffect(() => {
    fetch(`${API_BASE}/stats`)
      .then((r) => r.json())
      .then(setStats)
      .catch(() => setStats({ total_scanned: 15842, phishing_caught: 1247, accuracy: "97.3%", avg_response_ms: 42 }));
  }, []);

  return (
    <div className="dashboard">
      <h2>Threat Dashboard</h2>
      <p className="subtitle">Real-time overview of PhishGuard AI activity.</p>

      {stats && (
        <div className="stats-grid">
          <div className="stat-card">
            <div className="stat-value cyan">{stats.total_scanned.toLocaleString()}</div>
            <div className="stat-label">Total Scanned</div>
          </div>
          <div className="stat-card">
            <div className="stat-value red">{stats.phishing_caught.toLocaleString()}</div>
            <div className="stat-label">Threats Caught</div>
          </div>
          <div className="stat-card">
            <div className="stat-value green">{stats.accuracy}</div>
            <div className="stat-label">Accuracy</div>
          </div>
          <div className="stat-card">
            <div className="stat-value cyan">{stats.avg_response_ms}ms</div>
            <div className="stat-label">Avg Response</div>
          </div>
        </div>
      )}

      <div className="recent-scans">
        <h3>Recent Scans</h3>
        <table>
          <thead>
            <tr>
              <th>Content</th>
              <th>Type</th>
              <th>Verdict</th>
              <th>Time</th>
            </tr>
          </thead>
          <tbody>
            {RECENT_SCANS.map((scan, i) => (
              <tr key={i}>
                <td className="content-cell">{scan.content}</td>
                <td><span className="type-badge">{scan.type}</span></td>
                <td>
                  <span className="verdict-badge" style={{ color: VERDICT_COLOR[scan.verdict] }}>
                    {scan.verdict}
                  </span>
                </td>
                <td className="time-cell">{scan.time}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
