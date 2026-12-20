
# Healthcare Fraud Detection and Risk Analysis System

## 1. Project Overview

This project analyzes healthcare insurance claims and identifies potentially suspicious billing patterns using Machine Learning.

The system helps prioritize claims for human review. It does not automatically confirm fraud.

## 2. Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- Random Forest
- Isolation Forest
- MySQL
- FastAPI
- Streamlit
- Plotly
- Pytest

## 3. System Architecture

1. Healthcare claims are generated or submitted through CSV.
2. Data is cleaned and validated.
3. Features are created from claim information.
4. Machine Learning models analyze claims.
5. Prediction results are stored in MySQL.
6. FastAPI exposes claim and prediction APIs.
7. Reviewers can record review actions.
8. Streamlit displays analytics and prediction history.

## 4. Database Tables

### Claims
Stores healthcare claim information.

### Prediction Results
Stores ML predictions and risk scores.

### Review Actions
Stores reviewer comments and review history.

## 5. Machine Learning Models

- Logistic Regression
- Random Forest
- Isolation Forest

Random Forest was selected as the leading baseline based on its evaluation results on the synthetic dataset.

## 6. Testing

- Repository unit testing using Pytest.
- API testing using FastAPI TestClient.
- Integration testing across database, ML prediction, APIs, and review workflow.

## 7. Important Note

The dataset is synthetic and designed for learning and demonstration. Model predictions are risk indicators, not proof of actual healthcare fraud.
