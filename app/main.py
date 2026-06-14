from fastapi import FastAPI
from app import models, database
from app.routers import products

# Inicializa as tabelas do banco de dados ao iniciar a aplicação (caso ainda não existam)
# Obs: Em ambientes de produção reais, recomenda-se usar ferramentas de migração como Alembic.
# Mas para este projeto simplificado, a criação automática atende perfeitamente ao requisito.
try:
    models.Base.metadata.create_all(bind=database.engine)
except Exception as e:
    print(f"Erro ao inicializar o banco de dados: {e}")

app = FastAPI(
    title="API REST de Gerenciamento de Produtos",
    description="API REST completa desenvolvida com FastAPI para gerenciar produtos e persistir dados em um banco de dados relacional.",
    version="1.0.0",
)

# Registra a rota do CRUD de produtos
app.include_router(products.router)

# Rota raiz/status de saúde da API
@app.get("/", tags=["Health Check"])
def read_root():
    return {
        "status": "healthy",
        "message": "API de Gerenciamento de Produtos está ativa e operacional!",
        "docs_url": "/docs"
    }
