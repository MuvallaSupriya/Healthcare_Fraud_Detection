import sys
from pathlib import Path

# Add project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(PROJECT_ROOT))

from backend.app.services.prediction_service import predict_claim_risk


# Sample healthcare claim
new_claim = {
    "claim_id": "CLM10008",
    "billed_amount": 45000,
    "number_of_units": 15,
    "service_date": "2026-12-01",
    "submission_date": "2026-12-06",
    "diagnosis_code": "E11.9",
    "procedure_code": "99213"
}

# Generate prediction
result = predict_claim_risk(new_claim)

print("Claim ID:", new_claim["claim_id"])
print("Prediction Result:", result)