# WorkoutAPI

Este projeto implementa uma API de competição de crossfit usando FastAPI e Docker. A API permite gerenciar atletas, categorias e centros de treinamento, com funcionalidades de CRUD, query parameters, tratamento de exceções e paginação.

## Funcionalidades

- **Gerenciamento de Atletas**: Adicione, liste e consulte atletas por nome ou CPF.
- **Gerenciamento de Categorias**: Crie e liste categorias de treino.
- **Gerenciamento de Centros de Treinamento**: Crie e liste centros de treinamento.
- **Query Parameters**: Filtre atletas por nome e CPF.
- **Tratamento de Exceções**: Mensagens de erro personalizadas para CPFs e nomes duplicados.
- **Paginação**: Suporte a `limit` e `offset` para listagem de dados.
- **Dockerização**: Aplicação conteinerizada para fácil implantação.

## Como Rodar o Projeto Localmente

1.  **Clone o repositório:**
    ```bash
    git clone <URL_DO_REPOSITORIO>
    cd WorkoutAPI
    ```

2.  **Construa e inicie os contêineres Docker:**
    ```bash
    docker-compose up --build
    ```

3.  **Acesse a API:**
    A API estará disponível em `http://localhost:8000`.
    A documentação interativa (Swagger UI) estará em `http://localhost:8000/docs`.

## Endpoints da API

### Categorias

-   `POST /categorias/`
    -   Cria uma nova categoria.
    -   Exemplo de body: `{"nome": "Musculacao"}`

-   `GET /categorias/`
    -   Lista todas as categorias com paginação.

### Centros de Treinamento

-   `POST /centros_treinamento/`
    -   Cria um novo centro de treinamento.
    -   Exemplo de body: `{"nome": "Academia Central", "endereco": "Rua Principal, 123", "proprietario": "Joao Silva"}`

-   `GET /centros_treinamento/`
    -   Lista todos os centros de treinamento com paginação.

### Atletas

-   `POST /atletas/`
    -   Cria um novo atleta.
    -   Exemplo de body:
        ```json
        {
            "nome": "Maria Silva",
            "cpf": "12345678900",
            "idade": 30,
            "peso": 65.5,
            "altura": 1.70,
            "sexo": "Feminino",
            "categoria": categoria_response.json()["nome"],
            "centro_treinamento": centro_treinamento_response.json()["nome"]
        }
        ```

-   `GET /atletas/`
    -   Query parameters opcionais: `nome` (string), `cpf` (string).
    -   Exemplo: `GET /atletas/?nome=Maria%20Silva&cpf=12345678900`

## Estrutura do Projeto

```
WorkoutAPI/
├── app/
│   ├── main.py
│   ├── models.py
│   └── schemas.py
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Dependências

As dependências estão listadas no arquivo `requirements.txt`:

-   `fastapi`
-   `uvicorn`
-   `sqlalchemy`
-   `fastapi-pagination`
-   `pydantic`

## Testes

Os testes foram realizados utilizando `curl` para verificar os endpoints de criação e listagem, além de validar o tratamento de exceções e a paginação.

## Próximos Passos

-   Adicionar autenticação e autorização.
-   Implementar testes unitários e de integração mais abrangentes.
-   Adicionar mais campos aos modelos, conforme necessário.
-   Melhorar a documentação da API com exemplos mais detalhados.


