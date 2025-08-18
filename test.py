# test.py
import json
import requests
from pathlib import Path

BASE = Path(".")
DATA = BASE / "data.json"
URL = "http://ec2-13-53-51-251.eu-north-1.compute.amazonaws.com:5002/predict"

if not DATA.exists():
    raise FileNotFoundError("Missing data.json")

with open(DATA, "r") as f:
    payload = json.load(f)

# Send request
resp = requests.post(URL, json=payload, timeout=10)

print("Input payload:", payload)
print("Status Code:", resp.status_code)
try:
    print("Response:", resp.json())
except json.JSONDecodeError:
    print("Response not JSON:", resp.text)
