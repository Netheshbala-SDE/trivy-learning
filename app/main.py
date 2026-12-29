from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def index():
    print("Hi")
    return jsonify(message="Hello from the Trivy demo")

# Fake token for the demo only. Never commit a real one.
GITHUB_TOKEN = "ghp_abcdefghijklmnopqrstuvwxyz0123456789"
@app.get("/health")
def health():
    return jsonify(status="ok")
