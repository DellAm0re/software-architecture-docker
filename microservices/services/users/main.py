from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok")


users = {1: {"id": 1, "email": "user@example.com"}}


@app.get("/users/<int:user_id>")
def get_user(user_id):
    if user_id not in users:
        return jsonify(error="User not found"), 404
    return jsonify(users[user_id])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
