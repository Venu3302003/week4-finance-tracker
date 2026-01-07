# 💰 Personal Finance Tracker (Python CLI Application)

A command-line based Personal Finance Tracker built using Python.  
This application allows users to manage expenses, generate reports, export data, and maintain backups.

---

## 📌 Project Overview

The Personal Finance Tracker helps users:
- Record daily expenses
- Organize expenses by category
- View reports and statistics
- Export expense data to CSV
- Backup and restore expense data

This project is fully menu-driven and runs in the terminal.

---

## 🎯 Objectives

- Learn Python project structure
- Practice file handling (JSON, CSV)
- Implement modular programming
- Build a real-world CLI application

---

## 🛠 Technologies Used

- Python 3
- JSON (for data storage)
- CSV (for export functionality)
- Command Line Interface (CLI)

---

## 📂 Project Structure
week4-finance-tracker/
│── data/
│ ├── expenses.json
│ ├── backup/
│ └── exports/
│ └── expenses.csv
│
│── finance_tracker/
│ ├── init.py
│ ├── main.py
│ ├── expense.py
│ ├── expense_manager.py
│ ├── file_handler.py
│ ├── reports.py
│ └── utils.py
│
│── tests/
│ ├── test_expense.py
│ ├── test_file_handler.py
│ └── test_reports.py
│
│── run.py
│── requirements.txt
│── README.md
│── .gitignore


---

## ⚙️ Setup & Installation

1. Make sure Python 3.8 or above is installed
2. Open terminal in the project folder
3. (Optional) Install dependencies:
   ```bash
   pip install -r requirements.txt


#  How to Run the Project
    python run.py

#  Application Menu
1. Add New Expense
2. View All Expenses
3. Search Expenses
4. Generate Monthly Report
5. View Category Breakdown
6. Set/Update Budget
7. Export Data to CSV
8. View Statistics
9. Backup/Restore Data
0. Exit

📤 Export Feature
    data/exports/expenses.csv

🧪 Testing
    python -m unittest
📝 Key Features Implemented

Uses variables and classes to store expense data

Takes user input through terminal

Displays formatted output

Modular code structure

File handling with JSON and CSV

🧑‍💻 Author

This project was developed as part of a Python learning program (Week 4 Project).