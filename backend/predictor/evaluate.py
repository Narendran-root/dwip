def mean_absolute_error(actual: list[float], predicted: list[float]) -> float:
    if not actual or not predicted:
        return 0.0
    pairs = list(zip(actual, predicted, strict=False))
    return sum(abs(a - p) for a, p in pairs) / len(pairs)
