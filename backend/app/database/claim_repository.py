
from backend.app.database.connect_db import create_database_connection


# Function 1: Retrieve all claims
def get_all_claims():

    connection = create_database_connection()

    if connection is None:
        return None

    db_tool = None

    try:
        db_tool = connection.cursor(dictionary=True)

        query = "SELECT * FROM claims"
        db_tool.execute(query)

        claims = db_tool.fetchall()

        return claims

    except Exception as e:
        print("Error retrieving claims:", e)
        return None

    finally:
        if db_tool is not None:
            db_tool.close()

        if connection.is_connected():
            connection.close()


# Function 2: Insert a new claim
def insert_claim(claim_data):

    connection = create_database_connection()

    if connection is None:
        return False

    db_tool = None

    try:
        db_tool = connection.cursor()

        query = """
        INSERT INTO claims (
            claim_id,
            patient_ref,
            provider_ref,
            service_date,
            diagnosis_code,
            procedure_code,
            billed_amount,
            number_of_units,
            submission_date,
            fraud_flag
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            claim_data["claim_id"],
            claim_data["patient_ref"],
            claim_data["provider_ref"],
            claim_data["service_date"],
            claim_data["diagnosis_code"],
            claim_data["procedure_code"],
            claim_data["billed_amount"],
            claim_data["number_of_units"],
            claim_data["submission_date"],
            claim_data.get("fraud_flag")
        )

        db_tool.execute(query, values)
        connection.commit()

        print("Claim inserted successfully!")
        return True

    except Exception as e:
        connection.rollback()
        print("Error inserting claim:", e)
        return False

    finally:
        if db_tool is not None:
            db_tool.close()

        if connection.is_connected():
            connection.close()


# Function 3: Retrieve a claim using claim ID
def get_claim_by_id(claim_id):

    connection = create_database_connection()

    if connection is None:
        return None

    db_tool = None

    try:
        db_tool = connection.cursor(dictionary=True)

        query = "SELECT * FROM claims WHERE claim_id = %s"
        db_tool.execute(query, (claim_id,))

        claim = db_tool.fetchone()

        return claim

    except Exception as e:
        print("Error retrieving claim:", e)
        return None

    finally:
        if db_tool is not None:
            db_tool.close()

        if connection.is_connected():
            connection.close()


# Function 4: Update claim billed amount
def update_claim_amount(claim_id, new_amount):

    connection = create_database_connection()

    if connection is None:
        return False

    db_tool = None

    try:
        db_tool = connection.cursor()

        query = """
        UPDATE claims
        SET billed_amount = %s
        WHERE claim_id = %s
        """

        values = (new_amount, claim_id)

        db_tool.execute(query, values)

        if db_tool.rowcount > 0:
            connection.commit()
            print("Claim updated successfully!")
            return True

        connection.rollback()
        print("No claim found or no changes made.")
        return False

    except Exception as e:
        connection.rollback()
        print("Error updating claim:", e)
        return False

    finally:
        if db_tool is not None:
            db_tool.close()

        if connection.is_connected():
            connection.close()


# Function 5: Delete a claim
def delete_claim(claim_id):

    connection = create_database_connection()

    if connection is None:
        return False

    db_tool = None

    try:
        db_tool = connection.cursor()

        query = "DELETE FROM claims WHERE claim_id = %s"
        db_tool.execute(query, (claim_id,))

        if db_tool.rowcount > 0:
            connection.commit()
            print("Claim deleted successfully!")
            return True

        connection.rollback()
        print("Claim not found.")
        return False

    except Exception as e:
        connection.rollback()
        print("Error deleting claim:", e)
        return False

    finally:
        if db_tool is not None:
            db_tool.close()

        if connection.is_connected():
            connection.close()


# Function 6: Save prediction results
def save_prediction(claim_id, predicted_label, risk_score, model_name):

    connection = create_database_connection()

    if connection is None:
        return False

    db_tool = None

    try:
        db_tool = connection.cursor()

        query = """
        INSERT INTO prediction_results (
            claim_id,
            predicted_label,
            risk_score,
            model_name
        )
        VALUES (%s, %s, %s, %s)
        """

        values = (
            claim_id,
            predicted_label,
            risk_score,
            model_name
        )

        db_tool.execute(query, values)
        connection.commit()

        print("Prediction saved successfully!")
        return True

    except Exception as e:
        connection.rollback()
        print("Error saving prediction:", e)
        return False

    finally:
        if db_tool is not None:
            db_tool.close()

        if connection.is_connected():
            connection.close()


# Function 7: Retrieve prediction history for a claim
def get_predictions_by_claim_id(claim_id):

    connection = create_database_connection()

    if connection is None:
        return None

    db_tool = None

    try:
        db_tool = connection.cursor(dictionary=True)

        query = """
        SELECT *
        FROM prediction_results
        WHERE claim_id = %s
        ORDER BY prediction_date DESC
        """

        db_tool.execute(query, (claim_id,))
        predictions = db_tool.fetchall()

        return predictions

    except Exception as e:
        print("Error retrieving prediction history:", e)
        return None

    finally:
        if db_tool is not None:
            db_tool.close()

        if connection.is_connected():
            connection.close()


# Function 8: Save review action
def save_review_action(claim_id, review_status, reviewer_comments):

    connection = create_database_connection()

    if connection is None:
        return False

    db_tool = None

    try:
        db_tool = connection.cursor()

        query = """
        INSERT INTO review_actions (
            claim_id,
            review_status,
            reviewer_comments
        )
        VALUES (%s, %s, %s)
        """

        values = (
            claim_id,
            review_status,
            reviewer_comments
        )

        db_tool.execute(query, values)
        connection.commit()

        print("Review action saved successfully!")
        return True

    except Exception as e:
        connection.rollback()
        print("Error saving review action:", e)
        return False

    finally:
        if db_tool is not None:
            db_tool.close()

        if connection.is_connected():
            connection.close()


# Function 9: Retrieve review history for a claim
def get_review_actions_by_claim_id(claim_id):

    connection = create_database_connection()

    if connection is None:
        return None

    db_tool = None

    try:
        db_tool = connection.cursor(dictionary=True)

        query = """
        SELECT *
        FROM review_actions
        WHERE claim_id = %s
        ORDER BY review_date DESC
        """

        db_tool.execute(query, (claim_id,))

        review_history = db_tool.fetchall()

        return review_history

    except Exception as e:
        print("Error retrieving review history:", e)
        return None

    finally:
        if db_tool is not None:
            db_tool.close()

        if connection.is_connected():
            connection.close()


# Main execution block
if __name__ == "__main__":

    print("\nTesting prediction storage...\n")

    result = save_prediction(
        claim_id="CLM10001",
        predicted_label=1,
        risk_score=82.04,
        model_name="Random Forest"
    )

    print("Prediction storage result:", result)
    print("\nTesting completed.")
