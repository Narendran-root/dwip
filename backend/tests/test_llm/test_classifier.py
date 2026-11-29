from llm.classifier import ThreatClassifier


class _NoModelLoader:
    def threat_classifier(self):
        return None


def test_classifier_returns_keyword_fallback_scores() -> None:
    classifier = ThreatClassifier()
    classifier.loader = _NoModelLoader()

    result = classifier.classify("credential dump and ransomware attack against bank")

    assert result.model_source == "keyword_fallback"
    assert result.risk_score > 0
    assert result.label in result.scores
