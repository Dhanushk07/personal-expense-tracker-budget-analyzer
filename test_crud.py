from datetime import date
from expense import (
    add_transaction,
    update_transaction,
    delete_transaction,
    get_transactions
)

# Create a temporary test transaction
transaction_id = add_transaction(
    transaction_date=date.today(),
    transaction_type="Expense",
    category_name="Food",
    amount=100,
    description="CRUD TEST",
    payment_method="Cash"
)

print("CREATE: Transaction added successfully!")

# Update the transaction
updated = update_transaction(
    transaction_id=transaction_id,
    transaction_date=date.today(),
    transaction_type="Expense",
    category_name="Food",
    amount=275,
    description="CRUD TEST UPDATED",
    payment_method="UPI"
)

if not updated:
    raise RuntimeError("Transaction update failed.")

print("UPDATE: Transaction updated successfully!")

# Verify updated transaction
transactions = get_transactions(100)

record = next(
    (
        item for item in transactions
        if item["transaction_id"] == transaction_id
    ),
    None
)

assert record is not None
assert float(record["amount"]) == 275.00
assert record["description"] == "CRUD TEST UPDATED"

print("READ: Updated transaction verified successfully!")

# Delete the test transaction
deleted = delete_transaction(transaction_id)

assert deleted is True

print("DELETE: Transaction deleted successfully!")

# Confirm deletion
remaining = get_transactions(100)

assert not any(
    item["transaction_id"] == transaction_id
    for item in remaining
)

print("\nAll CRUD operations completed successfully!")