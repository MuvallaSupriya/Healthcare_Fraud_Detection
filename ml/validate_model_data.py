
"""
Healthcare Fraud Detection System
Day 9: Validate synthetic dataset patterns
"""

import pandas as pd


class ClaimsDataValidator:

    def __init__(self, file_path):
        self.file_path = file_path
        self.data = None

    def load_data(self):

        print("Loading healthcare claims dataset...")

        self.data = pd.read_csv(self.file_path)

        print("Dataset loaded successfully.")
        print("Total records:", len(self.data))

    def analyze_billing_patterns(self):

        print("\n========== BILLING ANALYSIS ==========")

        billing_summary = self.data.groupby(
            "fraud_flag"
        )["billed_amount"].agg(
            ["count", "min", "max", "mean", "median"]
        )

        print(billing_summary)

    def check_billing_overlap(self):

        normal = self.data[
            self.data["fraud_flag"] == 0
        ]["billed_amount"]

        suspicious = self.data[
            self.data["fraud_flag"] == 1
        ]["billed_amount"]

        overlap = (
            max(normal.min(), suspicious.min())
            <= min(normal.max(), suspicious.max())
        )

        print("\n========== BILLING RANGE CHECK ==========")

        print("Normal billing range:",
              normal.min(), "to", normal.max())

        print("Suspicious billing range:",
              suspicious.min(), "to", suspicious.max())

        print("Do billing ranges overlap?", overlap)

    def run(self):

        self.load_data()
        self.analyze_billing_patterns()
        self.check_billing_overlap()


if __name__ == "__main__":

    validator = ClaimsDataValidator(
        "data/processed/healthcare_claims_features.csv"
    )

    validator.run()
