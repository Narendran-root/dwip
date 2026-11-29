from predictor.ml_model import BaselineForecastModel


class ForecastEngine:
    def forecast(self, values: list[float], horizon: int = 7) -> dict:
        predictions = BaselineForecastModel().predict(values, horizon)
        return {"horizon": horizon, "predictions": predictions, "confidence": 0.5 if values else 0.0}
