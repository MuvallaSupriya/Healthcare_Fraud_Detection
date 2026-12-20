
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)


def test_complete_claim_workflow():

    # Step 1: Check existing claim
    claim_response = client.get("/claims/CLM10001")

    assert claim_response.status_code == 200

    # Step 2: Generate ML prediction
    claim_data = {
        "claim_id": "CLM10001",
        "billed_amount": 45000,
        "number_of_units": 15,
        "service_date": "2026-12-01",
        "submission_date": "2026-12-06",
        "diagnosis_code": "E11.9",
        "procedure_code": "99213"
    }

    prediction_response = client.post(
        "/predict",
        json=claim_data
    )

    assert prediction_response.status_code == 200

    prediction = prediction_response.json()

    assert prediction["saved_to_database"] is True

    # Step 3: Retrieve prediction history
    history_response = client.get(
        "/predictions/CLM10001"
    )

    assert history_response.status_code == 200
    assert history_response.json()["total_predictions"] > 0

    # Step 4: Save reviewer action
    review_data = {
        "claim_id": "CLM10001",
        "review_status": "Under Review",
        "reviewer_comments": "Integration testing completed."
    }

    review_response = client.post(
        "/reviews",
        json=review_data
    )

    assert review_response.status_code == 201

    # Step 5: Retrieve review history
    review_history_response = client.get(
        "/reviews/CLM10001"
    )

    assert review_history_response.status_code == 200
    assert review_history_response.json()["total_reviews"] > 0

    print("Complete claim workflow test passed!")
