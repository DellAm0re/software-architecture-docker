from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok")


items = [{"id": 1, "name": "Desk"}, {"id": 2, "name": "Chair"}]


@app.get("/items")
def get_items():
    return jsonify(items)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
