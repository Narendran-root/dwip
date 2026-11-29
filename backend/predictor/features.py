class FeatureBuilder:
    def moving_average(self, values: list[float], window: int = 7) -> float:
        if not values:
            return 0.0
        return sum(values[-window:]) / min(len(values), window)
