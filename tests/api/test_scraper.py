from scraper import scraper
from unittest.mock import MagicMock, patch

def test_scraper_basic():
    url = "https://example.com"
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.text = "<html><head><title>Test Page</title><meta name='description' content='This is a test page'></head><body></body></html>"

    with patch("httpx.Client.get", return_value=mock_response):
        metadata = scraper.scrape(url)
        assert metadata["title"] == "Test Page"
        assert metadata["description"] == "This is a test page"
        assert metadata["url"] == url
        assert metadata["content_type"] == "article"

def test_scraper_github():
    url = "https://github.com/fastapi/fastapi"
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.text = "<html><head><title>fastapi/fastapi: FastAPI framework</title></head><body></body></html>"

    with patch("httpx.Client.get", return_value=mock_response):
        metadata = scraper.scrape(url)
        assert "fastapi" in metadata["title"].lower()
        assert metadata["content_type"] == "repository"
