import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, patch
import sys
import os

# Add apps/api to sys.path
sys.path.append(os.path.join(os.getcwd(), "apps/api"))

# Define mock neo4j_handler before importing main
mock_neo4j_handler = MagicMock()

with patch("database.neo4j_handler", mock_neo4j_handler):
    from main import app
    client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "GUIS API is running"}

def test_health_ok():
    # Reset mock and setup behavior
    mock_neo4j_handler.driver.session.return_value.__enter__.return_value = MagicMock()

    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_ingest_url():
    response = client.post(
        "/v1/ingest",
        json={"url": "https://github.com/fastapi/fastapi", "tags": ["framework", "python"]}
    )
    assert response.status_code == 200
    assert response.json()["status"] == "accepted"
    assert response.json()["url"] == "https://github.com/fastapi/fastapi"
