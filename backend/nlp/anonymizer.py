import re


class Anonymizer:
    EMAIL_RE = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE)
    PHONE_RE = re.compile(r"\+?\d[\d\s().-]{7,}\d")

    def anonymize(self, text: str) -> str:
        text = self.EMAIL_RE.sub("[email-redacted]", text)
        return self.PHONE_RE.sub("[phone-redacted]", text)
