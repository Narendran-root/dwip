from crawler.parser import HtmlParser


class IntelligenceExtractor:
    def __init__(self) -> None:
        self.parser = HtmlParser()

    def  extract(self, url: str, html: str) -> dict:
        return {
            "source": "crawler",
            "source_url": url,
            "raw_text": self.parser.extract_text(html),
            "metadata": {"collector": "dwip"},
        }
