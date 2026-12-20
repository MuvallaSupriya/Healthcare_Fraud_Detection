
import logging
import pandas as pd
import joblib

from pathlib import Path

from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


class RandomForestTrainer:

    def __init__(self):

        self.project_root = Path(__file__).resolve().parent.parent

        self.data_path = (
            self.project_root / "data" / "processed" / "ml_data"
        )

        self.model_path = (
            self.project_root / "models" / "random_forest.pkl"
        )

        self.model = None

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )

        self.logger = logging.getLogger(__name__)

    def load_data(self):

        self.logger.info("Loading training and testing datasets")

        X_train = pd.read_csv(self.data_path / "X_train.csv")
        X_test = pd.read_csv(self.data_path / "X_test.csv")

        y_train = pd.read_csv(
            self.data_path / "y_train.csv"
        ).squeeze("columns")

        y_test = pd.read_csv(
            self.data_path / "y_test.csv"
        ).squeeze("columns")

        self.logger.info("Datasets loaded successfully")

        return X_train, X_test, y_train, y_test

    def build_model(self):

        self.logger.info("Building Random Forest model")

        self.model = RandomForestClassifier(
            n_estimators=200,
            max_depth=10,
            min_samples_split=5,
            min_samples_leaf=2,
            class_weight="balanced",
            random_state=42,
            n_jobs=-1
        )

        self.logger.info("Random Forest model created successfully")

    def train_model(self, X_train, y_train):

        self.logger.info("Training Random Forest model")

        self.model.fit(X_train, y_train)

        self.logger.info("Model training completed")

    def evaluate_model(self, X_test, y_test):

        self.logger.info("Evaluating Random Forest model")

        predictions = self.model.predict(X_test)

        accuracy = accuracy_score(y_test, predictions)
        precision = precision_score(
            y_test, predictions, zero_division=0
        )
        recall = recall_score(
            y_test, predictions, zero_division=0
        )
        f1 = f1_score(
            y_test, predictions, zero_division=0
        )

        print("\n========== RANDOM FOREST EVALUATION ==========")

        print(f"Accuracy  : {accuracy:.4f}")
        print(f"Precision : {precision:.4f}")
        print(f"Recall    : {recall:.4f}")
        print(f"F1 Score  : {f1:.4f}")

        print("\nConfusion Matrix:")
        print(confusion_matrix(y_test, predictions))

        print("\nClassification Report:")
        print(
            classification_report(
                y_test,
                predictions,
                zero_division=0
            )
        )

        importance = pd.DataFrame({
            "feature": X_test.columns,
            "importance": self.model.feature_importances_
        })

        importance = importance.sort_values(
            by="importance",
            ascending=False
        )

        print("\nTop 10 Important Features:")
        print(importance.head(10).to_string(index=False))

    def save_model(self):

        self.logger.info("Saving Random Forest model")

        self.model_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        joblib.dump(self.model, self.model_path)

        self.logger.info(
            f"Model saved at: {self.model_path}"
        )

    def run(self):

        X_train, X_test, y_train, y_test = self.load_data()

        self.build_model()

        self.train_model(X_train, y_train)

        self.evaluate_model(X_test, y_test)

        self.save_model()


if __name__ == "__main__":

    trainer = RandomForestTrainer()

    trainer.run()
