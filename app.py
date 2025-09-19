from flask import Flask, jsonify, request
from agent import scan_pending_transactions
import requests
import logging

# Flask app
app = Flask(__name__)

# Morpheus API configuration
MORPHEUS_API = "https://api.mor.org/v1/alert"  # Example endpoint
MORPHEUS_KEY = "YOUR_MORPHEUS_API_KEY"  # Replace with real key

logging.basicConfig(level=logging.INFO)

@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "running", "message": "AI Guardian Agent active"})

@app.route("/scan", methods=["GET"])
def scan_transactions():
    suspicious = scan_pending_transactions(limit=20)
    return jsonify({
        "count": len(suspicious),
        "suspicious": suspicious
    })

@app.route("/alert", methods=["POST"])
def alert_morpheus():
    suspicious = scan_pending_transactions(limit=20)
    headers = {"Authorization": f"Bearer {MORPHEUS_KEY}"}
    payload = {
        "alerts": suspicious,
        "source": "QuantumFun AI Guardian Agent"
    }
    response = requests.post(MORPHEUS_API, json=payload, headers=headers)
    return jsonify({
        "morpheus_response": response.status_code,
        "alerts_sent": len(suspicious)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)