# API REST de Gerenciamento de Produtos

Esta é uma API REST completa para gerenciamento de dados de produtos, desenvolvida com o framework **FastAPI**, persistindo dados em um banco de dados relacional **PostgreSQL** orquestrado em container **Docker**, e contendo uma suíte de testes automatizados com **Pytest**.

---

## 🛠️ Tecnologias e Frameworks

* **[FastAPI](https://fastapi.tiangolo.com/)**: Framework Python moderno, rápido e de alto desempenho para construção de APIs.
* **[SQLAlchemy 2.0](https://www.sqlalchemy.org/)**: ORM (Object Relational Mapper) para abstração do banco de dados relacional.
* **[PostgreSQL 15](https://www.postgresql.org/)**: Banco de dados relacional robusto rodando em container.
* **[Docker](https://www.docker.com/) e [Docker Compose](https://docs.docker.com/compose/)**: Criação de ambientes isolados e orquestração dos serviços da aplicação e do banco.
* **[Pytest](https://docs.pytest.org/)**: Framework para testes unitários e de integração automatizados.
* **[Pydantic v2](https://docs.pydantic.dev/)**: Validação e serialização de dados rápida e tipada.

---

## 📁 Estrutura do Projeto

```
docker/
├── app/
│   ├── __init__.py
│   ├── main.py            # Inicialização da API FastAPI e tabelas do banco
│   ├── config.py          # Leitura de variáveis de ambiente com Pydantic Settings
│   ├── database.py        # Configuração do SQLAlchemy e injeção de dependência do DB
│   ├── models.py          # Modelo de dados (Produto) mapeado para o banco
│   ├── schemas.py         # Esquemas Pydantic para validação das requisições
│   ├── crud.py            # Funções contendo a lógica de CRUD direta no banco
│   └── routers/
│       ├── __init__.py
│       └── products.py    # Controladores HTTP expostos para a API de produtos
├── tests/
│   ├── __init__.py
│   ├── conftest.py        # Configuração do Pytest com banco de dados SQLite em memória
│   └── test_products.py   # Testes unitários/integração do CRUD
├── .env                  # Variáveis de ambiente ativas (DB_USER, DB_PASSWORD, etc.)
├── .env.example           # Modelo de arquivo de variáveis de ambiente
├── Dockerfile             # Definição da imagem do app FastAPI
├── docker-compose.yml     # Orquestração do app e banco de dados PostgreSQL
├── requirements.txt       # Dependências de bibliotecas Python do projeto
└── README.md              # Documentação oficial do projeto
```

---

## ⚙️ Pré-requisitos

Para rodar este projeto, você precisará ter instalado em sua máquina:
1. **[Docker](https://docs.docker.com/get-docker/)**
2. **[Docker Compose](https://docs.docker.com/compose/install/)**

Se preferir rodar/testar localmente sem Docker, será necessário ter o **Python 3.10+** instalado.

---

## 🚀 Como Executar a Aplicação (com Docker Compose)

A forma recomendada e mais simples de rodar a API e o banco PostgreSQL é utilizando o Docker Compose.

1. Clone ou copie o repositório para o seu ambiente local.
2. Certifique-se de que possui um arquivo `.env` configurado. Um arquivo `.env` padrão já está configurado a partir de `.env.example` para facilidade de inicialização.
3. No terminal, execute o comando na raiz do projeto:

```bash
docker-compose up --build
```

4. O Docker Compose irá:
   * Baixar a imagem do PostgreSQL 15-alpine.
   * Construir a imagem Python da aplicação FastAPI.
   * Aguardar o PostgreSQL estar saudável (healthcheck).
   * Inicializar a aplicação FastAPI na porta `8000`.

5. Acesse a API e sua documentação interativa:
   * **Swagger UI (Docs)**: [http://localhost:8000/docs](http://localhost:8000/docs)
   * **Redoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)
   * **Health Check**: [http://localhost:8000/](http://localhost:8000/)

---

## 🧪 Como Executar os Testes Automatizados

A suíte de testes foi desenvolvida com **Pytest** e valida de forma completa todas as operações de CRUD da entidade de produtos, testando os códigos de status HTTP e os payloads retornados.

Para evitar interferências com o banco de dados oficial, as execuções de teste utilizam um **banco de dados SQLite em memória**, garantindo testes extremamente rápidos, eficientes e 100% isolados.

### Executando Localmente (Recomendado)

1. Crie um ambiente virtual do Python:
   ```bash
   python -m venv venv
   ```
2. Ative o ambiente virtual:
   * No Windows (PowerShell):
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   * No Linux/macOS:
     ```bash
     source venv/bin/activate
     ```
3. Instale as dependências de desenvolvimento:
   ```bash
   pip install -r requirements.txt
   ```
4. Execute o comando do Pytest:
   ```bash
   pytest -v
   ```

### Executando Dentro do Container Docker

Caso prefira rodar os testes sem instalar nada localmente, é possível executá-los diretamente no container da aplicação que já está rodando:

```bash
docker exec -it fastapi_app pytest -v
```

---

## 📡 Endpoints da API (CRUD de Produtos)

Todas as rotas realizam validação dos tipos de dados e retornam respostas estruturadas de erro em caso de entradas inválidas.

| Método | Rota | Descrição | Status HTTP |
| :--- | :--- | :--- | :--- |
| **GET** | `/` | Retorna status de saúde da API | `200 OK` |
| **POST** | `/products/` | Cadastra um novo produto | `201 Created` |
| **GET** | `/products/` | Retorna uma lista paginada de produtos | `200 OK` |
| **GET** | `/products/{id}` | Busca um produto específico pelo UUID | `200 OK` / `404 Not Found` |
| **PUT** | `/products/{id}` | Atualiza parcialmente ou totalmente um produto | `200 OK` / `404 Not Found` |
| **DELETE** | `/products/{id}`| Remove um produto permanentemente | `204 No Content` / `404 Not Found` |

### Exemplo de Payload para Criação (`POST /products/`):

```json
{
  "name": "Cadeira Gamer Premium",
  "description": "Cadeira ergonômica com regulagem de altura e braços 3D",
  "price": 1499.90,
  "stock": 10
}
```
