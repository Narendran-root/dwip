from tasks.celery_app import celery_app


@celery_app.task(name="predictor.forecast")
def forecast(values: list[float], horizon: int = 7) -> dict:
    from predictor.forecast import ForecastEngine

    return ForecastEngine().forecast(values, horizon)
