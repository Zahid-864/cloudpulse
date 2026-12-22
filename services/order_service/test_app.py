from app import app

def test_order_health_and_validation():
    client = app.test_client()
    assert client.get("/health").status_code == 200
    bad = client.post("/orders", json={})
    assert bad.status_code == 400