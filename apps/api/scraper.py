import httpx
from bs4 import BeautifulSoup
from typing import Dict, Any, List

class Scraper:
    def __init__(self):
        self.client = httpx.Client(follow_redirects=True, timeout=10.0)

    def scrape(self, url: str) -> Dict[str, Any]:
        try:
            response = self.client.get(url)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')

            metadata = {
                "title": self._get_title(soup),
                "description": self._get_description(soup),
                "keywords": self._get_keywords(soup),
                "content_type": self._detect_content_type(url, soup),
                "url": url
            }
            return metadata
        except Exception as e:
            return {"url": url, "error": str(e)}

    def _get_title(self, soup):
        if soup.title:
            return soup.title.string.strip()
        return ""

    def _get_description(self, soup):
        desc = soup.find("meta", attrs={"name": "description"})
        if desc:
            return desc.get("content", "").strip()
        return ""

    def _get_keywords(self, soup) -> List[str]:
        keywords = soup.find("meta", attrs={"name": "keywords"})
        if keywords:
            return [k.strip() for k in keywords.get("content", "").split(",") if k.strip()]
        return []

    def _detect_content_type(self, url, soup):
        if "github.com" in url:
            return "repository"
        return "article"

scraper = Scraper()
