from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional

# Classe base com atributos compartilhados
class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="Nome do produto")
    description: Optional[str] = Field(None, max_length=500, description="Descrição do produto")
    price: float = Field(..., gt=0, description="Preço do produto (deve ser maior que 0)")
    stock: int = Field(0, ge=0, description="Quantidade em estoque (deve ser 0 ou maior)")

# Esquema para criação de produto
class ProductCreate(ProductBase):
    pass

# Esquema para atualização parcial/total de produto
class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)

# Esquema para retorno de dados (API Response)
class ProductResponse(ProductBase):
    id: str
    created_at: datetime
    updated_at: datetime

    # Configuração do Pydantic para ler dados de instâncias de ORM do SQLAlchemy
    model_config = ConfigDict(from_attributes=True)
