import re


class EntityExtractor:
    HANDLE_RE = re.compile(r"(?<!\w)@[A-Za-z0-9_.-]{3,40}")
    WALLET_RE = re.compile(r"\b(?:bc1|[13])[a-zA-HJ-NP-Z0-9]{25,62}\b")

    def extract(self, text: str) -> dict:
        return {
            "handles": sorted(set(self.HANDLE_RE.findall(text))),
            "crypto_wallets": sorted(set(self.WALLET_RE.findall(text))),
        }
