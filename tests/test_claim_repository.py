
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from backend.app.database.claim_repository import (
    get_all_claims,
    get_claim_by_id
)
from backend.app.database.claim_repository import (
    get_review_actions_by_claim_id
)
def test_get_review_actions_by_claim_id():
    reviews = get_review_actions_by_claim_id("CLM10001")

    assert reviews is not None
    assert isinstance(reviews, list)
    assert len(reviews) > 0

    assert reviews[0]["claim_id"] == "CLM10001"
from backend.app.database.claim_repository import (
    get_predictions_by_claim_id
)


def test_get_predictions_by_claim_id():
    predictions = get_predictions_by_claim_id("CLM10001")

    assert predictions is not None
    assert isinstance(predictions, list)
    assert len(predictions) > 0

    assert predictions[0]["claim_id"] == "CLM10001"

def test_get_all_claims():
    claims = get_all_claims()

    assert claims is not None
    assert isinstance(claims, list)


def test_get_claim_by_id():
    claim = get_claim_by_id("CLM10001")

    assert claim is not None
    assert claim["claim_id"] == "CLM10001"
