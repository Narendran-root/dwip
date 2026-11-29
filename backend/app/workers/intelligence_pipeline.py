from tasks.celery_app import celery_app


@celery_app.task(name="intelligence_pipeline.process_raw_text")
def process_raw_text(text: str) -> dict:
    from nlp.tasks import process_text

    return process_text.run(text)
