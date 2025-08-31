from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_create_centro_treinamento():
    response = client.post("/centros_treinamento/", json={
        "nome": "Academia Central",
        "endereco": "Rua Principal, 123",
        "proprietario": "Joao Silva"
    })
    assert response.status_code == 200
    assert response.json()["nome"] == "Academia Central"


