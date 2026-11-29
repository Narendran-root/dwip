from celery import Celery

from app.core.config import get_settings

settings = get_settings()

celery_app = Celery(
    "dwip",
    broker=settings.redis_url,
    backend=settings.redis_url,
    include=[
        "app.workers.threat_pipeline",
        "app.workers.intelligence_pipeline",
        "app.workers.graph_pipeline",
        "crawler.tasks",
        "nlp.tasks",
        "llm.tasks",
        "graph.tasks",
        "predictor.tasks",
    ],
)
celery_app.config_from_object("tasks.celeryconfig")
