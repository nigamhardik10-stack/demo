

import json
import os

FILE = "expenses.json"

# Load existing expenses
def load_expenses():
    if os.path.exists(FILE):
        with open(FILE, "r") as file:
            return json.load(file)
    return []


# Save expenses
def save_expenses(expenses):
    with open(FILE, "w") as file:
        json.dump(expenses, file, indent=4)


# Add expense
def add_expense(expenses):
    name = input("Enter expense name: ")
    category = input("Enter category (Food/Travel/Shopping): ")
    amount = float(input("Enter amount: "))

    expense = {
        "name": name,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")


# View expenses
def view_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    for i, expense in enumerate(expenses, start=1):
        print(f"\n{i}. {expense['name']}")
        print("Category:", expense["category"])
        print("Amount: Rs.", expense["amount"])


# Calculate total
def total_expenses(expenses):
    total = sum(e["amount"] for e in expenses)
    print("Total Expenses: Rs.", total)


# Search by category
def search_category(expenses):
    category = input("Enter category to search: ").lower()

    found = False

    for expense in expenses:
        if expense["category"].lower() == category:
            print(expense)
            found = True

    if not found:
        print("No expenses in this category.")


# Delete expense
def delete_expense(expenses):
    view_expenses(expenses)

    try:
        number = int(input("Enter expense number to delete: "))

        if 1 <= number <= len(expenses):
            removed = expenses.pop(number - 1)
            save_expenses(expenses)
            print(removed["name"], "deleted successfully!")
        else:
            print("Invalid expense number.")

    except ValueError:
        print("Please enter a valid number.")


# Main program
expenses = load_expenses()

while True:

    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Search by Category")
    print("5. Delete Expense")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense(expenses)

    elif choice == "2":
        view_expenses(expenses)

    elif choice == "3":
        total_expenses(expenses)

    elif choice == "4":
        search_category(expenses)

    elif choice == "5":
        delete_expense(expenses)

    elif choice == "6":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice!")
