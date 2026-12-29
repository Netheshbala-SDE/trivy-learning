from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def index():
    print("Hi")
    return jsonify(message="Hello from the Trivy demo")

GITHUB_TOKEN="#########65555611888888898222222222"
@app.get("/health")
def health():
    return jsonify(status="ok")
