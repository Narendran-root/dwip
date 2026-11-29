FROM backend-api:latest
CMD ["celery", "-A", "tasks.celery_app.celery_app", "worker", "--loglevel=INFO", "-Q", "ingestion"]
