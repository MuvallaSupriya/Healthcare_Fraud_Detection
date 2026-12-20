
"""
Healthcare Fraud Detection System
Module: Machine Learning Data Preparation

Purpose:
1. Load feature-engineered claims data.
2. Separate input features and target.
3. Encode categorical columns.
4. Split data into training and testing datasets.
"""

import logging
from pathlib import Path

import pandas as pd
from sklearn.model_selection import train_test_split


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


class MLDataPreparer:

    def __init__(self, input_path, output_dir):
        self.input_path = Path(input_path)
        self.output_dir = Path(output_dir)

        self.data = None
        self.X = None
        self.y = None

        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None

    def load_data(self):
        logger.info("Loading feature-engineered dataset")

        if not self.input_path.exists():
            raise FileNotFoundError(
                f"Dataset not found: {self.input_path}"
            )

        self.data = pd.read_csv(self.input_path)

        if self.data.empty:
            raise ValueError("Dataset is empty")

        logger.info(
            "Dataset loaded successfully: %s records",
            len(self.data)
        )

    def prepare_features(self):
        logger.info("Separating input features and target")

        required_columns = [
            "billed_amount",
            "number_of_units",
            "diagnosis_code",
            "procedure_code",
            "billing_per_unit",
            "submission_delay_days",
            "service_month",
            "service_day_of_week",
            "fraud_flag"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in self.data.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Missing columns: {missing_columns}"
            )

        # X contains input features.
        self.X = self.data.drop(
            columns=[
                "claim_id",
                "patient_ref",
                "provider_ref",
                "service_date",
                "submission_date",
                "fraud_flag"
            ]
        )

        # y contains the target.
        self.y = self.data["fraud_flag"]

        # Treat medical codes as categories.
        self.X["diagnosis_code"] = (
            self.X["diagnosis_code"].astype(str)
        )

        self.X["procedure_code"] = (
            self.X["procedure_code"].astype(str)
        )

        logger.info("Input features and target prepared")

    def split_data(self):
        logger.info("Splitting data into training and testing sets")

        self.X_train, self.X_test, self.y_train, self.y_test = (
            train_test_split(
                self.X,
                self.y,
                test_size=0.20,
                random_state=42,
                stratify=self.y
            )
        )

        logger.info(
            "Training records: %s",
            len(self.X_train)
        )

        logger.info(
            "Testing records: %s",
            len(self.X_test)
        )

    def encode_features(self):
        logger.info("Encoding categorical features")

        # Learn categories from training data.
        self.X_train = pd.get_dummies(
            self.X_train,
            columns=["diagnosis_code", "procedure_code"],
            dtype=int
        )

        # Apply the same feature columns to test data.
        self.X_train, self.X_test = self.X_train.align(
            self.X_test,
            join="left",
            axis=1,
            fill_value=0
        )

        logger.info("Categorical encoding completed")

    def save_data(self):
        self.output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        self.X_train.to_csv(
            self.output_dir / "X_train.csv",
            index=False
        )

        self.X_test.to_csv(
            self.output_dir / "X_test.csv",
            index=False
        )

        self.y_train.to_csv(
            self.output_dir / "y_train.csv",
            index=False
        )

        self.y_test.to_csv(
            self.output_dir / "y_test.csv",
            index=False
        )

        logger.info("Training and testing datasets saved")

    def display_summary(self):
        print("\n========== ML DATA PREPARATION SUMMARY ==========")

        print("Original records:", len(self.data))
        print("Training records:", len(self.X_train))
        print("Testing records:", len(self.X_test))

        print("\nTraining feature shape:", self.X_train.shape)
        print("Testing feature shape:", self.X_test.shape)

        print("\nTraining target distribution:")
        print(self.y_train.value_counts())

        print("\nTesting target distribution:")
        print(self.y_test.value_counts())

        print("\nEncoded feature columns:")
        print(self.X_train.columns.tolist())


def main():

    preparer = MLDataPreparer(
        input_path="data/processed/healthcare_claims_features.csv",
        output_dir="data/processed/ml_data"
    )

    preparer.load_data()
    preparer.prepare_features()
    preparer.split_data()
    preparer.encode_features()
    preparer.save_data()
    preparer.display_summary()


if __name__ == "__main__":
    main()
