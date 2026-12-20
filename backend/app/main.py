
from fastapi import FastAPI

from backend.app.api.claim_routes import router as claim_router
from backend.app.api.prediction_routes import router as prediction_router
from backend.app.api.review_routes import router as review_router

app = FastAPI(
    title="Healthcare Fraud Detection API",
    description="API for healthcare claims and fraud risk analysis",
    version="1.0.0"
)

app.include_router(claim_router)
app.include_router(prediction_router)
app.include_router(review_router)


@app.get("/")
def home():
    return {
        "message": "Healthcare Fraud Detection API is running successfully!"
    }
