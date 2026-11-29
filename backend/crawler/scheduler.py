from pathlib import Path

from crawler.seed_loader import SeedLoader


class CrawlScheduler:
    def plan(self, seed_file: Path) -> list[dict]:
        return [{"url": url, "priority": "normal"} for url in SeedLoader().load(seed_file)]
