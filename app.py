from flask import Flask, request, jsonify
from event_router import route_event

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def webhook():

    event_type = request.headers.get("X-GitHub-Event")

    payload = request.json

    route_event(event_type, payload)

    return jsonify({"status": "received"}), 200


if __name__ == "__main__":
    app.run(port=5000)
