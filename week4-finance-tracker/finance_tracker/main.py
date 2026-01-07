# finance_tracker/main.py

from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.reports import Reports

class FinanceTracker:
    def __init__(self):
        self.manager = ExpenseManager()
        self.reports = Reports(self.manager)

    def run(self):
        print("=" * 60)
        print("          PERSONAL FINANCE TRACKER")
        print("=" * 60)

        while True:
            print("\n" + "=" * 40)
            print("              MAIN MENU")
            print("=" * 40)
            print("1. Add New Expense")
            print("2. View All Expenses")
            print("3. Search Expenses")
            print("4. Generate Monthly Report")
            print("5. View Category Breakdown")
            print("6. Set/Update Budget")
            print("7. Export Data to CSV")
            print("8. View Statistics")
            print("9. Backup/Restore Data")
            print("0. Exit")
            print("=" * 40)

            choice = input("Enter your choice (0-9): ").strip()

            if choice == "1":
                self.manager.add_expense()
            elif choice == "2":
                self.manager.view_expenses()
            elif choice == "3":
                self.manager.search_expenses()
            elif choice == "4":
                self.reports.monthly_report()
            elif choice == "5":
                self.reports.category_breakdown()
            elif choice == "6":
                self.manager.set_budget()
            elif choice == "7":
                self.manager.export_csv()
            elif choice == "8":
                self.reports.statistics()
            elif choice == "9":
                self.manager.backup_data()
            elif choice == "0":
                print("\nThank you for using Personal Finance Tracker!")
                break
            else:
                print("Invalid choice! Please enter 0-9.")

def main():
    app = FinanceTracker()
    app.run()

if __name__ == "__main__":
    main()
