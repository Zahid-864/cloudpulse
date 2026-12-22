from app import app

def test_notify_flow(tmp_path, monkeypatch):
    monkeypatch.setenv("LOG_DIR", str(tmp_path))
    client = app.test_client()
    res = client.post("/notify", json={"event": "TEST", "order": {"id": 99}})
    assert res.status_code == 201
    assert (tmp_path / "notifications.log").exists()