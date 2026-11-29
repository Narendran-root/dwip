class BaselineForecastModel:
    def predict(self, values: list[float], horizon: int) -> list[float]:
        if not values:
            return [0.0 for _ in range(horizon)]
        average = sum(values[-7:]) / min(len(values), 7)
        return [average for _ in range(horizon)]
