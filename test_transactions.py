from datetime import date
from expense import add_transaction, get_transactions, get_categories


# Display available expense categories
print("Available Expense Categories:")

categories = get_categories("Expense")

for category in categories:
    print(category["category_name"])


# Add a sample transaction
transaction_id = add_transaction(
    transaction_date=date.today(),
    transaction_type="Expense",
    category_name="Food",
    amount=250,
    description="Sample grocery purchase",
    payment_method="UPI"
)

print("\nTransaction added successfully!")
print("Transaction ID:", transaction_id)


# Retrieve recent transactions
print("\nRecent Transactions:")

transactions = get_transactions(limit=5)

for transaction in transactions:
    print(transaction)