import joblib
import pandas as pd
from pathlib import Path


# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Load the trained Random Forest model
MODEL_PATH = PROJECT_ROOT / "models" / "random_forest.pkl"

model = joblib.load(MODEL_PATH)

# Load training feature columns
FEATURE_PATH = PROJECT_ROOT / "data" / "processed" / "ml_data" / "X_train.csv"

training_columns = pd.read_csv(FEATURE_PATH).columns.tolist()


# Function to predict claim risk
def predict_claim_risk(claim_data):

    # Convert input dictionary into DataFrame
    df = pd.DataFrame([claim_data])

    # Convert date columns into datetime
    df["service_date"] = pd.to_datetime(df["service_date"])
    df["submission_date"] = pd.to_datetime(df["submission_date"])

    # Feature engineering
    df["billing_per_unit"] = (
        df["billed_amount"] / df["number_of_units"]
    )

    df["submission_delay_days"] = (
        df["submission_date"] - df["service_date"]
    ).dt.days

    df["service_month"] = df["service_date"].dt.month

    df["service_day_of_week"] = (
        df["service_date"].dt.day_of_week
    )

    # Remove unnecessary columns
    df = df.drop(
        columns=[
            "claim_id",
            "service_date",
            "submission_date"
        ]
    )

    # Encode categorical columns
    df = pd.get_dummies(
        df,
        columns=["diagnosis_code", "procedure_code"]
    )

    # Match training feature columns
    df = df.reindex(
        columns=training_columns,
        fill_value=0
    )

    # Generate prediction
    prediction = int(model.predict(df)[0])

    # Get suspicious-class probability
    suspicious_index = list(model.classes_).index(1)

    risk_score = float(
        model.predict_proba(df)[0][suspicious_index]
    )

    # Prepare result
    result = {
        "prediction": (
            "Potentially Suspicious"
            if prediction == 1
            else "Normal"
        ),
        "risk_score": round(risk_score * 100, 2),
        "model_name": "Random Forest"
    }

    return result