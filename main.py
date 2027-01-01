import csv
import os

FILE = "expenses.csv"


def add_expense(category, amount):
    with open(FILE, "a", newline="") as f:
        csv.writer(f).writerow([category, amount])


def load_totals():
    totals = {}
    if os.path.exists(FILE):
        with open(FILE, newline="") as f:
            for category, amount in csv.reader(f):
                totals[category] = totals.get(category, 0) + float(amount)
    return totals


def main():
    while True:
        choice = input("\n1. Add  2. Summary  3. Exit: ").strip()
        if choice == "1":
            category = input("Category: ").strip().title() or "Other"
            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Please enter a number.")
                continue
            if not 0 < amount < float("inf"):
                print("Amount must be a positive number.")
                continue
            add_expense(category, amount)
            print("Saved.")
        elif choice == "2":
            totals = load_totals()
            for category, amount in totals.items():
                print(f"{category}: {amount:.2f}")
            print(f"Total: {sum(totals.values()):.2f}")
        elif choice == "3":
            break


if __name__ == "__main__":
    main()
