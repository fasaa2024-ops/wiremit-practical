from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_create_transfer_success():
    response = client.post("/transfers", json={
        "customerId": 1,
        "recipientId": 1,
        "amount": 100.00
    })
    assert response.status_code == 201
    data = response.json()
    assert data["amount"] == 100.00
    assert data["fee"] == 3.00
    assert data["status"] == "PENDING"

def test_create_transfer_invalid_amount():
    # Testing invalid input (amount too low)
    response = client.post("/transfers", json={
        "customerId": 1,
        "recipientId": 1,
        "amount": 5.00 
    })
    assert response.status_code == 400
    assert "Amount must be between 10 and 1000" in response.json()["detail"]

def test_create_transfer_invalid_customer():
    response = client.post("/transfers", json={
        "customerId": 999, # Non-existent customer
        "recipientId": 1,
        "amount": 50.00
    })
    assert response.status_code == 400
    assert "Customer does not exist" in response.json()["detail"]