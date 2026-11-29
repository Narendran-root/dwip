from app.schemas.actor import ThreatActorCreate
from app.services.graph_service import GraphService


class _FakeClient:
    def execute_write(self, query: str, parameters: dict) -> list[dict]:
        assert "ThreatActor" in query
        assert parameters["handle"] == "darkvendor"
        return []

    def close(self) -> None:
        pass


def test_actor_projection_persists_when_neo4j_write_succeeds(monkeypatch) -> None:
    monkeypatch.setattr("app.services.graph_service.Neo4jClient", lambda: _FakeClient())
    actor = ThreatActorCreate(handle="darkvendor", actor_type="vendor", confidence_score=0.8)

    import asyncio

    result = asyncio.run(GraphService().build_actor_projection(actor))

    assert result["persisted"] is True
    assert result["nodes"][0]["id"] == "darkvendor"
