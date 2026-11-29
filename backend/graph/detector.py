class RelationshipDetector:
    def detect(self, entities: dict) -> list[dict]:
        handles = entities.get("handles", [])
        wallets = entities.get("crypto_wallets", [])
        return [{"from": handle, "to": wallet, "type": "MENTIONS_WALLET"} for handle in handles for wallet in wallets]
