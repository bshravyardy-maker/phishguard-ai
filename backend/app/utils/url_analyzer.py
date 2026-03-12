"""
URL feature extractor for PhishGuard AI.
Extracts structural, lexical, and metadata features from URLs.
"""

import re
from urllib.parse import urlparse
from typing import Dict, Any


def analyze_url(url: str) -> Dict[str, Any]:
    features = {}

    try:
        parsed = urlparse(url if url.startswith("http") else "http://" + url)

        features["has_https"] = url.startswith("https://")
        features["url_length"] = len(url)
        features["domain"] = parsed.netloc
        features["path_length"] = len(parsed.path)
        features["has_ip_address"] = bool(re.match(r"\d{1,3}(\.\d{1,3}){3}", parsed.netloc))
        features["num_subdomains"] = parsed.netloc.count(".") - 1
        features["has_at_symbol"] = "@" in url
        features["has_double_slash"] = "//" in parsed.path
        features["num_hyphens"] = parsed.netloc.count("-")
        features["num_digits_in_domain"] = sum(c.isdigit() for c in parsed.netloc)
        features["has_port"] = ":" in parsed.netloc.split("/")[0]
        features["suspicious_tld"] = parsed.netloc.endswith((".ru", ".cn", ".tk", ".ml", ".ga", ".cf"))
        features["url_entropy"] = _calculate_entropy(url)

        # Keyword signals
        suspicious_keywords = ["login", "signin", "verify", "secure", "account", "update", "confirm", "bank"]
        features["suspicious_keywords"] = [kw for kw in suspicious_keywords if kw in url.lower()]

        # Shortened URL detection
        shorteners = ["bit.ly", "tinyurl", "t.co", "goo.gl", "ow.ly", "is.gd", "buff.ly"]
        features["is_shortened"] = any(s in url for s in shorteners)

        # Mock domain age (in production: use WHOIS lookup)
        features["domain_age_days"] = _mock_domain_age(parsed.netloc)

    except Exception as e:
        features["parse_error"] = str(e)

    return features


def _calculate_entropy(text: str) -> float:
    import math
    if not text:
        return 0.0
    freq = {}
    for c in text:
        freq[c] = freq.get(c, 0) + 1
    length = len(text)
    return round(-sum((f / length) * math.log2(f / length) for f in freq.values()), 3)


def _mock_domain_age(domain: str) -> int:
    """
    Mock domain age lookup.
    In production, use python-whois: whois.whois(domain).creation_date
    """
    known_old = ["google.com", "facebook.com", "amazon.com", "microsoft.com",
                 "apple.com", "netflix.com", "paypal.com", "twitter.com"]
    if any(d in domain for d in known_old):
        return 5000  # Very old, trusted
    return 15  # Unknown = treat as new/suspicious for demo
