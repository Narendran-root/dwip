from llm.generator import IntelligenceGenerator


class Summarizer:
    def summarize(self, text: str) -> str:
        return IntelligenceGenerator().summarize(text)
