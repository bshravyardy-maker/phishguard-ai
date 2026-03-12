import { useState } from "react";
import Scanner from "./components/Scanner";
import Dashboard from "./components/Dashboard";
import "./App.css";

export default function App() {
  const [tab, setTab] = useState("scanner");

  return (
    <div className="app">
      <header className="header">
        <div className="logo">🛡️ PhishGuard AI</div>
        <nav>
          <button className={tab === "scanner" ? "active" : ""} onClick={() => setTab("scanner")}>Scanner</button>
          <button className={tab === "dashboard" ? "active" : ""} onClick={() => setTab("dashboard")}>Dashboard</button>
        </nav>
      </header>
      <main>
        {tab === "scanner" ? <Scanner /> : <Dashboard />}
      </main>
    </div>
  );
}
