from datetime import date

class Transaction:

    VALID_TYPES = ["income", "expense"]
    VALID_CATEGORIES = ["Food", "Rent", "Transport", "Shopping",
                    "Health", "Gym", "Petrol", "Salary", "Other"]

    def __init__(self, amount, category, t_type, description="", txn_date=None):
        if amount <= 0:
            raise ValueError("Amount must be greater than 0.")
        if t_type not in self.VALID_TYPES:
            raise ValueError(f"Type must be 'income' or 'expense'.")
        if category not in self.VALID_CATEGORIES:
            raise ValueError(f"Invalid category: {category}")

        self.amount      = float(amount)
        self.category    = category
        self.t_type      = t_type
        self.description = description
        self.date        = txn_date or str(date.today())

    def __str__(self):
        sign = "+" if self.t_type == "income" else "-"
        return (f"[{self.date}] {sign}Rs.{self.amount:.2f} | "
                f"{self.category} | {self.description}")

    def to_dict(self):
        return {
            "date":        self.date,
            "amount":      self.amount,
            "category":    self.category,
            "type":        self.t_type,
            "description": self.description,
        }