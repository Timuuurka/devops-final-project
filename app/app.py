from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.get("/health")
def health():
    return jsonify(status="ok", app=os.getenv("APP_NAME", "devops-final"))

@app.get("/")
def index():
    return jsonify(message="DevOps Final Project", env=os.getenv("APP_ENV", "local"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
