from dataclasses import dataclass


@dataclass(frozen=True)
class RetrievedContext:
    source_id: str
    text: str
    score: float


class RagEngine:
    def retrieve(self, query: str) -> list[RetrievedContext]:
        return []
