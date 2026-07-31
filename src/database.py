import json
import os
import uuid
from typing import List, Optional
from .models import Expense, ExpenseCreate, ExpenseUpdate

DATA_FILE = "data.json"

class Database:
    def __init__(self, file_path: str = DATA_FILE):
        self.file_path = file_path
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w') as f:
                json.dump([], f)

    def _read_data(self) -> List[dict]:
        try:
            with open(self.file_path, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []

    def _write_data(self, data: List[dict]):
        with open(self.file_path, 'w') as f:
            json.dump(data, f, indent=4)

    def get_all(self) -> List[Expense]:
        data = self._read_data()
        return [Expense(**item) for item in data]

    def add(self, expense_create: ExpenseCreate) -> Expense:
        data = self._read_data()
        new_expense_dict = expense_create.model_dump()
        new_expense_dict['id'] = str(uuid.uuid4())
        # Convert date to string for JSON serialization
        new_expense_dict['date'] = str(new_expense_dict['date'])
        
        data.append(new_expense_dict)
        self._write_data(data)
        return Expense(**new_expense_dict)

    def get_by_id(self, expense_id: str) -> Optional[Expense]:
        data = self._read_data()
        for item in data:
            if item['id'] == expense_id:
                return Expense(**item)
        return None

    def delete(self, expense_id: str) -> bool:
        data = self._read_data()
        initial_len = len(data)
        data = [item for item in data if item['id'] != expense_id]
        if len(data) < initial_len:
            self._write_data(data)
            return True
        return False
        
    def clear_all(self):
        """Useful for testing to reset the database."""
        self._write_data([])

# Global database instance
db = Database()
