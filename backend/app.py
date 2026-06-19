from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

instances = [
    {
        "id": "i-123456",
        "name": "Web Server",
        "status": "running",
        "monthly_cost": 25
    },
    {
        "id": "i-789012",
        "name": "Test Server",
        "status": "stopped",
        "monthly_cost": 15
    }
]

@app.route("/")
def home():
    return "Cloud Cost Doctor API Running"

@app.route("/dashboard")
def dashboard():

    recommendations = [
        {
            "resource": "Test Server",
            "action": "Delete Instance",
            "saving": "$15/month"
        }
    ]

    return jsonify({
        "current_spend": 40,
        "predicted_spend": 55,
        "potential_savings": 15,
        "instances": instances,
        "recommendations": recommendations
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)