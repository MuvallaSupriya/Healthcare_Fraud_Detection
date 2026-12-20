
"""
Healthcare Fraud Detection and Risk Analysis System
Day 9: Improved Synthetic Claims Dataset Generator
"""

import pandas as pd
import numpy as np


class HealthcareClaimsGenerator:

    def __init__(self, num_claims=5000, random_state=42):

        self.num_claims = num_claims
        self.rng = np.random.default_rng(random_state)

    # ------------------------------------------------
    # STEP 1: Generate normal healthcare claims
    # ------------------------------------------------

    def generate_base_data(self):

        claims = pd.DataFrame({

            "claim_id": [
                f"CLM{i:05d}"
                for i in range(1, self.num_claims + 1)
            ],

            "patient_ref": self.rng.choice(
                [f"PAT{i:04d}" for i in range(1, 1001)],
                self.num_claims
            ),

            "provider_ref": self.rng.choice(
                [f"PRV{i:03d}" for i in range(1, 101)],
                self.num_claims
            ),

            "service_date": pd.to_datetime(
                self.rng.choice(
                    pd.date_range("2026-01-01", "2026-06-30"),
                    self.num_claims
                )
            ),

            "diagnosis_code": self.rng.choice(
                ["M54.5", "J06.9", "E11.9", "I10", "M25.5"],
                self.num_claims
            ),

            "procedure_code": self.rng.choice(
                ["99213", "99214", "97110", "93000", "80053"],
                self.num_claims
            ),

            "billed_amount": self.rng.integers(
                500, 15001, self.num_claims
            ),

            "number_of_units": self.rng.integers(
                1, 7, self.num_claims
            )
        })

        # Submission date should be 1 to 15 days
        # after the service date.

        claims["submission_date"] = (
            claims["service_date"]
            + pd.to_timedelta(
                self.rng.integers(
                    1, 16, self.num_claims
                ),
                unit="D"
            )
        )

        return claims

    # ------------------------------------------------
    # STEP 2: Introduce simulated risk patterns
    # ------------------------------------------------

    def introduce_risk_patterns(self, claims):

        risk_indices = self.rng.choice(
            claims.index,
            size=400,
            replace=False
        )

        # Pattern 1: Unusually high billing

        high_billing_indices = risk_indices[:100]

        claims.loc[
            high_billing_indices, "billed_amount"
        ] = self.rng.integers(
            15000,
            30001,
            len(high_billing_indices)
        )

        # Pattern 2: Unusually high number of units

        high_unit_indices = risk_indices[100:200]

        claims.loc[
            high_unit_indices, "number_of_units"
        ] = self.rng.integers(
            7,
            13,
            len(high_unit_indices)
        )

        # Pattern 3: Unusual billing per unit

        unusual_billing_indices = risk_indices[200:300]

        claims.loc[
            unusual_billing_indices, "billed_amount"
        ] = self.rng.integers(
            10000,
            25001,
            len(unusual_billing_indices)
        )

        claims.loc[
            unusual_billing_indices, "number_of_units"
        ] = self.rng.integers(
            1,
            3,
            len(unusual_billing_indices)
        )

        # Pattern 4: Potential duplicate claims

        duplicate_indices = risk_indices[300:400]

        duplicate_source_indices = self.rng.choice(
            claims.index.difference(duplicate_indices),
            size=len(duplicate_indices),
            replace=False
        )

        duplicate_columns = [
            "patient_ref",
            "provider_ref",
            "service_date",
            "diagnosis_code",
            "procedure_code"
        ]

        # Copy details from existing claims

        claims.loc[
            duplicate_indices, duplicate_columns
        ] = claims.loc[
            duplicate_source_indices, duplicate_columns
        ].to_numpy()

        # IMPORTANT:
        # Recalculate submission dates after copying
        # the service dates.

        claims.loc[
            duplicate_indices, "submission_date"
        ] = (
            claims.loc[
                duplicate_indices, "service_date"
            ]
            + pd.to_timedelta(
                self.rng.integers(
                    1,
                    16,
                    len(duplicate_indices)
                ),
                unit="D"
            )
        )

        return claims, risk_indices

    # ------------------------------------------------
    # STEP 3: Assign simulated labels
    # ------------------------------------------------

    def assign_simulated_labels(self, claims, risk_indices):

        claims["fraud_flag"] = 0

        # Select 250 claims from the 400 claims
        # containing simulated risk patterns.

        positive_indices = self.rng.choice(
            risk_indices,
            size=250,
            replace=False
        )

        claims.loc[
            positive_indices, "fraud_flag"
        ] = 1

        # Add 25 positive labels outside the
        # selected risk-pattern group.

        normal_indices = claims.index.difference(
            risk_indices
        )

        noisy_positive_indices = self.rng.choice(
            normal_indices,
            size=25,
            replace=False
        )

        claims.loc[
            noisy_positive_indices, "fraud_flag"
        ] = 1

        return claims

    # ------------------------------------------------
    # STEP 4: Validate generated data
    # ------------------------------------------------

    def validate_data(self, claims):

        print("\n========== DATA VALIDATION ==========")

        print(
            "Missing values:",
            claims.isnull().sum().sum()
        )

        print(
            "Duplicate claim IDs:",
            claims["claim_id"].duplicated().sum()
        )

        invalid_dates = (
            claims["submission_date"]
            < claims["service_date"]
        ).sum()

        print("Invalid submission dates:", invalid_dates)

        print(
            "Duplicate claim details:",
            claims.duplicated(
                subset=[
                    "patient_ref",
                    "provider_ref",
                    "service_date",
                    "diagnosis_code",
                    "procedure_code"
                ]
            ).sum()
        )

    # ------------------------------------------------
    # STEP 5: Save generated dataset
    # ------------------------------------------------

    def save_data(self, claims):

        output_path = "data/raw/healthcare_claims.csv"

        claims.to_csv(
            output_path,
            index=False
        )

        print("\nDataset generated successfully!")

        print("Total records:", len(claims))
        print("Total columns:", len(claims.columns))

        print("\nLabel distribution:")

        print(
            claims["fraud_flag"].value_counts().sort_index()
        )

        print("\nFirst five records:")

        print(claims.head())

        print("\nDataset saved at:", output_path)

    # ------------------------------------------------
    # STEP 6: Execute complete generation process
    # ------------------------------------------------

    def run(self):

        print("Generating healthcare claims...")

        claims = self.generate_base_data()

        claims, risk_indices = self.introduce_risk_patterns(
            claims
        )

        claims = self.assign_simulated_labels(
            claims,
            risk_indices
        )

        self.validate_data(claims)

        self.save_data(claims)


# ------------------------------------------------
# MAIN PROGRAM
# ------------------------------------------------

if __name__ == "__main__":

    generator = HealthcareClaimsGenerator(
        num_claims=5000,
        random_state=42
    )

    generator.run()
