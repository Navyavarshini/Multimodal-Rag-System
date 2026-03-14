from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)


def test_query_endpoint():

    response = client.post(
        "/query",
        json={"query": "What is the transformer model?"}
    )

    assert response.status_code == 200

    data = response.json()

    assert "answer" in data
    assert "sources" in data