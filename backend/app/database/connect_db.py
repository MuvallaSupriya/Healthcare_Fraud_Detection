
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os

# Load database settings from .env
load_dotenv()

# Create database connection function
def create_database_connection():

    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        if connection.is_connected():
            print("Successfully connected to MySQL database!")

        return connection

    except Error as e:
        print("Error while connecting to MySQL:", e)
        return None


# Execute this section when the file runs directly
if __name__ == "__main__":

    connection = create_database_connection()

    if connection and connection.is_connected():
        connection.close()
        print("MySQL connection closed.")
