from urllib.parse import urlparse

import httpx

from app.core.config import get_settings
from app.core.logger import get_logger

logger = get_logger(__name__)


class Crawler:
    def __init__(self) -> None:
        self.settings = get_settings()

    def _is_allowed_url(self, url: str) -> bool:
        parsed = urlparse(url)
        return parsed.scheme in self.settings.crawler_allowed_schemes and bool(parsed.netloc)

    async def fetch(self, url: str) -> str:
        if not self._is_allowed_url(url):
            raise ValueError("URL scheme is not allowed for collection.")
        headers = {"User-Agent": self.settings.crawler_user_agent}
        async with httpx.AsyncClient(headers=headers, follow_redirects=True, timeout=20.0) as client:
            response = await client.get(url)
            response.raise_for_status()
            content = response.text
            if len(content.encode("utf-8")) > self.settings.crawler_max_bytes:
                raise ValueError("Response exceeded configured crawler size limit.")
            logger.info("crawler_fetch_success", url=url, status_code=response.status_code)
            return content
