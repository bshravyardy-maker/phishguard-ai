"""
Email feature extractor for PhishGuard AI.
Parses raw email text and extracts NLP + structural features.
"""

import re
from typing import Dict, Any


def parse_email(raw_email: str) -> Dict[str, Any]:
    features = {}
    text = raw_email.lower()

    # Basic stats
    features["char_count"] = len(raw_email)
    features["word_count"] = len(raw_email.split())
    features["exclamation_count"] = raw_email.count("!")
    features["question_count"] = raw_email.count("?")
    features["caps_ratio"] = sum(1 for c in raw_email if c.isupper()) / max(len(raw_email), 1)

    # Extract URLs from email body
    urls = re.findall(r'https?://\S+|www\.\S+', raw_email)
    features["url_count"] = len(urls)
    features["urls"] = urls[:5]  # cap at 5
    features["has_http_url"] = any(u.startswith("http://") for u in urls)

    # Sender / header signals (from raw text)
    features["has_reply_to_mismatch"] = "reply-to" in text and "from" in text

    # Urgency / manipulation signals
    urgency_words = ["urgent", "immediately", "asap", "right away", "act now",
                     "expires", "limited time", "24 hours", "48 hours", "warning"]
    features["urgency_signals"] = [w for w in urgency_words if w in text]

    # Credential harvesting signals
    cred_words = ["password", "username", "login", "sign in", "verify", "confirm",
                  "social security", "credit card", "cvv", "bank account"]
    features["credential_signals"] = [w for w in cred_words if w in text]

    # Brand impersonation
    brands = ["paypal", "amazon", "apple", "microsoft", "google", "netflix",
              "facebook", "instagram", "whatsapp", "bank", "irs", "fedex", "dhl"]
    features["impersonated_brands"] = [b for b in brands if b in text]

    # Greeting type (generic = suspicious)
    features["generic_greeting"] = bool(
        re.search(r"dear (customer|user|account holder|member|valued)", text)
    )

    # Threat language
    features["has_threats"] = bool(
        re.search(r"(account|access).*(suspend|terminat|block|clos)", text)
    )

    return features
