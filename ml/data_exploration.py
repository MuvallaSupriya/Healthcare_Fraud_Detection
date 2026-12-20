
"""
Healthcare Fraud Detection System
Module: Data Exploration
Purpose: Load, validate, and analyze healthcare claims data.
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


class ClaimsDataExplorer:
    """
    Handles data loading and exploratory analysis
    for healthcare insurance claims.
    """

    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.data = None

    def load_data(self):
        """Load the healthcare claims CSV file."""

        try:
            logger.info("Loading healthcare claims dataset")

            if not self.file_path.exists():
                raise FileNotFoundError(
                    f"Dataset not found: {self.file_path}"
                )

            self.data = pd.read_csv(self.file_path)

            if self.data.empty:
                raise ValueError("Dataset is empty")

            logger.info(
                "Dataset loaded successfully. Total records: %s",
                len(self.data)
            )

            return self.data

        except (FileNotFoundError, ValueError):
            logger.exception("Unable to load dataset")
            raise

    def get_dataset_overview(self):
        """Generate a summary of the dataset."""

        if self.data is None:
            raise RuntimeError("Load the dataset first")

        logger.info("Generating dataset overview")

        overview = {
            "total_records": len(self.data),
            "total_columns": len(self.data.columns),
            "column_names": self.data.columns.tolist(),
            "missing_values": self.data.isnull().sum().to_dict(),
            "duplicate_records": int(self.data.duplicated().sum())
        }

        return overview

    def analyze_claims(self):
        """Analyze claim labels and billing amounts."""

        if self.data is None:
            raise RuntimeError("Load the dataset first")

        required_columns = {"fraud_flag", "billed_amount"}

        if not required_columns.issubset(self.data.columns):
            raise ValueError("Required claim columns are missing")

        logger.info("Analyzing healthcare claims")

        label_distribution = (
            self.data["fraud_flag"].value_counts().to_dict()
        )

        average_billing = (
            self.data.groupby("fraud_flag")["billed_amount"].mean()
        )

        billing_summary = self.data["billed_amount"].describe()

        return {
            "label_distribution": label_distribution,
            "average_billing": average_billing.to_dict(),
            "billing_summary": billing_summary.to_dict()
        }

    def display_results(self):
        """Display the dataset overview and analysis."""

        overview = self.get_dataset_overview()
        analysis = self.analyze_claims()

        print("\n========== DATASET OVERVIEW ==========")

        for key, value in overview.items():
            print(f"{key}: {value}")

        print("\n========== CLAIM ANALYSIS ==========")

        for key, value in analysis.items():
            print(f"{key}: {value}")


def main():
    """Main execution function."""

    explorer = ClaimsDataExplorer(
        "data/raw/healthcare_claims.csv"
    )

    explorer.load_data()
    explorer.display_results()


if __name__ == "__main__":
    main()
