## 1. Project Objective
Develop a Python-based application that analyzes healthcare insurance claims and identifies potentially suspicious billing patterns using Machine Learning.

## 2. Business Problem
Healthcare claims may contain duplicate submissions, unusual billing amounts, and abnormal provider billing patterns. Manual identification can be time-consuming.

## 3. Proposed Solution
Build an application that validates claims, performs rule-based checks, applies Machine Learning, and generates risk indicators for human review.

## 4. Target Users
- Healthcare claims analysts
- Fraud investigation teams
- Claims management teams

## 5. Functional Requirements
- Upload healthcare claims through CSV.
- Validate uploaded records.
- Clean and preprocess claims data.
- Store claims in MySQL.
- Identify duplicate claims.
- Detect unusual billing patterns.
- Train and evaluate Machine Learning models.
- Generate claim risk indicators.
- Display results through a Streamlit dashboard.
- Provide APIs using FastAPI.

## 6. Technology Stack
- Python
- Pandas and NumPy
- Scikit-learn
- MySQL
- SQLAlchemy
- FastAPI
- Streamlit
- Plotly
- Matplotlib and Seaborn

## 7. Expected Output
- Claim risk category
- Risk score
- Suspicious pattern indicators
- Claims requiring human review
- Dashboard reports

## 8. Important Limitation
A high-risk score indicates a potentially suspicious claim.
It does not prove fraud. Final decisions require human investigation.
