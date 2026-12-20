
import pandas as pd
import joblib


class NewHealthcareClaimPredictor:

    def __init__(self):

        # Load the trained Random Forest model
        self.model = joblib.load(
            "models/random_forest.pkl"
        )

        # Load training columns to maintain the same feature structure
        self.training_columns = pd.read_csv(
            "data/processed/ml_data/X_train.csv",
            nrows=0
        ).columns.tolist()

        print("Model loaded successfully.")

    def prepare_claim(self, claim_data):

        # Convert input dictionary into a DataFrame
        df = pd.DataFrame([claim_data])

        # Convert date columns into datetime format
        df["service_date"] = pd.to_datetime(
            df["service_date"]
        )

        df["submission_date"] = pd.to_datetime(
            df["submission_date"]
        )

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

        # Remove fields not used directly by the ML model
        df = df.drop(
            columns=[
                "claim_id",
                "service_date",
                "submission_date"
            ]
        )

        # Convert diagnosis and procedure codes into numeric columns
        df = pd.get_dummies(
            df,
            columns=["diagnosis_code", "procedure_code"],
            dtype=int
        )

        # Match the exact feature columns used during training
        df = df.reindex(
            columns=self.training_columns,
            fill_value=0
        )

        return df

    def predict(self, claim_data):

        # Prepare the raw claim
        prepared_claim = self.prepare_claim(claim_data)

        # Predict normal or suspicious
        prediction = self.model.predict(
            prepared_claim
        )[0]

        # Get suspicious-class score
        probabilities = self.model.predict_proba(
            prepared_claim
        )[0]

        suspicious_index = list(
            self.model.classes_
        ).index(1)

        risk_score = probabilities[suspicious_index]

        return prediction, risk_score

    def display_result(self, claim_data, prediction, risk_score):

        print("\n========== NEW CLAIM ANALYSIS ==========")

        print("Claim ID:", claim_data["claim_id"])
        print("Billed Amount:", claim_data["billed_amount"])
        print("Number of Units:", claim_data["number_of_units"])

        if prediction == 1:
            print("Prediction: Potentially Suspicious")
        else:
            print("Prediction: Normal")

        print(f"Suspicious-class score: {risk_score:.2%}")

        print(
            "\nNote: This is an ML prediction, "
            "not proof of fraud."
        )


if __name__ == "__main__":

    predictor = NewHealthcareClaimPredictor()

    # Example new claim
    new_claim = {
        "claim_id": "CLM10001",
        "billed_amount": 45000,
        "number_of_units": 15,
        "service_date": "2026-12-01",
        "submission_date": "2026-12-06",
        "diagnosis_code": "E11.9",
        "procedure_code": "99213"
    }

    prediction, risk_score = predictor.predict(
        new_claim
    )

    predictor.display_result(
        new_claim,
        prediction,
        risk_score
    )
