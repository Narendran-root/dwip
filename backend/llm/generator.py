class IntelligenceGenerator:
    def summarize(self, text: str, max_chars: int = 600) -> str:
        compact = " ".join(text.split())
        if len(compact) <= max_chars:
            return compact
        return compact[: max_chars - 3].rstrip() + "..."
