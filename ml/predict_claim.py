
import pandas as pd
import joblib


class HealthcareClaimPredictor:

    def __init__(self):

        # Load our trained Random Forest model
        self.model = joblib.load(
            "models/random_forest.pkl"
        )

        print("Random Forest model loaded successfully.")

    def load_sample_claim(self):

        # Load test data prepared during ML preprocessing
        X_test = pd.read_csv(
            "data/processed/ml_data/X_test.csv"
        )

        # Select the first claim for our demonstration
        sample_claim = X_test.iloc[[0]]

        return sample_claim

    def predict_claim(self, claim):

        # Generate the prediction
        prediction = self.model.predict(claim)[0]

        # Get the model's estimated probability for class 1
        probabilities = self.model.predict_proba(claim)[0]

        suspicious_class_index = list(
            self.model.classes_
        ).index(1)

        risk_score = probabilities[suspicious_class_index]

        return prediction, risk_score

    def display_result(self, prediction, risk_score):

        print("\n========== CLAIM PREDICTION ==========")

        if prediction == 1:

            print("Prediction: Potentially Suspicious")

        else:

            print("Prediction: Normal")

        print(f"Model score for suspicious class: {risk_score:.2%}")

        print(
            "\nNote: This is a model estimate, "
            "not proof of fraud."
        )


if __name__ == "__main__":

    predictor = HealthcareClaimPredictor()

    claim = predictor.load_sample_claim()

    prediction, risk_score = predictor.predict_claim(
        claim
    )

    predictor.display_result(
        prediction,
        risk_score
    )
