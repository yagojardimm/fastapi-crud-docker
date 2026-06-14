from fastapi import status

def test_read_root(client):
    """Testa a rota de saúde/raiz da aplicação."""
    response = client.get("/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["status"] == "healthy"
    assert "docs_url" in data

def test_create_product(client):
    """Testa a criação de um produto com dados válidos."""
    payload = {
        "name": "Teclado Mecânico",
        "description": "Teclado RGB Switch Outemu Blue",
        "price": 259.90,
        "stock": 15
    }
    response = client.post("/products/", json=payload)
    assert response.status_code == status.HTTP_201_CREATED
    
    data = response.json()
    assert "id" in data
    assert data["name"] == payload["name"]
    assert data["description"] == payload["description"]
    assert data["price"] == payload["price"]
    assert data["stock"] == payload["stock"]
    assert "created_at" in data
    assert "updated_at" in data

def test_create_product_invalid_data(client):
    """Testa a criação de um produto com dados inválidos (validação do Pydantic)."""
    # Preço negativo (invalido) e estoque negativo (invalido)
    payload = {
        "name": "",  # Curto demais
        "price": -10.0,
        "stock": -5
    }
    response = client.post("/products/", json=payload)
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY

def test_get_product_by_id(client):
    """Testa a busca de um produto existente pelo ID."""
    # Cria o produto primeiro
    payload = {
        "name": "Mouse Gamer",
        "description": "Mouse 16000 DPI",
        "price": 180.00,
        "stock": 30
    }
    create_response = client.post("/products/", json=payload)
    product_id = create_response.json()["id"]

    # Busca o produto pelo ID
    response = client.get(f"/products/{product_id}")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["id"] == product_id
    assert data["name"] == payload["name"]

def test_get_product_not_found(client):
    """Testa a busca de um produto inexistente (ID aleatório)."""
    response = client.get("/products/non-existent-uuid-123")
    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json()["detail"] == "Produto com ID 'non-existent-uuid-123' não foi encontrado"

def test_list_products(client):
    """Testa a listagem de produtos cadastrados."""
    # Cadastra dois produtos
    p1 = {"name": "Monitor 24", "price": 899.90, "stock": 5}
    p2 = {"name": "Suporte Articulado", "price": 150.00, "stock": 10}
    
    client.post("/products/", json=p1)
    client.post("/products/", json=p2)

    response = client.get("/products/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert len(data) >= 2
    
    # Verifica se os nomes estão corretos
    names = [p["name"] for p in data]
    assert "Monitor 24" in names
    assert "Suporte Articulado" in names

def test_update_product(client):
    """Testa a atualização parcial/total de um produto."""
    # Cria produto
    payload = {
        "name": "Headset Gamer",
        "description": "Som surround 7.1",
        "price": 350.00,
        "stock": 8
    }
    create_response = client.post("/products/", json=payload)
    product_id = create_response.json()["id"]

    # Atualiza preço e estoque
    update_payload = {
        "price": 299.90,
        "stock": 12
    }
    response = client.put(f"/products/{product_id}", json=update_payload)
    assert response.status_code == status.HTTP_200_OK
    
    data = response.json()
    assert data["id"] == product_id
    assert data["name"] == payload["name"]  # Mantido igual
    assert data["price"] == 299.90          # Atualizado
    assert data["stock"] == 12              # Atualizado

def test_update_product_not_found(client):
    """Testa atualização de um produto inexistente."""
    update_payload = {"name": "Notebook"}
    response = client.put("/products/non-existent-uuid", json=update_payload)
    assert response.status_code == status.HTTP_404_NOT_FOUND

def test_delete_product(client):
    """Testa a remoção de um produto cadastrado."""
    # Cria produto
    payload = {
        "name": "Gabinete Mid Tower",
        "price": 400.00,
        "stock": 3
    }
    create_response = client.post("/products/", json=payload)
    product_id = create_response.json()["id"]

    # Deleta o produto
    delete_response = client.delete(f"/products/{product_id}")
    assert delete_response.status_code == status.HTTP_204_NO_CONTENT

    # Tenta buscar novamente para garantir que foi deletado
    get_response = client.get(f"/products/{product_id}")
    assert get_response.status_code == status.HTTP_404_NOT_FOUND

def test_delete_product_not_found(client):
    """Testa a remoção de um produto inexistente."""
    response = client.delete("/products/non-existent-uuid")
    assert response.status_code == status.HTTP_404_NOT_FOUND
