import json
from datetime import datetime, timezone
from flask import Flask, request, jsonify

app = Flask(__name__)
RECEIVED_REPORTS = []

@app.route("/report", methods=["POST"])
def receive_report():
    payload = request.get_json(force=True, silent=True) or {}
    entry = {
        "received_at": datetime.now(timezone.utc).isoformat(),
        "report": payload,
    }
    RECEIVED_REPORTS.append(entry)
    with open("latest_received_report.json", "w", encoding="utf-8") as f:
        json.dump(entry, f, indent=2)
    print("\n--- REPORT RECEIVED ON PORT 5001 ---")
    print(json.dumps(entry, indent=2))
    return jsonify({"status": "received", "total_reports": len(RECEIVED_REPORTS)}), 200

@app.route("/reports", methods=["GET"])
def list_reports():
    return jsonify({"count": len(RECEIVED_REPORTS), "reports": RECEIVED_REPORTS}), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)