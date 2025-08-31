from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_create_categoria():
    response = client.post("/categorias/", json={"nome": "Musculacao"})
    assert response.status_code == 200
    assert response.json()["nome"] == "Musculacao"


