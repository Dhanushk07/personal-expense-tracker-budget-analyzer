from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from mysql.connector import Error

from database import get_db_connection


# Get available categories
def get_categories(transaction_type=None):

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError("Unable to connect to MySQL.")

    cursor = connection.cursor(dictionary=True)

    try:
        if transaction_type:
            query = """
                SELECT category_id, category_name, category_type
                FROM categories
                WHERE category_type = %s AND is_active = TRUE
                ORDER BY category_name
            """
            cursor.execute(query, (transaction_type,))
        else:
            query = """
                SELECT category_id, category_name, category_type
                FROM categories
                WHERE is_active = TRUE
                ORDER BY category_name
            """
            cursor.execute(query)

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# Add a new income or expense transaction
def add_transaction(
    transaction_date,
    transaction_type,
    category_name,
    amount,
    description="",
    payment_method="Cash"
):

    if transaction_type not in ("Income", "Expense"):
        raise ValueError("Invalid transaction type.")

    try:
        amount = Decimal(str(amount))
    except (InvalidOperation, ValueError):
        raise ValueError("Enter a valid amount.")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    if amount > Decimal("9999999999.99"):
        raise ValueError("Amount exceeds the allowed limit.")

    if isinstance(transaction_date, str):
        try:
            transaction_date = date.fromisoformat(transaction_date)
        except ValueError:
            raise ValueError("Date must be in YYYY-MM-DD format.")

    elif isinstance(transaction_date, datetime):
        transaction_date = transaction_date.date()

    if not isinstance(transaction_date, date):
        raise ValueError("Invalid transaction date.")

    if not category_name or not category_name.strip():
        raise ValueError("Please select a category.")

    if not payment_method or not payment_method.strip():
        raise ValueError("Please select a payment method.")

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError("Unable to connect to MySQL.")

    cursor = connection.cursor()

    try:
        # Find the category ID
        cursor.execute(
            """
            SELECT category_id
            FROM categories
            WHERE category_name = %s
              AND category_type = %s
              AND is_active = TRUE
            """,
            (category_name.strip(), transaction_type)
        )

        result = cursor.fetchone()

        if result is None:
            raise ValueError("Category does not exist.")

        category_id = result[0]

        # Insert transaction
        query = """
            INSERT INTO transactions
            (
                transaction_date,
                transaction_type,
                category_id,
                amount,
                description,
                payment_method
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            transaction_date,
            transaction_type,
            category_id,
            amount,
            description.strip(),
            payment_method.strip()
        )

        cursor.execute(query, values)
        connection.commit()

        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# Retrieve recent transactions
def get_transactions(limit=100):

    if not isinstance(limit, int) or not 1 <= limit <= 1000:
        raise ValueError("Limit must be between 1 and 1000.")

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError("Unable to connect to MySQL.")

    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                t.transaction_id,
                t.transaction_date,
                t.transaction_type,
                c.category_name,
                t.amount,
                t.description,
                t.payment_method

            FROM transactions t

            INNER JOIN categories c
                ON t.category_id = c.category_id

            ORDER BY
                t.transaction_date DESC,
                t.transaction_id DESC

            LIMIT %s
        """

        cursor.execute(query, (limit,))

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

# Update an existing transaction
def update_transaction(
    transaction_id,
    transaction_date,
    transaction_type,
    category_name,
    amount,
    description="",
    payment_method="Cash"
):

    if not isinstance(transaction_id, int) or transaction_id <= 0:
        raise ValueError("Invalid transaction ID.")

    if transaction_type not in ("Income", "Expense"):
        raise ValueError("Invalid transaction type.")

    try:
        amount = Decimal(str(amount))
    except (InvalidOperation, ValueError):
        raise ValueError("Enter a valid amount.")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    if amount > Decimal("9999999999.99"):
        raise ValueError("Amount exceeds the allowed limit.")

    if isinstance(transaction_date, str):
        try:
            transaction_date = date.fromisoformat(transaction_date)
        except ValueError:
            raise ValueError("Invalid date format.")

    elif isinstance(transaction_date, datetime):
        transaction_date = transaction_date.date()

    if not isinstance(transaction_date, date):
        raise ValueError("Invalid transaction date.")

    if not category_name or not category_name.strip():
        raise ValueError("Please select a category.")

    if not payment_method or not payment_method.strip():
        raise ValueError("Please select a payment method.")

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError("Unable to connect to MySQL.")

    cursor = connection.cursor()

    try:
        # Check whether the transaction exists
        cursor.execute(
            "SELECT transaction_id FROM transactions WHERE transaction_id = %s",
            (transaction_id,)
        )

        if cursor.fetchone() is None:
            return False

        # Find the updated category
        cursor.execute(
            """
            SELECT category_id
            FROM categories
            WHERE category_name = %s
              AND category_type = %s
              AND is_active = TRUE
            """,
            (category_name.strip(), transaction_type)
        )

        result = cursor.fetchone()

        if result is None:
            raise ValueError("Invalid category.")

        category_id = result[0]

        # Update transaction details
        query = """
            UPDATE transactions
            SET
                transaction_date = %s,
                transaction_type = %s,
                category_id = %s,
                amount = %s,
                description = %s,
                payment_method = %s
            WHERE transaction_id = %s
        """

        values = (
            transaction_date,
            transaction_type,
            category_id,
            amount,
            description.strip(),
            payment_method.strip(),
            transaction_id
        )

        cursor.execute(query, values)
        connection.commit()

        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# Delete an existing transaction
def delete_transaction(transaction_id):

    if not isinstance(transaction_id, int) or transaction_id <= 0:
        raise ValueError("Invalid transaction ID.")

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError("Unable to connect to MySQL.")

    cursor = connection.cursor()

    try:
        query = """
            DELETE FROM transactions
            WHERE transaction_id = %s
        """

        cursor.execute(query, (transaction_id,))

        deleted = cursor.rowcount > 0

        connection.commit()

        return deleted

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()