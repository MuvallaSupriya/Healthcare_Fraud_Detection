
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)


def test_home_api():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == (
        "Healthcare Fraud Detection API is running successfully!"
    )


def test_get_all_claims_api():
    response = client.get("/claims")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, dict)
    assert "total_claims" in data
    assert "claims" in data
    assert isinstance(data["claims"], list)
    assert data["total_claims"] == len(data["claims"])

def test_get_claim_by_id_api():
    response = client.get("/claims/CLM10001")

    assert response.status_code == 200

    data = response.json()

    assert data["claim_id"] == "CLM10001"

def test_get_nonexistent_claim_api():
    response = client.get("/claims/CLM99999")

    assert response.status_code == 404

def test_predict_claim_api():
    claim_data = {
        "claim_id": "CLM10001",
        "billed_amount": 45000,
        "number_of_units": 15,
        "service_date": "2026-12-01",
        "submission_date": "2026-12-06",
        "diagnosis_code": "E11.9",
        "procedure_code": "99213"
    }

    response = client.post("/predict", json=claim_data)

    assert response.status_code == 200

    data = response.json()

    assert data["claim_id"] == "CLM10001"
    assert data["prediction"] in ["Normal", "Potentially Suspicious"]
    assert 0 <= data["risk_score"] <= 100
    assert data["saved_to_database"] is True

def test_create_review_api():
    review_data = {
        "claim_id": "CLM10001",
        "review_status": "Under Review",
        "reviewer_comments": "Automated API test review."
    }

    response = client.post("/reviews", json=review_data)

    assert response.status_code == 201

    data = response.json()

    assert data["claim_id"] == "CLM10001"
    assert data["review_status"] == "Under Review"

def test_get_review_history_api():
    response = client.get("/reviews/CLM10001")

    assert response.status_code == 200

    data = response.json()

    assert data["claim_id"] == "CLM10001"
    assert data["total_reviews"] > 0
    assert isinstance(data["review_history"], list)

def test_predict_claim_invalid_amount():
    claim_data = {
        "claim_id": "CLM10001",
        "billed_amount": -500,
        "number_of_units": 15,
        "service_date": "2026-12-01",
        "submission_date": "2026-12-06",
        "diagnosis_code": "E11.9",
        "procedure_code": "99213"
    }

    response = client.post("/predict", json=claim_data)

    assert response.status_code == 422

def test_create_review_missing_fields():
    review_data = {
        "claim_id": "CLM10001",
        "review_status": "Under Review"
    }

    response = client.post("/reviews", json=review_data)

    assert response.status_code == 422