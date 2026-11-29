class GraphImporter:
    def actor_payload(self, *, handle: str, attributes: dict) -> dict:
        return {
            "query": "MERGE (a:ThreatActor {handle: $handle}) SET a += $attributes RETURN a",
            "parameters": {"handle": handle, "attributes": attributes},
        }

    def intelligence_payload(self, *, item_id: str, entities: dict, classification: dict) -> dict:
        return {
            "query": """
            MERGE (i:Intelligence {id: $item_id})
            SET i.risk_score = $risk_score, i.label = $label
            WITH i
            UNWIND $handles AS handle
            MERGE (a:ThreatActor {handle: handle})
            MERGE (a)-[:MENTIONED_IN]->(i)
            WITH i
            UNWIND $wallets AS wallet
            MERGE (w:Entity {value: wallet, type: 'crypto_wallet'})
            MERGE (i)-[:MENTIONS]->(w)
            RETURN i
            """,
            "parameters": {
                "item_id": item_id,
                "risk_score": classification.get("risk_score", 0.0),
                "label": classification.get("label", "unknown"),
                "handles": entities.get("handles", []),
                "wallets": entities.get("crypto_wallets", []),
            },
        }
