# finance_tracker/expense_manager.py

import csv
from finance_tracker.expense import Expense
from finance_tracker.file_handler import FileHandler
import os
os.makedirs("data/exports", exist_ok=True)  

class ExpenseManager:
    def __init__(self):
        self.expenses = FileHandler.load_data()
        self.budget = None

    def add_expense(self):
        print("\n--- ADD NEW EXPENSE ---")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        description = input("Enter description: ")

        expense = Expense(amount, category, description)
        self.expenses.append(expense.to_dict())
        FileHandler.save_data(self.expenses)

        print("Expense added successfully!")

    def view_expenses(self):
        print("\n--- ALL EXPENSES ---")
        if not self.expenses:
            print("No expenses found.")
            return
        for e in self.expenses:
            print(f"{e['date']} | {e['category']} | ₹{e['amount']} | {e['description']}")

    def search_expenses(self):
        term = input("Search by category: ").lower()
        for e in self.expenses:
            if term in e["category"].lower():
                print(f"{e['date']} | {e['category']} | ₹{e['amount']}")

    def set_budget(self):
        self.budget = float(input("Set monthly budget: "))
        print("Budget updated.")

    def export_csv(self):
        with open("data/exports/expenses.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Amount", "Description"])
            for e in self.expenses:
                writer.writerow([e["date"], e["category"], e["amount"], e["description"]])
        print("Data exported to CSV.")

    def backup_data(self):
        FileHandler.save_data(self.expenses)
        print("Backup completed.")
