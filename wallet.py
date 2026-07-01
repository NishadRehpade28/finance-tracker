import csv
import os
from transaction import Transaction

class Wallet:

    def __init__(self, owner, filename="data/transactions.csv"):
        self.owner        = owner
        self.filename     = filename
        self.transactions = []
        self.balance      = 0.0
        self._load_from_csv()

    def add_transaction(self, transaction):
        self.transactions.append(transaction)
        if transaction.t_type == "income":
            self.balance += transaction.amount
        else:
            self.balance -= transaction.amount
        self.save_to_csv()
        print(f"\n  Saved! Current balance: Rs.{self.balance:.2f}\n")

    def get_total_income(self):
        total = 0.0
        for t in self.transactions:
            if t.t_type == "income":
                total += t.amount
        return total

    def get_total_expense(self):
        total = 0.0
        for t in self.transactions:
            if t.t_type == "expense":
                total += t.amount
        return total

    def filter_by_category(self, category):
        result = []
        for t in self.transactions:
            if t.category.lower() == category.lower():
                result.append(t)
        return result

    def filter_by_month(self, month):
        result = []
        for t in self.transactions:
            txn_month = int(t.date.split("-")[1])
            if txn_month == month:
                result.append(t)
        return result

    def view_all(self):
        if not self.transactions:
            print("  No transactions yet.")
            return
        print(f"\n  {'─'*50}")
        for t in self.transactions:
            print(f"  {t}")
        print(f"  {'─'*50}")
        print(f"  Balance: Rs.{self.balance:.2f}\n")

    def save_to_csv(self):
        os.makedirs("data", exist_ok=True)
        with open(self.filename, "w", newline="") as f:
            fieldnames = ["date", "amount", "category", "type", "description"]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for t in self.transactions:
                writer.writerow(t.to_dict())

    def _load_from_csv(self):
        if not os.path.exists(self.filename):
            return
        with open(self.filename, "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                t = Transaction(
                    amount      = float(row["amount"]),
                    category    = row["category"],
                    t_type      = row["type"],
                    description = row["description"],
                    txn_date    = row["date"],
                )
                self.transactions.append(t)
                if t.t_type == "income":
                    self.balance += t.amount
                else:
                    self.balance -= t.amount