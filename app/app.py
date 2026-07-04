from flask import Flask, jsonify
import psutil
import socket

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify ({
        "message": "Linux Ops Pipeline - System Health API",
        "hostname": socket.gethostname()
    })

@app.route("/health")
def health():
    return jsonify ({
        "cpu_percent": psutil.cpu_percent(interval=1),
        "memory_percent": psutil.virtual_memory().percent,
        "disk_percent": psutil.disk_usage('/').percent
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)