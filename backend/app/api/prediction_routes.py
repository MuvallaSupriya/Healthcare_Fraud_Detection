
from fastapi import APIRouter, HTTPException

from backend.app.schemas.claim_schema import ClaimPrediction
from backend.app.services.prediction_service import predict_claim_risk

from backend.app.database.claim_repository import (
    save_prediction,
    get_predictions_by_claim_id
)

router = APIRouter()


# API 1: Generate ML prediction
@router.post("/predict")
def predict_claim(claim: ClaimPrediction):

    try:
        # Convert request data into a dictionary
        claim_data = claim.model_dump()

        # Get prediction from the ML model
        result = predict_claim_risk(claim_data)

        # Convert prediction text into numeric label
        predicted_label = (
            1 if result["prediction"] == "Potentially Suspicious" else 0
        )

        # Save prediction in MySQL
        saved = save_prediction(
            claim_id=claim.claim_id,
            predicted_label=predicted_label,
            risk_score=result["risk_score"],
            model_name=result["model_name"]
        )

        if not saved:
            raise HTTPException(
                status_code=500,
                detail="Prediction generated but could not be saved"
            )

        # Return prediction response
        return {
            "claim_id": claim.claim_id,
            "prediction": result["prediction"],
            "risk_score": result["risk_score"],
            "model_name": result["model_name"],
            "saved_to_database": True
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# API 2: Retrieve prediction history by Claim ID
@router.get("/predictions/{claim_id}")
def get_claim_prediction_history(claim_id: str):

    try:
        # Retrieve prediction history from MySQL
        predictions = get_predictions_by_claim_id(claim_id)

        if predictions is None:
            raise HTTPException(
                status_code=500,
                detail="Unable to retrieve prediction history"
            )

        if not predictions:
            raise HTTPException(
                status_code=404,
                detail="No prediction history found for this claim"
            )

        return {
            "claim_id": claim_id,
            "total_predictions": len(predictions),
            "prediction_history": predictions
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
