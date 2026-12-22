from app import app

def test_health_and_user_lookup():
    client = app.test_client()
    assert client.get("/health").status_code == 200
    res = client.get("/users/1")
    assert res.status_code == 200
    assert res.get_json()["name"] == "Zahid"