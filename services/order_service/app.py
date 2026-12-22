import os
from datetime import datetime, timezone
from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

USER_SERVICE_URL = os.getenv("USER_SERVICE_URL", "http://user-service:5001")
NOTIFY_SERVICE_URL = os.getenv("NOTIFY_SERVICE_URL", "http://notify-service:5003")
ORDERS = []

@app.get("/health")
def health():
    return jsonify({"service": "order-service", "status": "ok"}), 200

@app.get("/orders")
def list_orders():
    return jsonify(ORDERS), 200

@app.post("/orders")
def create_order():
    data = request.get_json(silent=True) or {}
    user_id = data.get("user_id")
    item = data.get("item")
    if not user_id or not item:
        return jsonify({"error": "user_id and item are required"}), 400

    user_resp = requests.get(f"{USER_SERVICE_URL}/users/{user_id}", timeout=5)
    if user_resp.status_code != 200:
        return jsonify({"error": "Invalid user_id"}), 400

    order = {
        "order_id": len(ORDERS) + 1,
        "user_id": user_id,
        "user_name": user_resp.json().get("name"),
        "item": item,
        "status": "CREATED",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    ORDERS.append(order)

    try:
        requests.post(
            f"{NOTIFY_SERVICE_URL}/notify",
            json={"event": "ORDER_CREATED", "order": order},
            timeout=5,
        )
    except requests.RequestException:
        pass

    return jsonify(order), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
    