from datetime import date
from budget import set_budget, get_budgets


# Set the monthly budget
current_month = date.today()

set_budget(
    category_name="Food",
    budget_month=current_month,
    budget_amount=5000
)

print("Monthly Food budget saved successfully!")


# Retrieve the budgets
budgets = get_budgets(current_month)

print("\nMonthly Budget Details:")

for budget in budgets:

    print(
        budget["category_name"],
        "| Budget: ₹", budget["budget_amount"],
        "| Actual Expense: ₹", budget["actual_expense"]
    )