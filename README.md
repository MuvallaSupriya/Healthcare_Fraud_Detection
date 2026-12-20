# Healthcare Fraud Detection and Risk Analysis System

## Project Overview

The Healthcare Fraud Detection and Risk Analysis System is a Machine Learning-based application designed to identify potentially suspicious patterns in healthcare insurance claims.

The system analyzes claim information, generates risk predictions, stores prediction history, and provides a dashboard for monitoring claims and supporting human review.

**Important:** The system identifies risk indicators. It does not automatically confirm healthcare fraud.

## Project Objectives

- Analyze healthcare insurance claim data.
- Identify potentially suspicious billing patterns.
- Apply Machine Learning algorithms for risk prediction.
- Store claims and prediction results in MySQL.
- Provide REST APIs using FastAPI.
- Display claim analytics through a Streamlit dashboard.
- Maintain reviewer actions and historical records.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Models | Logistic Regression, Random Forest, Isolation Forest |
| Database | MySQL |
| Backend | FastAPI |
| Frontend | Streamlit |
| Visualization | Plotly |
| Testing | Pytest, HTTPX |
| Model Storage | Joblib |

## Machine Learning Models

Three models were developed and evaluated:

1. Logistic Regression
2. Random Forest
3. Isolation Forest

Random Forest was selected as the leading baseline based on its F1-score and overall balance of evaluation metrics on the synthetic dataset.

### Random Forest Evaluation

| Metric | Result |
|---|---:|
| Accuracy | 95.70% |
| Precision | 60.71% |
| Recall | 61.82% |
| F1-score | 61.26% |

These results are based on synthetic development data and should not be interpreted as real-world fraud detection performance.

## System Workflow

1. Generate healthcare claims data.
2. Clean and validate the dataset.
3. Perform exploratory data analysis.
4. Engineer relevant features.
5. Prepare training and testing datasets.
6. Train and evaluate Machine Learning models.
7. Generate predictions for new claims.
8. Store claims and predictions in MySQL.
9. Expose functionality through FastAPI.
10. Record reviewer actions.
11. Display analytics and prediction history using Streamlit.

## Database Design

The application uses three main MySQL tables:

- **claims:** Stores healthcare claim information.
- **prediction_results:** Stores prediction labels, risk scores, and model details.
- **review_actions:** Stores reviewer comments and review history.

Foreign keys connect prediction and review records to their corresponding claims.

## Project Structure

```text
Healthcare_Fraud_Detection/
│
├── backend/
│   └── app/
│       ├── api/
│       ├── core/
│       ├── database/
│       ├── models/
│       ├── schemas/
│       ├── services/
│       └── utils/
│
├── frontend/
│   ├── dashboard.py
│   └── pages/
│
├── ml/
├── data/
│   ├── raw/
│   ├── processed/
│   └── scripts/
│
├── models/
├── tests/
├── docs/
├── requirements.txt
├── .env.example
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Healthcare_Fraud_Detection
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure MySQL

Create the database:

```sql
CREATE DATABASE healthcare_fraud_detection;
```

Create the required tables using the SQL schema documented for this project.

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=healthcare_fraud_detection
```

Never commit your actual `.env` file to GitHub.

### 6. Start FastAPI

```bash
uvicorn backend.app.main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### 7. Start Streamlit

Open another terminal and run:

```bash
streamlit run frontend/dashboard.py
```

Dashboard:

http://localhost:8501

## Testing

Run all project tests:

```bash
python -m pytest tests/ -v
```

The test suite covers:

- Database repository functions.
- Claim API endpoints.
- Prediction API endpoints.
- Review API endpoints.
- Input validation.
- Complete claim workflow integration.

## Key Features

- Healthcare claim analysis.
- ML-based suspicious claim prediction.
- Risk score generation.
- MySQL database integration.
- REST API development.
- Prediction history tracking.
- Reviewer action tracking.
- Interactive analytics dashboard.
- Automated testing.

## Future Improvements

- Improve model performance using realistic, verified datasets.
- Introduce model version tracking.
- Add authentication and role-based access.
- Improve prediction preprocessing with a saved ML pipeline.
- Add advanced provider-level anomaly detection.
- Improve audit and reviewer management.

## Disclaimer

This project uses synthetic healthcare claims data for educational and demonstration purposes. Model outputs are risk indicators and must not be treated as confirmed fraud. Real-world deployment requires validated data, appropriate privacy controls, and human investigation.

## Author

Healthcare Fraud Detection and Risk Analysis System

Developed using Python, Machine Learning, MySQL, FastAPI, and Streamlit.