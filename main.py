import json
import os

FILE_NAME = "expenses.json"


def load_expenses():

    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_expenses(expenses):

    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):

    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))

    expense = {
        "name": name,
        "amount": amount
    }

    expenses.append(expense)

    save_expenses(expenses)

    print("Expense added!")


def view_expenses(expenses):

    print("\nExpenses:")

    if not expenses:
        print("No expenses found.")
        return

    total = 0

    for expense in expenses:

        print(
            "-",
            expense["name"],
            "$",
            expense["amount"]
        )

        total += expense["amount"]

    print("\nTotal: $", total)


expenses = load_expenses()

while True:

    print("\nExpense Tracker")
    print()
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    option = input("Choose an option: ")

    if option == "1":
        add_expense(expenses)

    elif option == "2":
        view_expenses(expenses)

    elif option == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option")