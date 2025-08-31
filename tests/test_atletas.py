_from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_create_atleta():
    # Criar uma categoria e um centro de treinamento primeiro
    categoria_response = client.post("/categorias/", json={"nome": "Musculacao"})
    centro_treinamento_response = client.post("/centros_treinamento/", json={
        "nome": "Academia Teste",
        "endereco": "Rua Teste, 123",
        "proprietario": "Teste"
    })

    atleta_data = {
        "nome": "Maria Silva",
        "cpf": "12345678900",
        "idade": 30,
        "peso": 65.5,
        "altura": 1.70,
        "sexo": "Feminino",
        "categoria": categoria_response.json()["nome"],
        "centro_treinamento": centro_treinamento_response.json()["nome"]
    }
    response = client.post("/atletas/", json=atleta_data)
    assert response.status_code == 200
    assert response.json()["nome"] == "Maria Silva"

