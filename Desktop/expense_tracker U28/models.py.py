from datetime import datetime

class Expense:
    def __init__(self, expense_id, amount, category, description, date=None):
        self.id = expense_id
        self.amount = amount
        self.category = category
        self.description = description
        # Եթե ամսաթիվ չի նշվել, վերցնում է այսօրվա ամսաթիվը
        self.date = date if date else datetime.now().strftime("%Y-%m-%d")

    def to_dict(self):
        """Դասը փոխակերպում է բառարանի (dictionary), որ պահպանվի JSON-ում"""
        return {
            "id": self.id,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }

import json
import os

class ExpenseTracker:
    def __init__(self, filename="data.json"):
        self.filename = filename
        self.expenses = []
        self.load_data()  # Ծրագիրը սկսելիս կարդում է տվյալները

    def load_data(self):
        """Կարդում է տվյալները data.json ֆայլից"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    data = json.load(file)
                    # JSON տվյալները վերածում է Expense օբյեկտների
                    self.expenses = [Expense(**item) for item in data]
            except (json.JSONDecodeError, Exception):
                self.expenses = []
        else:
            self.expenses = []

    def save_data(self):
        """Պահպանում է տվյալները data.json ֆայլում"""
        with open(self.filename, "w", encoding="utf-8") as file:
            data = [exp.to_dict() for exp in self.expenses]
            json.dump(data, file, ensure_ascii=False, indent=4)

    def add_expense(self, amount, category, description):
        """Ավելացնում է նոր ծախս"""
        new_id = max([exp.id for exp in self.expenses], default=0) + 1
        new_expense = Expense(new_id, amount, category, description)
        self.expenses.append(new_expense)
        self.save_data()
        print(f"\n✅ Ծախսը հաջողությամբ ավելացվեց (ID: {new_id}):")

    def view_expenses(self):
        """Ցույց է տալիս բոլոր ծախսերը"""
        if not self.expenses:
            print("\n⚠️ Ծախսեր չկան:")
            return
        print("\n--- ԲՈԼՈՐ ԾԱԽՍԵՐԸ ---")
        for exp in self.expenses:
            print(f"ID: {exp.id} | Գումար: {exp.amount} դր. | Կատեգորիա: {exp.category} | Նկարագրություն: {exp.description} | Ամսաթիվ: {exp.date}")

    def delete_expense(self, expense_id):
        """Ջնջում է ծախսը ըստ ID-ի"""
        initial_count = len(self.expenses)
        self.expenses = [exp for exp in self.expenses if exp.id != expense_id]
        if len(self.expenses) < initial_count:
            self.save_data()
            print(f"\n✅ ID {expense_id} ծախսը ջնջվեց:")
        else:
            print(f"\n❌ ID {expense_id}-ով ծախս չգտնվեց:")

    def get_monthly_total(self, year_month):
        """Հաշվում է նշված ամսվա ընդհանուր ծախսը (օր․՝ '2026-08')"""
        total = sum(exp.amount for exp in self.expenses if exp.date.startswith(year_month))
        print(f"\n📊 {year_month} ամսվա ընդհանուր ծախսը: {total} դր.")        