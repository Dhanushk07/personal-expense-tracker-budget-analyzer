from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from mysql.connector import Error

from database import get_db_connection


# Convert the selected month to its first day
def normalize_month(budget_month):

    if isinstance(budget_month, datetime):
        budget_month = budget_month.date()

    if isinstance(budget_month, str):
        try:
            budget_month = date.fromisoformat(
                budget_month + "-01"
                if len(budget_month) == 7
                else budget_month
            )
        except ValueError:
            raise ValueError("Enter month in YYYY-MM format.")

    if not isinstance(budget_month, date):
        raise ValueError("Invalid budget month.")

    return budget_month.replace(day=1)


# Add or update a monthly budget
def set_budget(category_name, budget_month, budget_amount):

    budget_month = normalize_month(budget_month)

    try:
        budget_amount = Decimal(str(budget_amount))
    except (InvalidOperation, ValueError):
        raise ValueError("Enter a valid budget amount.")

    if not budget_amount.is_finite() or budget_amount <= 0:
        raise ValueError("Budget must be greater than zero.")

    if budget_amount > Decimal("9999999999.99"):
        raise ValueError("Budget exceeds the allowed limit.")

    if not category_name or not category_name.strip():
        raise ValueError("Please select a category.")

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError("Unable to connect to MySQL.")

    cursor = connection.cursor()

    try:

        # Find the expense category
        cursor.execute(
            """
            SELECT category_id
            FROM categories
            WHERE category_name = %s
              AND category_type = 'Expense'
              AND is_active = TRUE
            """,
            (category_name.strip(),)
        )

        result = cursor.fetchone()

        if result is None:
            raise ValueError("Invalid expense category.")

        category_id = result[0]

        # Insert a new budget or update an existing one
        query = """
            INSERT INTO budgets
            (budget_month, category_id, budget_amount)
            VALUES (%s, %s, %s)

            ON DUPLICATE KEY UPDATE
            budget_amount = VALUES(budget_amount)
        """

        cursor.execute(
            query,
            (budget_month, category_id, budget_amount)
        )

        connection.commit()

        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


# Retrieve budgets and actual expenses
def get_budgets(budget_month):

    budget_month = normalize_month(budget_month)

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError("Unable to connect to MySQL.")

    cursor = connection.cursor(dictionary=True)

    try:

        query = """
            SELECT
                b.budget_id,
                b.budget_month,
                c.category_name,
                b.budget_amount,

                COALESCE(
                    SUM(t.amount),
                    0
                ) AS actual_expense

            FROM budgets b

            INNER JOIN categories c
                ON b.category_id = c.category_id

            LEFT JOIN transactions t
                ON t.category_id = b.category_id
                AND t.transaction_type = 'Expense'
                AND t.transaction_date >= b.budget_month
                AND t.transaction_date <
                    DATE_ADD(b.budget_month, INTERVAL 1 MONTH)

            WHERE b.budget_month = %s

            GROUP BY
                b.budget_id,
                b.budget_month,
                c.category_name,
                b.budget_amount

            ORDER BY c.category_name
        """

        cursor.execute(query, (budget_month,))

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# Delete an existing budget
def delete_budget(budget_id):

    if not isinstance(budget_id, int) or budget_id <= 0:
        raise ValueError("Invalid budget ID.")

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError("Unable to connect to MySQL.")

    cursor = connection.cursor()

    try:

        cursor.execute(
            "DELETE FROM budgets WHERE budget_id = %s",
            (budget_id,)
        )

        deleted = cursor.rowcount > 0

        connection.commit()

        return deleted

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()