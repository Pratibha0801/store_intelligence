from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_anomaly_endpoint_structure():
    response = client.get("/stores/ST1008/anomalies")
    assert response.status_code == 200