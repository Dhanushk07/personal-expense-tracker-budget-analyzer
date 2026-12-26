
import io
from datetime import date, datetime

import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment

from database import get_db_connection
from analysis import (
    normalize_month,
    get_monthly_summary,
    get_category_expenses
)
from budget import get_budgets


# ----------------------------------
# RETRIEVE MONTHLY TRANSACTIONS
# ----------------------------------

def get_monthly_transactions(selected_month):

    month_start = normalize_month(selected_month)

    if month_start.month == 12:
        next_month = date(month_start.year + 1, 1, 1)
    else:
        next_month = date(
            month_start.year,
            month_start.month + 1,
            1
        )

    connection = get_db_connection()

    if connection is None:
        raise ConnectionError("Unable to connect to MySQL.")

    cursor = connection.cursor(dictionary=True)

    try:

        query = """
            SELECT
                t.transaction_id AS `Transaction ID`,
                t.transaction_date AS `Date`,
                t.transaction_type AS `Type`,
                c.category_name AS `Category`,
                t.amount AS `Amount (INR)`,
                t.description AS `Description`,
                t.payment_method AS `Payment Method`

            FROM transactions t

            INNER JOIN categories c
                ON t.category_id = c.category_id

            WHERE t.transaction_date >= %s
              AND t.transaction_date < %s

            ORDER BY
                t.transaction_date DESC,
                t.transaction_id DESC
        """

        cursor.execute(query, (month_start, next_month))

        records = cursor.fetchall()

        columns = [
            "Transaction ID",
            "Date",
            "Type",
            "Category",
            "Amount (INR)",
            "Description",
            "Payment Method"
        ]

        return pd.DataFrame(records, columns=columns)

    finally:
        cursor.close()
        connection.close()


# ----------------------------------
# GENERATE CSV REPORT
# ----------------------------------

def create_csv_report(selected_month):

    transactions = get_monthly_transactions(selected_month)

    return transactions.to_csv(
        index=False
    ).encode("utf-8-sig")


# ----------------------------------
# GENERATE EXCEL REPORT
# ----------------------------------

def create_excel_report(selected_month):

    month = normalize_month(selected_month)

    # Retrieve report data
    transactions = get_monthly_transactions(month)

    summary = get_monthly_summary(month)

    categories = get_category_expenses(month)

    budgets = get_budgets(month)

    # Monthly summary worksheet
    summary_df = pd.DataFrame([
        {
            "Financial Metric": "Total Income",
            "Amount (INR)": float(summary["total_income"])
        },
        {
            "Financial Metric": "Total Expenses",
            "Amount (INR)": float(summary["total_expenses"])
        },
        {
            "Financial Metric": "Net Savings",
            "Amount (INR)": float(summary["savings"])
        },
        {
            "Financial Metric": "Savings Rate (%)",
            "Amount (INR)": float(summary["savings_rate"])
        }
    ])

    # Category worksheet
    category_df = pd.DataFrame(categories)

    if not category_df.empty:

        category_df = category_df.rename(
            columns={
                "category_name": "Category",
                "total_expense": "Total Expense (INR)"
            }
        )

        category_df["Total Expense (INR)"] = (
            pd.to_numeric(category_df["Total Expense (INR)"])
        )

    # Budget worksheet
    budget_df = pd.DataFrame(budgets)

    if not budget_df.empty:

        budget_df["budget_amount"] = pd.to_numeric(
            budget_df["budget_amount"]
        )

        budget_df["actual_expense"] = pd.to_numeric(
            budget_df["actual_expense"]
        )

        budget_df["remaining_budget"] = (
            budget_df["budget_amount"]
            - budget_df["actual_expense"]
        )

        budget_df["utilisation_percent"] = (
            budget_df["actual_expense"]
            / budget_df["budget_amount"]
            * 100
        )

        budget_df = budget_df.rename(
            columns={
                "category_name": "Category",
                "budget_amount": "Budget (INR)",
                "actual_expense": "Actual Expense (INR)",
                "remaining_budget": "Remaining Budget (INR)",
                "utilisation_percent": "Utilisation (%)"
            }
        )

        budget_df = budget_df[
            [
                "Category",
                "Budget (INR)",
                "Actual Expense (INR)",
                "Remaining Budget (INR)",
                "Utilisation (%)"
            ]
        ]

    # Create Excel workbook in memory
    output = io.BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        transactions.to_excel(
            writer,
            sheet_name="Transactions",
            index=False
        )

        summary_df.to_excel(
            writer,
            sheet_name="Monthly Summary",
            index=False
        )

        category_df.to_excel(
            writer,
            sheet_name="Category Expenses",
            index=False
        )

        budget_df.to_excel(
            writer,
            sheet_name="Budget Overview",
            index=False
        )

        # Format worksheets
        workbook = writer.book

        for worksheet in workbook.worksheets:

            worksheet.freeze_panes = "A2"

            worksheet.auto_filter.ref = (
                worksheet.dimensions
                if worksheet.max_row >= 2
                else None
            )

            for cell in worksheet[1]:

                cell.font = Font(
                    bold=True,
                    color="FFFFFF"
                )

                cell.fill = PatternFill(
                    fill_type="solid",
                    fgColor="243B53"
                )

                cell.alignment = Alignment(
                    horizontal="center"
                )

            # Automatically adjust column widths
            for column_cells in worksheet.columns:

                max_length = max(
                    len(str(cell.value or ""))
                    for cell in column_cells
                )

                column_letter = column_cells[0].column_letter

                worksheet.column_dimensions[
                    column_letter
                ].width = min(max_length + 4, 35)

    output.seek(0)

    return output.getvalue()
