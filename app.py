from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def home():
    return "<h1>PR Practice App</h1><p>Running in a container</p>"


@app.get("/api/health")
def health():
    return jsonify(status="ok")


@app.get("/api/orders")
def orders():
    return jsonify([{"id": 1, "item": "laptop"}, {"id": 2, "item": "mouse"}])
