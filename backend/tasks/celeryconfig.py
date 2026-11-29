from tasks.public_queues import GRAPH_QUEUE, INGESTION_QUEUE, ML_QUEUE

task_routes = {
    "crawler.*": {"queue": INGESTION_QUEUE},
    "nlp.*": {"queue": ML_QUEUE},
    "llm.*": {"queue": ML_QUEUE},
    "graph.*": {"queue": GRAPH_QUEUE},
    "predictor.*": {"queue": ML_QUEUE},
}

task_serializer = "json"
result_serializer = "json"
accept_content = ["json"]
timezone = "UTC"
enable_utc = True
worker_prefetch_multiplier = 1
task_acks_late = True
