import main
from models import Product

P = {"id": 1, "name": "Phone", "description": "A phone", "price": 9.5, "quantity": 3}


def test_root(client):
    assert client.get("/").json() == "Welcome!!"


def test_list_empty_then_add_and_get(client):
    assert client.get("/products").json() == []
    r = client.post("/products", json=P)
    assert r.status_code == 200 and r.json() == P
    assert client.get("/products").json() == [P]
    assert client.get("/products/1").json() == P


def test_get_missing_returns_200_string(client):
    r = client.get("/products/99")
    assert r.status_code == 200 and r.json() == "product not found"


def test_update(client):
    client.post("/products", json=P)
    r = client.put("/products/1", json=dict(P, name="Phone2", price=1.0, quantity=0))
    assert r.json() == "Product updated successfully"
    got = client.get("/products/1").json()
    assert (got["name"], got["price"], got["quantity"]) == ("Phone2", 1.0, 0)


def test_update_missing(client):
    assert client.put("/products/9", json=P).json() == "no product found"


def test_delete(client):
    client.post("/products", json=P)
    assert client.delete("/products/1").json() == "Product deleted"
    assert client.get("/products").json() == []
    assert client.delete("/products/1").json() == "Product not found"


def test_validation_422(client):
    assert client.post("/products", json={"id": 1, "name": "x"}).status_code == 422
    assert client.post("/products", json=dict(P, price="abc")).status_code == 422
    assert client.get("/products/abc").status_code == 422


def test_duplicate_id_raises(client):
    import pytest
    from sqlalchemy.exc import IntegrityError
    client.post("/products", json=P)
    with pytest.raises(IntegrityError):  # no handler: surfaces as a server error
        client.post("/products", json=P)


def test_seed_data_shape():
    assert [p.id for p in main.products] == [1, 2, 5, 6]
    assert all(isinstance(p, Product) for p in main.products)


def test_init_db_never_seeds_because_count_is_not_called(client):
    # BUG (documented, not fixed): `.count` lacks (), so `count == 0` is always False.
    main.init_db()
    assert client.get("/products").json() == []


def test_cors_allows_only_localhost_3000(client):
    h = {"Origin": "http://localhost:3000", "Access-Control-Request-Method": "GET"}
    assert client.options("/products", headers=h).headers["access-control-allow-origin"] == "http://localhost:3000"
    h["Origin"] = "http://evil.example"
    assert "access-control-allow-origin" not in client.options("/products", headers=h).headers
