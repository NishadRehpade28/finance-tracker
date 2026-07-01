from wallet import Wallet
from report import ReportGenerator
from transaction import Transaction

def get_valid_input(prompt, valid_options):
    while True:
        val = input(prompt).strip()
        if val in valid_options:
            return val
        print(f"  Invalid choice. Choose from: {valid_options}")

def add_transaction_flow(wallet):
    print("\n  ── Add Transaction ──")
    print("  Categories: Food, Rent, Transport, Shopping, Health, Gym, Petrol, Salary, Other") 

    try:
        amount      = float(input("  Amount (Rs.): "))
        category    = input("  Category: ").strip().capitalize()
        t_type      = get_valid_input("  Type (income/expense): ", ["income", "expense"])
        description = input("  Description (optional): ").strip()

        t = Transaction(amount, category, t_type, description)
        wallet.add_transaction(t)

    except ValueError as e:
        print(f"  Error: {e}")

def main():
    print("\n" + "="*50)
    print("  Personal Finance Tracker")
    print("="*50)
    name   = input("  Enter your name: ").strip() or "User"
    wallet = Wallet(name)
    report = ReportGenerator(wallet)

    while True:
        print(f"\n  Balance: Rs.{wallet.balance:.2f}")
        print("  ─────────────────────────────")
        print("  1. Add transaction")
        print("  2. View all transactions")
        print("  3. Filter by category")
        print("  4. Monthly summary")
        print("  5. Full report")
        print("  6. Exit")
        print("  ─────────────────────────────")

        choice = input("  Choose (1-6): ").strip()

        if choice == "1":
            add_transaction_flow(wallet)

        elif choice == "2":
            wallet.view_all()

        elif choice == "3":
            print("  Categories: Food, Rent, Transport, Shopping, Health, Entertainment, Salary, Other")
            cat = input("  Enter category: ").strip().capitalize()
            results = wallet.filter_by_category(cat)
            if results:
                for t in results:
                    print(f"  {t}")
            else:
                print("  No transactions in this category.")

        elif choice == "4":
            try:
                month = int(input("  Enter month (1-12): "))
                report.monthly_summary(month)
            except ValueError:
                print("  Please enter a number.")

        elif choice == "5":
            report.full_report()

        elif choice == "6":
            print("\n  Goodbye! Data saved.\n")
            break

        else:
            print("  Invalid choice. Enter 1-6.")

if __name__ == "__main__":
    main()