
import streamlit as st
import requests
import pandas as pd
import plotly.express as px


# 1. Dashboard Configuration
st.set_page_config(
    page_title="Healthcare Fraud Detection",
    page_icon="🏥",
    layout="wide"
)

st.title("🏥 Healthcare Fraud Detection System")
st.caption("Healthcare Claims Monitoring and Risk Analysis")

API_URL = "http://127.0.0.1:8000"


# 2. Fetch Claims from FastAPI
try:

    response = requests.get(
        f"{API_URL}/claims",
        timeout=10
    )

    if response.status_code == 200:

        data = response.json()
        df = pd.DataFrame(data["claims"])

        if df.empty:
            st.warning("No claims available in the database.")
            st.stop()

        # Convert columns into numeric values
        df["billed_amount"] = pd.to_numeric(
            df["billed_amount"],
            errors="coerce"
        )

        df["fraud_flag"] = pd.to_numeric(
            df["fraud_flag"],
            errors="coerce"
        )

        # 3. Calculate Dashboard Metrics
        total_claims = len(df)

        flagged_claims = int(
            (df["fraud_flag"] == 1).sum()
        )

        normal_claims = int(
            (df["fraud_flag"] == 0).sum()
        )

        total_billed_amount = df["billed_amount"].sum()

        average_claim_amount = df["billed_amount"].mean()

        # 4. Display Five KPI Metrics
        st.subheader("Claims Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Claims", total_claims)
        col2.metric("Normal Claims", normal_claims)
        col3.metric("Flagged Claims", flagged_claims)

        col4, col5 = st.columns(2)

        col4.metric(
            "Total Billed Amount",
            f"₹{total_billed_amount:,.2f}"
        )

        col5.metric(
            "Average Claim Amount",
            f"₹{average_claim_amount:,.2f}"
        )

        st.divider()

        # 5. Claims Analytics Charts
        st.subheader("Claims Analytics")

        chart_col1, chart_col2 = st.columns(2)

        with chart_col1:

            chart_data = pd.DataFrame({
                "Claim Type": ["Normal", "Flagged"],
                "Count": [normal_claims, flagged_claims]
            })

            pie_chart = px.pie(
                chart_data,
                names="Claim Type",
                values="Count",
                title="Normal vs Flagged Claims",
                hole=0.45
            )

            st.plotly_chart(
                pie_chart,
                use_container_width=True
            )

        with chart_col2:

            bar_chart = px.bar(
                df,
                x="claim_id",
                y="billed_amount",
                color="fraud_flag",
                title="Claim-wise Billed Amount",
                labels={
                    "claim_id": "Claim ID",
                    "billed_amount": "Billed Amount",
                    "fraud_flag": "Flagged (1) / Normal (0)"
                }
            )

            st.plotly_chart(
                bar_chart,
                use_container_width=True
            )

        st.divider()

        # 6. High-Value Claims
        st.subheader("High-Value Claims")

        high_value_df = df[
            df["billed_amount"] > average_claim_amount
        ]

        if not high_value_df.empty:

            st.dataframe(
                high_value_df[
                    [
                        "claim_id",
                        "billed_amount",
                        "number_of_units"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No high-value claims found.")

        st.divider()

        # 7. Billing Analysis by Claim Type
        st.subheader("Billing Analysis by Claim Type")

        billing_analysis = (
            df.groupby("fraud_flag")["billed_amount"]
            .mean()
            .reset_index()
        )

        billing_analysis["Claim Type"] = (
            billing_analysis["fraud_flag"].map({
                0: "Normal",
                1: "Flagged"
            })
        )

        billing_chart = px.bar(
            billing_analysis,
            x="Claim Type",
            y="billed_amount",
            color="Claim Type",
            title="Average Billed Amount by Claim Type",
            labels={
                "billed_amount": "Average Billed Amount",
                "Claim Type": "Claim Category"
            },
            text_auto=".2f"
        )

        st.plotly_chart(
            billing_chart,
            use_container_width=True
        )

        st.divider()

        # 8. Provider-wise Billing Analysis
        st.subheader("Provider-wise Billing Analysis")

        provider_analysis = (
            df.groupby("provider_ref")
            .agg(
                total_billing=("billed_amount", "sum"),
                average_billing=("billed_amount", "mean"),
                total_claims=("claim_id", "count")
            )
            .reset_index()
        )

        provider_chart = px.bar(
            provider_analysis,
            x="provider_ref",
            y="total_billing",
            color="provider_ref",
            title="Total Billing Amount by Provider",
            labels={
                "provider_ref": "Provider ID",
                "total_billing": "Total Billing Amount"
            },
            text_auto=".2f"
        )

        st.plotly_chart(
            provider_chart,
            use_container_width=True
        )

        st.subheader("Provider Billing Details")

        st.dataframe(
            provider_analysis,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # 9. Flagged Claims Review
        st.subheader("🚩 Flagged Claims Review")

        flagged_df = df[
            df["fraud_flag"] == 1
        ]

        if not flagged_df.empty:

            st.warning(
                f"{len(flagged_df)} claim(s) require attention."
            )

            st.dataframe(
                flagged_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.success("No flagged claims found.")

        st.divider()

        # 10. ML Prediction History
        st.subheader("🤖 ML Prediction History")

        claim_ids = sorted(
            df["claim_id"].dropna().astype(str).unique().tolist()
        )

        selected_claim = st.selectbox(
            "Select Claim ID to View Prediction History",
            claim_ids
        )

        if selected_claim:

            history_response = requests.get(
                f"{API_URL}/predictions/{selected_claim}",
                timeout=10
            )

            if history_response.status_code == 200:

                history_data = history_response.json()

                prediction_df = pd.DataFrame(
                    history_data["prediction_history"]
                )

                st.write(
                    f"Total Predictions: "
                    f"{history_data['total_predictions']}"
                )

                prediction_df["Prediction"] = (
                    prediction_df["predicted_label"].map({
                        0: "Normal",
                        1: "Potentially Suspicious"
                    })
                )

                prediction_df["prediction_date"] = pd.to_datetime(
                    prediction_df["prediction_date"]
                )

                st.dataframe(
                    prediction_df[
                        [
                            "prediction_id",
                            "claim_id",
                            "Prediction",
                            "risk_score",
                            "model_name",
                            "prediction_date"
                        ]
                    ],
                    use_container_width=True,
                    hide_index=True
                )

                # Show latest prediction
                latest_prediction = prediction_df.iloc[0]

                st.subheader("Latest ML Prediction")

                risk_col1, risk_col2, risk_col3 = st.columns(3)

                risk_col1.metric(
                    "Prediction",
                    latest_prediction["Prediction"]
                )

                risk_col2.metric(
                    "Risk Score",
                    f"{latest_prediction['risk_score']:.2f}%"
                )

                risk_col3.metric(
                    "Model",
                    latest_prediction["model_name"]
                )

            elif history_response.status_code == 404:

                st.info(
                    "No ML prediction history found for this claim."
                )

            else:

                st.error(
                    f"Unable to retrieve prediction history. "
                    f"Status code: {history_response.status_code}"
                )

        st.divider()

        # 11. Claim Search and Status Filter
        st.subheader("Healthcare Claims Details")

        search_claim = st.text_input(
            "Search by Claim ID"
        )

        status_filter = st.selectbox(
            "Filter by Claim Status",
            ["All", "Normal", "Flagged"]
        )

        filtered_df = df.copy()

        if search_claim:

            filtered_df = filtered_df[
                filtered_df["claim_id"].astype(str).str.contains(
                    search_claim,
                    case=False,
                    na=False
                )
            ]

        if status_filter == "Normal":

            filtered_df = filtered_df[
                filtered_df["fraud_flag"] == 0
            ]

        elif status_filter == "Flagged":

            filtered_df = filtered_df[
                filtered_df["fraud_flag"] == 1
            ]

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Note: Flagged status reflects synthetic dataset labels. "
            "ML risk predictions are model estimates and do not prove fraud."
        )

    else:

        st.error(
            f"Unable to retrieve claims. "
            f"Status code: {response.status_code}"
        )


except requests.exceptions.ConnectionError:

    st.error(
        "FastAPI is not running. Please start the backend server."
    )

except requests.exceptions.Timeout:

    st.error("The API request timed out. Please try again.")

except Exception as e:

    st.error(f"An error occurred: {e}")
