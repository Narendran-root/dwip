import asyncio

from tasks.celery_app import celery_app


@celery_app.task(name="crawler.fetch_url")
def fetch_url(url: str) -> dict:
    from crawler.crawler import Crawler
    from crawler.extractor import IntelligenceExtractor

    html = asyncio.run(Crawler().fetch(url))
    return IntelligenceExtractor().extract(url, html)
