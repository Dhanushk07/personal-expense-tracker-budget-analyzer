from datetime import date
from decimal import Decimal

from analysis import (
    get_monthly_summary,
    get_category_expenses,
    get_monthly_trends
)


# Select the current month
selected_month = date.today()


# Test 1: Monthly summary
print("MONTHLY FINANCIAL SUMMARY")

summary = get_monthly_summary(selected_month)

print("Total Income:", summary["total_income"])
print("Total Expenses:", summary["total_expenses"])
print("Savings:", summary["savings"])
print("Savings Rate:", summary["savings_rate"], "%")

assert summary["savings"] == (
    summary["total_income"] - summary["total_expenses"]
)

print("\nMonthly summary test: PASSED")


# Test 2: Category-wise expenses
print("\nCATEGORY-WISE EXPENSES")

categories = get_category_expenses(selected_month)

for item in categories:
    print(
        item["category_name"],
        ":", item["total_expense"]
    )

category_total = sum(
    (item["total_expense"] for item in categories),
    Decimal("0")
)

assert category_total == summary["total_expenses"]

print("\nCategory analysis test: PASSED")


# Test 3: Monthly trends
print("\nSIX-MONTH FINANCIAL TRENDS")

trends = get_monthly_trends(
    selected_month,
    months=6
)

for item in trends:
    print(
        item["month"],
        "| Income:", item["income"],
        "| Expenses:", item["expenses"]
    )

assert len(trends) == 6

print("\nMonthly trend test: PASSED")


print("\nALL ANALYSIS TESTS COMPLETED SUCCESSFULLY!")