class CrawlStorage:
    def normalize_payload(self, payload: dict) -> dict:
        return {
            "source": payload.get("source", "crawler"),
            "source_url": payload.get("source_url"),
            "raw_text": payload.get("raw_text", ""),
            "metadata": payload.get("metadata", {}),
        }
