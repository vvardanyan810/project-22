import json
import os
from datetime import datetime
from models import ExpenseTracker

class Expense:
    def __init__(self, expense_id, amount, category, description, date=None):
        self.id = expense_id
        self.amount = amount
        self.category = category
        self.description = description
        # Եթե ամսաթիվ տրված չէ, վերցնում ենք այսօրվա ամսաթիվը (YYYY-MM-DD)
        self.date = date if date else datetime.now().strftime("%Y-%m-%d")

    def to_dict(self):
        return {
            "id": self.id,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }


class ExpenseTracker:
    def __init__(self, filename="expenses.json"):
        self.filename = filename
        self.expenses = []
        self.load_data()

    
    def load_data(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r", encoding="utf-8") as file:
                    data = json.load(file)
                    self.expenses = [Expense(**item) for item in data]
            except (json.JSONDecodeError, Exception):
                self.expenses = []
        else:
            self.expenses = []

   
    def save_data(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            data = [exp.to_dict() for exp in self.expenses]
            json.dump(data, file, ensure_ascii=False, indent=4)

    
    def add_expense(self, amount, category, description):
        # Գտնում ենք ամենամեծ ID-ն և ավելացնում 1
        new_id = max([exp.id for exp in self.expenses], default=0) + 1
        new_expense = Expense(new_id, amount, category, description)
        self.expenses.append(new_expense)
        self.save_data()
        print(f"\n✅ Ծախսը հաջողությամբ ավելացվեց (ID: {new_id}):")

    
    def view_expenses(self):
        if not self.expenses:
            print("\n⚠️ Ծախսեր չկան:")
            return

        print("\n--- ԲՈԼՈՐ ԾԱԽՍԵՐԸ ---")
        for exp in self.expenses:
            print(f"ID: {exp.id} | Գումար: {exp.amount} դր. | Կատեգորիա: {exp.category} | Նկարագրություն: {exp.description} | Ամսաթիվ: {exp.date}")
        print("-" * 30)

    
    def delete_expense(self, expense_id):
        initial_count = len(self.expenses)
        self.expenses = [exp for exp in self.expenses if exp.id != expense_id]
        
        if len(self.expenses) < initial_count:
            self.save_data()
            print(f"\n✅ ID {expense_id} ծախսը ջնջվեց:")
        else:
            print(f"\n❌ ID {expense_id}-ով ծախս չգտնվեց:")

    
    def get_monthly_total(self, year_month):
        """year_month-ը պետք է լինի 'YYYY-MM' ֆորմատով, օրինակ՝ '2026-08'"""
        total = sum(exp.amount for exp in self.expenses if exp.date.startswith(year_month))
        print(f"\n📊 {year_month} ամսվա ընդհանուր ծախսը: {total} դր.")



def main():
    tracker = ExpenseTracker()

    while True:
        print("\n=== ԾԱԽՍԵՐԻ ՀԵՏԵՎՈՂ ===")
        print("1. Ավելացնել ծախս")
        print("2. Դիտել բոլոր ծախսերը")
        print("3. Ջնջել ծախս")
        print("4. Տեսնել ամսական ընդհանուր գումարը")
        print("5. Ելք")

        choice = input("\nԸնտրեք գործողությունը (1-5): ").strip()

        if choice == "1":
            try:
                amount = float(input("Մուտքագրեք գումարը: "))
                category = input("Մուտքագրեք կատեգորիան (օր.՝ Սնունդ, Տրանսպորտ): ").strip()
                description = input("Մուտքագրեք նկարագրությունը: ").strip()
                tracker.add_expense(amount, category, description)
            except ValueError:
                print("\n❌ Սխալ մուտքագրում: Գումարը պետք է լինի թիվ:")

        elif choice == "2":
            tracker.view_expenses()

        elif choice == "3":
            try:
                exp_id = int(input("Մուտքագրեք ջնջվող ծախսի ID-ն: "))
                tracker.delete_expense(exp_id)
            except ValueError:
                print("\n❌ Սխալ մուտքագրում: ID-ն պետք է լինի ամբողջ թիվ:")

        elif choice == "4":
            year_month = input("Մուտքագրեք տարին և ամիսը (օր.՝ 2026-08): ").strip()
            tracker.get_monthly_total(year_month)

        elif choice == "5":
            print("\nՑտեսություն:")
            break

        else:
            print("\n❌ Անհայտ հրաման, փորձեք նորից:")

if __name__ == "__main__":
    main()