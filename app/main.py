from flask import Flask, jsonify

app = Flask(__name__)
# Fake token for the demo only. Never commit a real one.
# GITHUB_TOKEN = "ghp_abcdefghijklmnopqrstuvwxyz0123456789"
@app.get("/")
def index():
    return jsonify(message="Hello from the Trivy demo")


@app.get("/health")
def health():
    return jsonify(status="ok")
