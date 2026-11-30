from flask import Flask, render_template
from datetime import datetime
import socket
import os

app = Flask(__name__)


@app.route("/")
def index():
    server_name = socket.gethostname()

    return render_template(
        "index.html",
        status="ONLINE",
        server=server_name,
        environment=os.getenv("ENVIRONMENT", "Development"),
        current_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    )


@app.route("/health")
def health():
    return {
        "status": "healthy",
        "service": "devops-paas-status"
    }, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
