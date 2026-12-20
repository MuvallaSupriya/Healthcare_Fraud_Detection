
import sys
from pathlib import Path

# Add the project root to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from backend.app.database.claim_repository import (
    save_review_action,
    get_review_actions_by_claim_id
)

# Test 1: Save review action
print("\nTesting review action insertion...\n")

result = save_review_action(
    claim_id="CLM10001",
    review_status="Under Review",
    reviewer_comments="Unusual billing pattern detected."
)

print("Review saved:", result)


# Test 2: Retrieve review history
print("\nTesting review history retrieval...\n")

reviews = get_review_actions_by_claim_id("CLM10001")

if reviews is not None:
    print("Total review records:", len(reviews))

    for review in reviews:
        print("\nReview Details:")
        print("Claim ID:", review["claim_id"])
        print("Status:", review["review_status"])
        print("Comments:", review["reviewer_comments"])
        print("Review Date:", review["review_date"])
else:
    print("Unable to retrieve review history.")
