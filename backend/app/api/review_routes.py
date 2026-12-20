
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from backend.app.database.claim_repository import (
    save_review_action,
    get_review_actions_by_claim_id
)

router = APIRouter()


# Request structure for submitting a review
class ReviewCreate(BaseModel):
    claim_id: str
    review_status: str
    reviewer_comments: str


# API 1: Save a review
@router.post("/reviews", status_code=201)
def create_review(review: ReviewCreate):

    success = save_review_action(
        claim_id=review.claim_id,
        review_status=review.review_status,
        reviewer_comments=review.reviewer_comments
    )

    if not success:
        raise HTTPException(
            status_code=500,
            detail="Unable to save review"
        )

    return {
        "message": "Review saved successfully!",
        "claim_id": review.claim_id,
        "review_status": review.review_status
    }


# API 2: Retrieve review history
@router.get("/reviews/{claim_id}")
def get_review_history(claim_id: str):

    reviews = get_review_actions_by_claim_id(claim_id)

    if reviews is None:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve review history"
        )

    if not reviews:
        raise HTTPException(
            status_code=404,
            detail="No review history found for this claim"
        )

    return {
        "claim_id": claim_id,
        "total_reviews": len(reviews),
        "review_history": reviews
    }
