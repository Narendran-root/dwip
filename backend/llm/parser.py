from llm.classifier import ClassificationResult


def classification_to_payload(result: ClassificationResult) -> dict:
    return {
        "label": result.label,
        "confidence": result.confidence,
        "risk_score": result.risk_score,
        "scores": result.scores,
        "model_source": result.model_source,
    }
