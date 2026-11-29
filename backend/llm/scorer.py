THREAT_KEYWORDS = {
    "critical": ("exploit", "ransomware", "credential dump", "weapon", "attack", "leak"),
    "financial": ("wallet", "money mule", "launder", "bank", "carding", "cashout"),
    "violence": ("terror", "trafficking", "kidnap", "weapon", "target"),
}


class ThreatScorer:
    def score(self, text: str) -> float:
        normalized = text.lower()
        score = 0.0
        for weight, keywords in ((35.0, THREAT_KEYWORDS["critical"]), (25.0, THREAT_KEYWORDS["financial"]), (25.0, THREAT_KEYWORDS["violence"])):
            score += sum(weight for keyword in keywords if keyword in normalized)
        return min(score, 100.0)
