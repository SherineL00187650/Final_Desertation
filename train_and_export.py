# train_and_export.py
import pickle
import json
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

BASE = Path(".")
CSV = BASE / "cybersecurity_intrusion_data.csv" 

if not CSV.exists():
    raise FileNotFoundError(f"Dataset not found: {CSV}")

# Load dataset
df = pd.read_csv(CSV)

# Target
TARGET = "attack_detected"

# Features (exclude session_id and target)
FEATURES = [
    "network_packet_size",
    "protocol_type",
    "login_attempts",
    "session_duration",
    "encryption_used",
    "ip_reputation_score",
    "failed_logins",
    "browser_type",
    "unusual_time_access"
]

df_model = df[FEATURES + [TARGET]].dropna(subset=[TARGET])

# Split categorical and numeric
cat_features = ["protocol_type", "encryption_used", "browser_type"]
num_features = [col for col in FEATURES if col not in cat_features]

# Encode categorical
enc = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
enc.fit(df_model[cat_features])
cat_ohe = enc.transform(df_model[cat_features])
cat_cols = enc.get_feature_names_out(cat_features)

# Build final dataset
X = pd.concat(
    [
        df_model[num_features].reset_index(drop=True),
        pd.DataFrame(cat_ohe, columns=cat_cols)
    ],
    axis=1
)
y = df_model[TARGET].astype(int)

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Random Forest
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Evaluate
preds = model.predict(X_test)
acc = accuracy_score(y_test, preds)
print(f"Random Forest Accuracy on test: {acc:.4f}")

# Save artifacts
with open(BASE / "random_forest_model.pkl", "wb") as f:
    pickle.dump(model, f)
with open(BASE / "encoder.pkl", "wb") as f:
    pickle.dump(enc, f)
with open(BASE / "columns_order.pkl", "wb") as f:
    pickle.dump(list(X.columns), f)

# Save sample JSON
sample = df_model.iloc[0][FEATURES].to_dict()
with open(BASE / "data.json", "w") as f:
    json.dump(sample, f, indent=2)

print("Artifacts saved: random_forest_model.pkl, encoder.pkl, columns_order.pkl, data.json")
