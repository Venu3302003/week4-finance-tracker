# finance_tracker/file_handler.py

import json
import os

DATA_FILE = "data/expenses.json"

class FileHandler:
    @staticmethod
    def load_data():
        if not os.path.exists(DATA_FILE):
            return []
        with open(DATA_FILE, "r") as f:
            return json.load(f)

    @staticmethod
    def save_data(data):
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)
