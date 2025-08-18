# app.py
from flask import Flask, request, jsonify
import joblib
import pandas as pd
from pathlib import Path

BASE = Path(".")

# Load model and encoders
model = joblib.load(BASE / "random_forest_model.pkl")
encoder = joblib.load(BASE / "encoder.pkl")
columns_order = joblib.load(BASE / "columns_order.pkl")

# Feature groups
cat_features = ["protocol_type", "encryption_used", "browser_type"]
num_features = [
    "network_packet_size",
    "login_attempts",
    "session_duration",
    "ip_reputation_score",
    "failed_logins",
    "unusual_time_access"
]

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to the Random Forest Attack Detection API",
        "routes": {
            "health": "/health",
            "predict": "/predict (POST)"
        }
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@app.route("/predict", methods=["POST"])
def predict():
    try:
        payload = request.get_json(force=True)
        df = pd.DataFrame([payload]) if isinstance(payload, dict) else pd.DataFrame(payload)

        # Separate categorical/numeric
        cat_ohe = encoder.transform(df[cat_features])
        cat_cols = encoder.get_feature_names_out(cat_features)
        
        X = pd.concat(
            [
                df[num_features].reset_index(drop=True),
                pd.DataFrame(cat_ohe, columns=cat_cols)
            ],
            axis=1
        )

        # Reorder columns
        X = X.reindex(columns=columns_order, fill_value=0)

        preds = model.predict(X)

        if isinstance(payload, dict):
            return jsonify({"prediction": int(preds[0])})
        else:
            return jsonify({"prediction": preds.tolist()})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
