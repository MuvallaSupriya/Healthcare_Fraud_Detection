
import pandas as pd
import joblib

from sklearn.ensemble import IsolationForest
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


class IsolationForestTrainer:

    def __init__(self):
        self.model = IsolationForest(
            n_estimators=200,
            contamination=0.055,
            random_state=42,
            n_jobs=-1
        )

    def load_data(self):

        print("Loading training and testing datasets...")

        self.X_train = pd.read_csv(
            "data/processed/ml_data/X_train.csv"
        )

        self.X_test = pd.read_csv(
            "data/processed/ml_data/X_test.csv"
        )

        self.y_test = pd.read_csv(
            "data/processed/ml_data/y_test.csv"
        ).squeeze()

        print("Datasets loaded successfully.")

        print("Training features shape:", self.X_train.shape)
        print("Testing features shape:", self.X_test.shape)

    def train_model(self):

        print("\nTraining Isolation Forest model...")

        # Unsupervised learning:
        # We train using X_train only.
        # We do NOT provide fraud labels to the model.

        self.model.fit(self.X_train)

        print("Model training completed.")

    def evaluate_model(self):

        print("\nEvaluating Isolation Forest model...")

        # Isolation Forest returns:
        #  1  = Normal
        # -1  = Anomaly

        predictions = self.model.predict(self.X_test)

        # Convert predictions into our project labels:
        #  0 = Normal
        #  1 = Suspicious

        predictions = pd.Series(predictions).map({
            1: 0,
            -1: 1
        })

        accuracy = accuracy_score(self.y_test, predictions)
        precision = precision_score(
            self.y_test, predictions, zero_division=0
        )
        recall = recall_score(
            self.y_test, predictions, zero_division=0
        )
        f1 = f1_score(
            self.y_test, predictions, zero_division=0
        )

        print("\n========== ISOLATION FOREST RESULTS ==========")

        print(f"Accuracy:  {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall:    {recall:.4f}")
        print(f"F1 Score:  {f1:.4f}")

        print("\nConfusion Matrix:")
        print(confusion_matrix(self.y_test, predictions))

        print("\nClassification Report:")
        print(
            classification_report(
                self.y_test,
                predictions,
                zero_division=0
            )
        )

    def save_model(self):

        joblib.dump(
            self.model,
            "models/isolation_forest.pkl"
        )

        print("\nModel saved successfully!")
        print("Location: models/isolation_forest.pkl")


if __name__ == "__main__":

    trainer = IsolationForestTrainer()

    trainer.load_data()
    trainer.train_model()
    trainer.evaluate_model()
    trainer.save_model()
