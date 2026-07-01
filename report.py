class ReportGenerator:

    def __init__(self, wallet):
        self.wallet = wallet

    def monthly_summary(self, month):
        txns = self.wallet.filter_by_month(month)
        if not txns:
            print(f"  No transactions in month {month}.")
            return

        income  = sum(t.amount for t in txns if t.t_type == "income")
        expense = sum(t.amount for t in txns if t.t_type == "expense")
        net     = income - expense

        print(f"\n  ── Month {month:02d} Summary ──────────────")
        print(f"  Income  : Rs.{income:.2f}")
        print(f"  Expense : Rs.{expense:.2f}")
        print(f"  Net     : Rs.{net:.2f}  {'(saved!)' if net >= 0 else '(overspent!)'}")
        print()

    def category_breakdown(self):
        breakdown = {}
        for t in self.wallet.transactions:
            if t.t_type == "expense":
                if t.category not in breakdown:
                    breakdown[t.category] = 0.0
                breakdown[t.category] += t.amount

        if not breakdown:
            print("  No expenses recorded yet.")
            return

        print("\n  ── Category Breakdown ──────────────")
        for category, total in breakdown.items():
            print(f"  {category:<15} Rs.{total:.2f}")
        print()

    def biggest_expense(self):
        expenses = [t for t in self.wallet.transactions if t.t_type == "expense"]
        if not expenses:
            print("  No expenses yet.")
            return
        biggest = max(expenses, key=lambda t: t.amount)
        print(f"\n  Biggest expense: {biggest}\n")

    def savings_rate(self):
        income  = self.wallet.get_total_income()
        expense = self.wallet.get_total_expense()
        if income == 0:
            print("  No income recorded.")
            return
        rate = ((income - expense) / income) * 100
        print(f"\n  Savings rate: {rate:.1f}%  ", end="")
        if rate >= 20:
            print("(Great job!)")
        elif rate >= 0:
            print("(Try to save more)")
        else:
            print("(Warning: spending more than earning!)")
        print()

    def full_report(self):
        print("\n" + "="*50)
        print(f"  FULL REPORT — {self.wallet.owner}")
        print("="*50)
        self.category_breakdown()
        self.biggest_expense()
        self.savings_rate()
        print("="*50 + "\n")