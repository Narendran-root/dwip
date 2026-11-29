import hashlib


class HashEmbeddingService:
    def embed(self, text: str, dimensions: int = 64) -> list[float]:
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        values = list(digest) * ((dimensions // len(digest)) + 1)
        return [round((value / 255.0), 6) for value in values[:dimensions]]
