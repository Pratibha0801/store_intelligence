from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_metrics_endpoint_valid_store():
    response = client.get("/stores/ST1008/metrics")
    assert response.status_code == 200