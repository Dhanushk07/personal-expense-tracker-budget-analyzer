import os
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

# Load database configuration from .env
load_dotenv()


def get_db_connection():
    """Create and return a MySQL database connection."""

    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME"),
            port=int(os.getenv("DB_PORT", "3306"))
        )

        if connection.is_connected():
            return connection

    except Error as e:
        print("Database connection failed:", e)

    return None