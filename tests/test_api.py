from fastapi.testclient import TestClient

from apex_api.main import app


def test_health_endpoint() -> None:
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_customer_lifecycle() -> None:
    client = TestClient(app)

    create_response = client.post(
        "/customers",
        json={
            "customer_id": "cust_api_001",
            "email": "grace@example.com",
            "full_name": "Grace Hopper",
        },
    )
    get_response = client.get("/customers/cust_api_001")

    assert create_response.status_code == 201
    assert get_response.status_code == 200
    assert get_response.json()["email"] == "grace@example.com"


def test_duplicate_customer_returns_conflict() -> None:
    client = TestClient(app)
    payload = {
        "customer_id": "cust_api_duplicate",
        "email": "mary@example.com",
        "full_name": "Mary Jackson",
    }

    first = client.post("/customers", json=payload)
    second = client.post("/customers", json=payload)

    assert first.status_code == 201
    assert second.status_code == 409

