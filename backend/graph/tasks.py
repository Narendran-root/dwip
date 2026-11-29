from tasks.celery_app import celery_app


@celery_app.task(name="graph.detect_relationships")
def detect_relationships(entities: dict) -> list[dict]:
    from graph.detector import RelationshipDetector

    return RelationshipDetector().detect(entities)
