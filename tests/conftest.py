import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from fastapi.testclient import TestClient

from app.database import Base, get_db
from app.main import app

# Configuração de um banco de dados SQLite em memória para isolar os testes
SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function")
def db_session():
    """
    Cria uma nova tabela de banco de dados para cada função de teste
    e fornece uma sessão de transação limpa.
    """
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def client(db_session):
    """
    Fornece um TestClient do FastAPI configurado para usar a sessão
    de banco de dados de teste.
    """
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
            
    # Sobrescreve a dependência get_db com o banco em memória
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    # Limpa as dependências após o teste
    app.dependency_overrides.clear()
