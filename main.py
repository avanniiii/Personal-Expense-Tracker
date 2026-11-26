"""Command-line Personal Expense Tracker."""

import csv
import os
from collections import defaultdict
from datetime import datetime

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "amount", "description"]


def initialize_file(filename=FILE_NAME):
    if not os.path.exists(filename):
        with open(filename, "w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=FIELDS).writeheader()


def add_expense(date, category, amount, description="", filename=FILE_NAME):
    datetime.strptime(date, "%Y-%m-%d")
    category = category.strip()
    if not category:
        raise ValueError("Category cannot be empty.")
    amount = float(amount)
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    initialize_file(filename)
    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow({
            "date": date,
            "category": category,
            "amount": f"{amount:.2f}",
            "description": description.strip()
        })


def get_expenses(filename=FILE_NAME):
    if not os.path.exists(filename):
        return []
    with open(filename, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def total_expenses(filename=FILE_NAME):
    return sum(float(row["amount"]) for row in get_expenses(filename))


def category_summary(filename=FILE_NAME):
    summary = defaultdict(float)
    for row in get_expenses(filename):
        summary[row["category"]] += float(row["amount"])
    return dict(summary)


def monthly_summary(month, filename=FILE_NAME):
    datetime.strptime(month, "%Y-%m")
    return sum(
        float(row["amount"])
        for row in get_expenses(filename)
        if row["date"].startswith(month)
    )


def main():
    initialize_file()
    while True:
        print("\n=== PERSONAL EXPENSE TRACKER ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Show total expenses")
        print("4. Category-wise summary")
        print("5. Monthly summary")
        print("6. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                date = input("Date (YYYY-MM-DD): ").strip()
                category = input("Category: ")
                amount = input("Amount (Rs.): ")
                description = input("Description: ")
                add_expense(date, category, amount, description)
                print("Expense saved successfully.")
            elif choice == "2":
                expenses = get_expenses()
                if not expenses:
                    print("No expenses recorded.")
                for item in expenses:
                    print(item["date"], "|", item["category"], "| Rs.",
                          item["amount"], "|", item["description"])
            elif choice == "3":
                print(f"Total expenses: Rs. {total_expenses():.2f}")
            elif choice == "4":
                summary = category_summary()
                if not summary:
                    print("No expenses recorded.")
                for category, amount in summary.items():
                    print(f"{category}: Rs. {amount:.2f}")
            elif choice == "5":
                month = input("Month (YYYY-MM): ").strip()
                print(f"Total for {month}: Rs. {monthly_summary(month):.2f}")
            elif choice == "6":
                print("Thank you for using Expense Tracker!")
                break
            else:
                print("Please choose a number from 1 to 6.")
        except ValueError as error:
            print("Invalid input:", error)


if __name__ == "__main__":
    main()
