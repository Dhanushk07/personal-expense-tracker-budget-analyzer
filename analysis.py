from datetime import date, datetime
from decimal import Decimal

from database import get_db_connection


# Convert the selected date into the first day of its month
def normalize_month(selected_month):

    if isinstance(selected_month, datetime):
        selected_month = selected_month.date()

    if isinstance(selected_month, str):
        try:
            if len(selected_month) == 7:
                selected_month += "-01"

            selected_month = date.fromisoformat(selected_month)

        except ValueError:
            raise ValueError("Invalid month format.")

    if not isinstance(selected_month, date):
        raise ValueError("Invalid month.")

    return selected_month.replace(day=1)


# 1. Calculate monthly income, expenses and savings
def get_monthly_summary(selected_month):

    month_start = normalize_month(selected_month)

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError("Unable to connect to MySQL.")

    cursor = connection.cursor(dictionary=True)

    try:

        query = """
            SELECT

                COALESCE(
                    SUM(
                        CASE
                            WHEN transaction_type = 'Income'
                            THEN amount
                            ELSE 0
                        END
                    ), 0
                ) AS total_income,

                COALESCE(
                    SUM(
                        CASE
                            WHEN transaction_type = 'Expense'
                            THEN amount
                            ELSE 0
                        END
                    ), 0
                ) AS total_expenses

            FROM transactions

            WHERE transaction_date >= %s
              AND transaction_date <
                  DATE_ADD(%s, INTERVAL 1 MONTH)
        """

        cursor.execute(
            query,
            (month_start, month_start)
        )

        result = cursor.fetchone()

        income = Decimal(str(result["total_income"]))
        expenses = Decimal(str(result["total_expenses"]))

        savings = income - expenses

        savings_rate = (
            (savings / income) * Decimal("100")
            if income > 0
            else Decimal("0")
        )

        return {
            "total_income": income,
            "total_expenses": expenses,
            "savings": savings,
            "savings_rate": savings_rate
        }

    finally:
        cursor.close()
        connection.close()


# 2. Calculate category-wise expenses
def get_category_expenses(selected_month):

    month_start = normalize_month(selected_month)

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError("Unable to connect to MySQL.")

    cursor = connection.cursor(dictionary=True)

    try:

        query = """
            SELECT
                c.category_name,
                SUM(t.amount) AS total_expense

            FROM transactions t

            INNER JOIN categories c
                ON t.category_id = c.category_id

            WHERE t.transaction_type = 'Expense'

              AND t.transaction_date >= %s

              AND t.transaction_date <
                  DATE_ADD(%s, INTERVAL 1 MONTH)

            GROUP BY c.category_id, c.category_name

            ORDER BY total_expense DESC
        """

        cursor.execute(
            query,
            (month_start, month_start)
        )

        return cursor.fetchall()

    finally:
        cursor.close()
        connection.close()


# 3. Calculate monthly income and expense trends
def get_monthly_trends(selected_month, months=6):

    if not isinstance(months, int) or not 1 <= months <= 24:
        raise ValueError("Months must be between 1 and 24.")

    month_start = normalize_month(selected_month)

    # Calculate the starting month
    month_index = (
        month_start.year * 12
        + month_start.month - 1
        - (months - 1)
    )

    start_year, start_month = divmod(month_index, 12)

    start_date = date(
        start_year,
        start_month + 1,
        1
    )

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError("Unable to connect to MySQL.")

    cursor = connection.cursor(dictionary=True)

    try:

        query = """
            SELECT

                DATE_FORMAT(
                    transaction_date, '%Y-%m'
                ) AS month,

                SUM(
                    CASE
                        WHEN transaction_type = 'Income'
                        THEN amount
                        ELSE 0
                    END
                ) AS income,

                SUM(
                    CASE
                        WHEN transaction_type = 'Expense'
                        THEN amount
                        ELSE 0
                    END
                ) AS expenses

            FROM transactions

            WHERE transaction_date >= %s
              AND transaction_date <
                  DATE_ADD(%s, INTERVAL 1 MONTH)

            GROUP BY DATE_FORMAT(
                transaction_date, '%Y-%m'
            )

            ORDER BY month
        """

        cursor.execute(
            query,
            (start_date, month_start)
        )

        results = cursor.fetchall()

        # Store database results for easy lookup
        result_map = {
            row["month"]: row
            for row in results
        }

        trends = []

        # Include months with no transactions as zero
        for i in range(months):

            current_index = month_index + i

            year, month = divmod(current_index, 12)

            month_key = f"{year}-{month + 1:02d}"

            row = result_map.get(month_key, {})

            trends.append({
                "month": month_key,
                "income": Decimal(
                    str(row.get("income") or 0)
                ),
                "expenses": Decimal(
                    str(row.get("expenses") or 0)
                )
            })

        return trends

    finally:
        cursor.close()
        connection.close()