import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_get_all_products(client):
    response = client.get("/products")
    assert response.status_code == 200


def test_get_product_by_id(client):
    response = client.get("/products/101")
    assert response.status_code == 200


def test_product_not_found(client):
    response = client.get("/products/999")
    assert response.status_code == 404