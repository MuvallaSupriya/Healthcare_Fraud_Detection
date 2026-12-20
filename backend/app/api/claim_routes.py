from fastapi import APIRouter, HTTPException
from backend.app.database.claim_repository import (
    get_all_claims,
    get_claim_by_id,
    insert_claim,
    update_claim_amount,
    delete_claim
)
from backend.app.schemas.claim_schema import ClaimCreate
from backend.app.database.claim_repository import insert_claim
from backend.app.schemas.claim_schema import ClaimCreate, ClaimUpdate
# Create API router
router = APIRouter()


# API to retrieve all claims
@router.get("/claims")
def get_claims():

    try:
        claims = get_all_claims()

        if claims is None:
            raise HTTPException(
                status_code=500,
                detail="Unable to retrieve claims from database"
            )

        return {
            "total_claims": len(claims),
            "claims": claims
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
# API to retrieve a claim by ID
@router.get("/claims/{claim_id}")
def get_claim(claim_id: str):

    claim = get_claim_by_id(claim_id)

    if claim is None:
        raise HTTPException(
            status_code=404,
            detail="Claim not found"
        )

    return claim

@router.post("/claims", status_code=201)
def create_claim(claim: ClaimCreate):

    # Check whether the claim ID already exists
    existing_claim = get_claim_by_id(claim.claim_id)

    if existing_claim is not None:
        raise HTTPException(
            status_code=409,
            detail="Claim ID already exists"
        )

    # Convert request data into dictionary
    claim_data = claim.model_dump()

    # Insert claim into database
    success = insert_claim(claim_data)

    if not success:
        raise HTTPException(
            status_code=500,
            detail="Unable to insert claim into database"
        )

    return {
        "message": "Claim inserted successfully!",
        "claim_id": claim.claim_id
    }

# API to update a claim's billed amount
@router.put("/claims/{claim_id}")
def update_claim(claim_id: str, claim: ClaimUpdate):

    try:
        existing_claim = get_claim_by_id(claim_id)

        if existing_claim is None:
            raise HTTPException(
                status_code=404,
                detail="Claim not found"
            )

        update_claim_amount(
            claim_id,
            float(claim.billed_amount)
        )

        return {
            "message": "Claim updated successfully!",
            "claim_id": claim_id,
            "new_billed_amount": claim.billed_amount
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
# API to delete a claim
@router.delete("/claims/{claim_id}")
def remove_claim(claim_id: str):

    try:
        existing_claim = get_claim_by_id(claim_id)

        if existing_claim is None:
            raise HTTPException(
                status_code=404,
                detail="Claim not found"
            )

        delete_claim(claim_id)

        return {
            "message": "Claim deleted successfully!",
            "claim_id": claim_id
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )