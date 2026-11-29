class LanguageDetector:
    def detect(self, text: str) -> str | None:
        try:
            from langdetect import detect

            return detect(text)
        except Exception:
            return None
