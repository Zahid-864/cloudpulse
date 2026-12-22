from flask import Flask, jsonify, request

app = Flask(__name__)

USERS = {
    1: {"id": 1, "name": "Zahid", "role": "student", "email": "zahid@example.com"},
    2: {"id": 2, "name": "Muhazib", "role": "member", "email": "muhazib@example.com"},
}

@app.get("/health")
def health():
    return jsonify({"service": "user-service", "status": "ok"}), 200

@app.get("/users")
def list_users():
    return jsonify(list(USERS.values())), 200

@app.get("/users/<int:user_id>")
def get_user(user_id: int):
    user = USERS.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user), 200

@app.post("/users")
def create_user():
    data = request.get_json(silent=True) or {}
    if not data.get("name") or not data.get("email"):
        return jsonify({"error": "name and email are required"}), 400
    new_id = max(USERS.keys(), default=0) + 1
    USERS[new_id] = {
        "id": new_id,
        "name": data["name"],
        "role": data.get("role", "user"),
        "email": data["email"],
    }
    return jsonify(USERS[new_id]), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)