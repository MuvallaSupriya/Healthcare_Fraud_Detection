
"""
Healthcare Fraud Detection System
Module: Data Preprocessing

Purpose:
1. Load raw healthcare claims data.
2. Validate required columns.
3. Validate data types and values.
4. Check missing values and duplicates.
5. Prepare and save processed data.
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


class ClaimsDataPreprocessor:

    REQUIRED_COLUMNS = [
        "claim_id",
        "patient_ref",
        "provider_ref",
        "service_date",
        "diagnosis_code",
        "procedure_code",
        "billed_amount",
        "number_of_units",
        "submission_date",
        "fraud_flag"
    ]

    def __init__(self, input_path: str, output_path: str):

        self.input_path = Path(input_path)
        self.output_path = Path(output_path)
        self.data = None

    def load_data(self):
        """Load raw healthcare claims data."""

        logger.info("Loading raw healthcare claims dataset")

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
        """Check whether all required columns exist."""

        logger.info("Validating dataset columns")

        missing_columns = [
            column
            for column in self.REQUIRED_COLUMNS
            if column not in self.data.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {missing_columns}"
            )

        logger.info("All required columns are available")

    def clean_data(self):
        """Clean and validate healthcare claims data."""

        logger.info("Starting data cleaning")

        initial_records = len(self.data)

        # Remove exact duplicate rows
        self.data = self.data.drop_duplicates()

        # Remove records missing critical information
        critical_columns = [
            "claim_id",
            "patient_ref",
            "provider_ref",
            "service_date",
            "procedure_code",
            "billed_amount",
            "number_of_units",
            "submission_date",
            "fraud_flag"
        ]

        self.data = self.data.dropna(
            subset=critical_columns
        )

        # Convert date columns
        self.data["service_date"] = pd.to_datetime(
            self.data["service_date"],
            errors="coerce"
        )

        self.data["submission_date"] = pd.to_datetime(
            self.data["submission_date"],
            errors="coerce"
        )
        # Convert medical codes into categorical string types
        self.data["diagnosis_code"] = (
            self.data["diagnosis_code"].astype("string")
)

        self.data["procedure_code"] = (
            self.data["procedure_code"].astype("string")
)

        # Convert numerical columns
        self.data["billed_amount"] = pd.to_numeric(
            self.data["billed_amount"],
            errors="coerce"
        )

        self.data["number_of_units"] = pd.to_numeric(
            self.data["number_of_units"],
            errors="coerce"
        )

        self.data["fraud_flag"] = pd.to_numeric(
            self.data["fraud_flag"],
            errors="coerce"
        )

        # Remove records with invalid critical values
        self.data = self.data.dropna(
            subset=[
                "service_date",
                "submission_date",
                "billed_amount",
                "number_of_units",
                "fraud_flag"
            ]
        )

        logger.info(
            "Records before cleaning: %s",
            initial_records
        )

        logger.info(
            "Records after cleaning: %s",
            len(self.data)
        )

    def validate_values(self):
        """Validate business-related claim values."""

        logger.info("Validating claim values")

        if (self.data["billed_amount"] <= 0).any():
            raise ValueError(
                "Invalid billing amount found"
            )

        if (self.data["number_of_units"] <= 0).any():
            raise ValueError(
                "Invalid number of units found"
            )

        if not self.data["fraud_flag"].isin([0, 1]).all():
            raise ValueError(
                "Fraud flag must contain only 0 or 1"
            )

        if (
            self.data["submission_date"]
            < self.data["service_date"]
        ).any():
            raise ValueError(
                "Submission date cannot be before service date"
            )

        if self.data["claim_id"].duplicated().any():
            raise ValueError(
                "Duplicate claim IDs found"
            )

        logger.info("Claim value validation completed")

    def save_processed_data(self):
        """Save cleaned data to the processed folder."""

        self.output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.data.to_csv(
            self.output_path,
            index=False
        )

        logger.info(
            "Processed dataset saved successfully: %s",
            self.output_path
        )

    def display_summary(self):
        """Display preprocessing summary."""

        print("\n========== PREPROCESSING SUMMARY ==========")

        print("Total records:", len(self.data))
        print("Total columns:", len(self.data.columns))

        print("\nMissing values:")
        print(self.data.isnull().sum())

        print("\nDuplicate records:")
        print(self.data.duplicated().sum())

        print("\nData types:")
        print(self.data.dtypes)


def main():

    preprocessor = ClaimsDataPreprocessor(
        input_path="data/raw/healthcare_claims.csv",
        output_path="data/processed/cleaned_healthcare_claims.csv"
    )

    preprocessor.load_data()
    preprocessor.validate_columns()
    preprocessor.clean_data()
    preprocessor.validate_values()
    preprocessor.save_processed_data()
    preprocessor.display_summary()


if __name__ == "__main__":
    main()
