from dataclasses import dataclass

from llm.model_loader import ModelLoader
from llm.scorer import ThreatScorer


@dataclass(frozen=True)
class ClassificationResult:
    label: str
    confidence: float
    risk_score: float
    scores: dict[str, float]
    model_source: str


class ThreatClassifier:
    def __init__(self) -> None:
        self.loader = ModelLoader()
        self.scorer = ThreatScorer()

    def classify(self, text: str) -> ClassificationResult:
        fallback_score = self.scorer.score(text)
        bundle = self.loader.threat_classifier()
        if bundle is not None:
            tokenizer = bundle["tokenizer"]
            model = bundle["model"]
            torch = bundle["torch"]
            encoded = tokenizer(
                text,
                truncation=True,
                max_length=512,
                return_tensors="pt",
            )
            with torch.no_grad():
                logits = model(**encoded).logits[0]
                use_sigmoid = self.loader.settings.threat_model_activation == "sigmoid" or (
                    self.loader.settings.threat_model_activation == "auto"
                    and model.config.problem_type == "multi_label_classification"
                )
                probabilities = (torch.sigmoid(logits) if use_sigmoid else torch.softmax(logits, dim=0)).tolist()
            id2label = model.config.id2label
            scores = {
                str(id2label[index]).lower(): round(float(score) * 100, 2)
                for index, score in enumerate(probabilities)
            }
            risk_labels = {label.lower() for label in self.loader.settings.threat_positive_labels}
            risk_scores = {label: score for label, score in scores.items() if label in risk_labels}
            label, confidence_score = max(scores.items(), key=lambda item: item[1])
            risk_score = max(risk_scores.values(), default=confidence_score)
            return ClassificationResult(
                label=label,
                confidence=round(confidence_score / 100, 4),
                risk_score=round(risk_score, 2),
                scores=scores,
                model_source="local_bert_cti_darkweb_filter",
            )
        label = "critical" if fallback_score >= 75 else "high" if fallback_score >= 50 else "medium" if fallback_score >= 25 else "low"
        return ClassificationResult(
            label=label,
            confidence=min(fallback_score / 100, 0.95),
            risk_score=fallback_score,
            scores={label: fallback_score},
            model_source="keyword_fallback",
        )
