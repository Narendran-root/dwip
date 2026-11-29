from app.schemas.actor import ThreatActorCreate
from graph.importer import GraphImporter
from graph.neo4j_client import Neo4jClient


class GraphService:
    async def build_actor_projection(self, actor: ThreatActorCreate) -> dict:
        projection = {
            "nodes": [{"id": actor.handle, "label": "ThreatActor", "attributes": actor.attributes}],
            "edges": [],
            "confidence": actor.confidence_score,
            "persisted": False,
        }
        payload = GraphImporter().actor_payload(
            handle=actor.handle,
            attributes={
                **actor.attributes,
                "actor_type": actor.actor_type,
                "confidence_score": actor.confidence_score,
            },
        )
        client = Neo4jClient()
        try:
            client.execute_write(payload["query"], payload["parameters"])
            projection["persisted"] = True
        except ConnectionError as exc:
            projection["warning"] = f"Neo4j write failed: {exc}"
        finally:
            client.close()
        return projection

    async def persist_intelligence_graph(self, *, item_id: str, entities: dict, classification: dict) -> dict:
        payload = GraphImporter().intelligence_payload(
            item_id=item_id,
            entities=entities,
            classification=classification,
        )
        client = Neo4jClient()
        try:
            client.execute_write(payload["query"], payload["parameters"])
            return {"persisted": True, "nodes": entities}
        except ConnectionError as exc:
            return {"persisted": False, "warning": str(exc), "nodes": entities}
        finally:
            client.close()
