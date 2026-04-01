from github_service import github_service
from unittest.mock import MagicMock, patch

def test_github_metadata_fetch():
    url = "https://github.com/fastapi/fastapi"
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "stargazers_count": 60000,
        "forks_count": 5000,
        "language": "Python",
        "topics": ["api", "framework"],
        "description": "FastAPI framework"
    }

    with patch("httpx.Client.get", return_value=mock_response):
        metadata = github_service.get_repo_metadata(url)
        assert metadata["stars"] == 60000
        assert metadata["language"] == "Python"
        assert "api" in metadata["topics"]
