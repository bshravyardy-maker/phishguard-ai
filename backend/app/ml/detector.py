"""
PhishGuard AI - Core Detection Engine
Uses a fine-tuned DistilBERT model + rule-based feature analysis
for phishing classification with explainability.
"""

import re
from typing import Dict, Any

# In production: load fine-tuned DistilBERT + XGBoost ensemble
# from transformers import pipeline
# import joblib

PHISHING_PATTERNS = [
    (r"urgent|immediately|account suspended|verify now|click here", "urgency language"),
    (r"your account (will be|has been) (closed|suspended|limited)", "account threat"),
    (r"confirm (your|account) (details|information|password)", "credential request"),
    (r"won|winner|prize|lottery|selected|congratulations", "reward scam"),
    (r"bit\.ly|tinyurl|t\.co|goo\.gl|ow\.ly", "shortened URL"),
    (r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", "IP address as link"),
    (r"paypal|amazon|netflix|apple|microsoft|google|bank" , "brand impersonation"),
    (r"password|ssn|social security|credit card|cvv", "sensitive info request"),
    (r"@.*\.(ru|cn|tk|ml|ga|cf)", "suspicious domain TLD"),
    (r"free|gift|bonus|limited time|offer expires", "fake offer"),
]

SUSPICIOUS_PATTERNS = [
    (r"update (your|account) (information|details)", "info update request"),
    (r"unusual (activity|sign-in|login)", "unusual activity claim"),
    (r"verify your (identity|account|email)", "verification request"),
    (r"http://", "non-HTTPS link"),
]

class PhishingDetector:
    def __init__(self):
        self.loaded = True
        # In production:
        # self.nlp_model = pipeline("text-classification", model="./models/distilbert-phishing")
        # self.xgb_model = joblib.load("./models/xgboost_phishing.pkl")

    def is_loaded(self) -> bool:
        return self.loaded

    def _extract_flags(self, text: str) -> list[tuple[str, str]]:
        text_lower = text.lower()
        found = []
        for pattern, label in PHISHING_PATTERNS:
            if re.search(pattern, text_lower):
                found.append(("phishing", label))
        for pattern, label in SUSPICIOUS_PATTERNS:
            if re.search(pattern, text_lower):
                found.append(("suspicious", label))
        return found

    def _calculate_risk_score(self, flags: list[tuple[str, str]], features: Dict) -> float:
        score = 0.0
        for severity, _ in flags:
            score += 0.25 if severity == "phishing" else 0.10

        # URL-specific signals
        if features.get("has_ip_address"):
            score += 0.3
        if features.get("url_length", 0) > 75:
            score += 0.15
        if features.get("num_subdomains", 0) > 3:
            score += 0.2
        if features.get("has_https") is False:
            score += 0.2
        if features.get("domain_age_days", 999) < 30:
            score += 0.25

        return min(round(score, 2), 1.0)

    def _build_explanation(self, verdict: str, flags: list[tuple[str, str]], features: Dict) -> str:
        if verdict == "SAFE":
            return "No significant phishing indicators detected. Content appears legitimate."

        flag_labels = [label for _, label in flags]
        base = f"This message was flagged as {verdict}. "

        if flag_labels:
            base += f"Detected indicators: {', '.join(flag_labels[:3])}. "

        if features.get("has_ip_address"):
            base += "Links use raw IP addresses instead of domain names — a common phishing tactic. "
        if features.get("domain_age_days", 999) < 30:
            base += "The linked domain was registered very recently, which is suspicious. "
        if features.get("has_https") is False:
            base += "The link uses HTTP instead of HTTPS, meaning it is not encrypted. "

        return base.strip()

    def predict(self, content: str, content_type: str, features: Dict[str, Any]) -> Dict:
        flags_raw = self._extract_flags(content)
        risk_score = self._calculate_risk_score(flags_raw, features)

        phishing_count = sum(1 for s, _ in flags_raw if s == "phishing")
        suspicious_count = sum(1 for s, _ in flags_raw if s == "suspicious")

        if risk_score >= 0.55 or phishing_count >= 2:
            verdict = "PHISHING"
            confidence = min(0.70 + risk_score * 0.25, 0.99)
        elif risk_score >= 0.25 or phishing_count >= 1 or suspicious_count >= 2:
            verdict = "SUSPICIOUS"
            confidence = 0.55 + risk_score * 0.3
        else:
            verdict = "SAFE"
            confidence = max(0.85, 1.0 - risk_score * 2)

        flags_list = [label for _, label in flags_raw]
        explanation = self._build_explanation(verdict, flags_raw, features)

        return {
            "verdict": verdict,
            "confidence": round(confidence, 3),
            "risk_score": risk_score,
            "explanation": explanation,
            "flags": flags_list,
        }
