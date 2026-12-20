
"""
Healthcare Fraud Detection System
Module: Feature Engineering

Purpose:
Create useful features from healthcare claims
for fraud detection analysis and machine learning.
"""

import logging
from pathlib import Path

import pandas as pd


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


class ClaimsFeatureEngineer:

    REQUIRED_COLUMNS = [
        "claim_id",
        "service_date",
        "submission_date",
        "billed_amount",
        "number_of_units"
    ]

    def __init__(self, input_path: str, output_path: str):

        self.input_path = Path(input_path)
        self.output_path = Path(output_path)
        self.data = None

    def load_data(self):
        """Load the preprocessed claims dataset."""

        logger.info("Loading preprocessed claims dataset")

        if not self.input_path.exists():
            raise FileNotFoundError(
                f"Input dataset not found: {self.input_path}"
            )

        self.data = pd.read_csv(self.input_path)

        if self.data.empty:
            raise ValueError("Input dataset is empty")

        logger.info(
            "Dataset loaded successfully: %s records",
            len(self.data)
        )

    def validate_columns(self):
        """Validate required columns."""

        logger.info("Validating required columns")

        missing_columns = [
            column
            for column in self.REQUIRED_COLUMNS
            if column not in self.data.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {missing_columns}"
            )

        logger.info("Required columns validated successfully")

    def create_features(self):
        """Create new features from existing claim data."""

        logger.info("Starting feature engineering")

        # Convert date columns into datetime format
        self.data["service_date"] = pd.to_datetime(
            self.data["service_date"],
            errors="coerce"
        )

        self.data["submission_date"] = pd.to_datetime(
            self.data["submission_date"],
            errors="coerce"
        )

        # Check for invalid dates
        if self.data[
            ["service_date", "submission_date"]
        ].isnull().any().any():
            raise ValueError("Invalid dates found in dataset")

        # Validate number of units
        if (self.data["number_of_units"] <= 0).any():
            raise ValueError("Number of units must be positive")

        # Feature 1: Billing amount per unit
        self.data["billing_per_unit"] = (
            self.data["billed_amount"]
            / self.data["number_of_units"]
        )

        # Feature 2: Days between service and submission
        self.data["submission_delay_days"] = (
            self.data["submission_date"]
            - self.data["service_date"]
        ).dt.days

        # Feature 3: Month of service
        self.data["service_month"] = (
            self.data["service_date"].dt.month
        )

        # Feature 4: Day of the week
        # Monday = 0, Sunday = 6
        self.data["service_day_of_week"] = (
            self.data["service_date"].dt.day_of_week
        )

        logger.info("Feature engineering completed")

    def save_features(self):
        """Save the dataset containing engineered features."""

        self.output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.data.to_csv(
            self.output_path,
            index=False
        )

        logger.info(
            "Feature dataset saved successfully: %s",
            self.output_path
        )

    def display_summary(self):
        """Display feature engineering results."""

        print("\n========== FEATURE ENGINEERING SUMMARY ==========")

        print("Total records:", len(self.data))
        print("Total columns:", len(self.data.columns))

        print("\nNewly created features:")

        new_features = [
            "billing_per_unit",
            "submission_delay_days",
            "service_month",
            "service_day_of_week"
        ]

        print(self.data[new_features].head(10))

        print("\nUpdated dataset columns:")
        print(self.data.columns.tolist())


def main():

    feature_engineer = ClaimsFeatureEngineer(
        input_path="data/processed/cleaned_healthcare_claims.csv",
        output_path="data/processed/healthcare_claims_features.csv"
    )

    feature_engineer.load_data()
    feature_engineer.validate_columns()
    feature_engineer.create_features()
    feature_engineer.save_features()
    feature_engineer.display_summary()


if __name__ == "__main__":
    main()
