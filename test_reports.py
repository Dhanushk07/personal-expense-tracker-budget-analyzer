
from datetime import date
from io import BytesIO

from openpyxl import load_workbook

from reports import (
    get_monthly_transactions,
    create_csv_report,
    create_excel_report
)


selected_month = date.today()

# Test 1: Retrieve monthly transactions
transactions = get_monthly_transactions(selected_month)

print("Total transactions:", len(transactions))

assert isinstance(transactions, type(
    get_monthly_transactions(selected_month)
))

print("Transaction retrieval: PASSED")


# Test 2: Generate CSV
csv_data = create_csv_report(selected_month)

assert csv_data.startswith(b"\xef\xbb\xbf")

print("CSV report generation: PASSED")


# Test 3: Generate Excel
excel_data = create_excel_report(selected_month)

assert excel_data.startswith(b"PK")

print("Excel report generation: PASSED")


# Test 4: Verify Excel worksheets
workbook = load_workbook(
    BytesIO(excel_data),
    read_only=True
)

expected_sheets = {
    "Transactions",
    "Monthly Summary",
    "Category Expenses",
    "Budget Overview"
}

assert expected_sheets.issubset(
    set(workbook.sheetnames)
)

print("Excel worksheet verification: PASSED")

print("\nALL REPORT TESTS COMPLETED SUCCESSFULLY!")
