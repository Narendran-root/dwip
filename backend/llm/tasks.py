from tasks.celery_app import celery_app


@celery_app.task(name="llm.classify_text")
def classify_text(text: str) -> dict:
    from llm.classifier import ThreatClassifier
    from llm.parser import classification_to_payload

    return classification_to_payload(ThreatClassifier().classify(text))
