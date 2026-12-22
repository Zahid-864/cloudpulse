import json
import os
from datetime import datetime, timezone
from flask import Flask, jsonify, request

app = Flask(__name__)

LOG_DIR = os.getenv("LOG_DIR", "/app/logs")
LOG_FILE = os.path.join(LOG_DIR, "notifications.log")
EVENTS = []

@app.get("/health")
def health():
    return jsonify({"service": "notify-service", "status": "ok"}), 200

@app.get("/notifications")
def list_notifications():
    return jsonify(EVENTS), 200

@app.post("/notify")
def notify():
    payload = request.get_json(silent=True) or {}
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event": payload.get("event", "GENERIC"),
        "order": payload.get("order", {}),
        "status": "LOGGED",
    }
    EVENTS.append(record)

    os.makedirs(LOG_DIR, exist_ok=True)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

    return jsonify(record), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)