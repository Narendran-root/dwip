from tasks.celery_app import celery_app


@celery_app.task(name="graph_pipeline.upsert_actor")
def upsert_actor(handle: str, attributes: dict | None = None) -> dict:
    from graph.importer import GraphImporter

    return GraphImporter().actor_payload(handle=handle, attributes=attributes or {})
