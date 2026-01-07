# finance_tracker/reports.py

class Reports:
    def __init__(self, manager):
        self.manager = manager

    def monthly_report(self):
        print("\n--- MONTHLY REPORT ---")
        total = sum(e["amount"] for e in self.manager.expenses)
        print(f"Total spent: ₹{total}")

    def category_breakdown(self):
        print("\n--- CATEGORY BREAKDOWN ---")
        categories = {}
        for e in self.manager.expenses:
            categories[e["category"]] = categories.get(e["category"], 0) + e["amount"]

        for cat, amt in categories.items():
            print(f"{cat}: ₹{amt}")

    def statistics(self):
        print("\n--- STATISTICS ---")
        print(f"Total expenses: {len(self.manager.expenses)}")
