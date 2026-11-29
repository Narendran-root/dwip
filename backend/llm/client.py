from llm.classifier import ThreatClassifier
from llm.generator import IntelligenceGenerator


class LlmClient:
    def __init__(self) -> None:
        self.classifier = ThreatClassifier()
        self.generator = IntelligenceGenerator()
