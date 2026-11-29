import re


class Tokenizer:
    def tokenize(self, text: str) -> list[str]:
        return re.findall(r"[A-Za-z0-9_@.-]+", text.lower())
