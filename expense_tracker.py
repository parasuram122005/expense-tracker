
import json, os
from datetime import datetime
from collections import defaultdict

FILE = "expenses.json"
CATEGORIES = ["Food","Transport","Shopping","Entertainment","Health","Bills","Other"]

def load(): return json.load(open(FILE)) if os.path.exists(FILE) else []
def save(data): json.dump(data, open(FILE,"w"), indent=2)

def add_expense(expenses):
    print("Categories:", ", ".join(CATEGORIES))
    cat = input("Category: ").capitalize()
    if cat not in CATEGORIES: cat = "Other"
    try:
        amt = float(input("Amount (Rs): "))
        desc = input("Description: ")
        expenses.append({"amount": amt, "category": cat, "desc": desc,
                         "date": datetime.now().strftime("%Y-%m-%d")})
        save(expenses)
        print(f"Added: Rs{amt:.2f} for {cat}")
    except ValueError:
        print("Invalid amount.")

def monthly_summary(expenses):
    month = input("Month (YYYY-MM) or press Enter for current: ") or datetime.now().strftime("%Y-%m")
    filtered = [e for e in expenses if e["date"].startswith(month)]
    if not filtered: print("No expenses found for that month."); return
    totals = defaultdict(float)
    for e in filtered: totals[e["category"]] += e["amount"]
    total = sum(totals.values())
    print(f"\n=== Summary for {month} ===")
    for cat, amt in sorted(totals.items(), key=lambda x: -x[1]):
        bar = "#" * int(amt / total * 30)
        print(f"{cat:<15} Rs{amt:>8.2f}  {bar}")
    print(f"\nTotal Spent: Rs{total:.2f}")

def set_budget(expenses):
    try:
        budget = float(input("Set monthly budget (Rs): "))
        month = datetime.now().strftime("%Y-%m")
        spent = sum(e["amount"] for e in expenses if e["date"].startswith(month))
        print(f"Budget: Rs{budget:.2f} | Spent: Rs{spent:.2f} | Remaining: Rs{budget-spent:.2f}")
        if spent > budget:
            print("ALERT: You have exceeded your monthly budget!")
    except ValueError:
        print("Invalid amount.")

def main():
    expenses = load()
    while True:
        print("\n=== Expense Tracker ===")
        print("1.Add Expense  2.Monthly Summary  3.Budget Check  4.Exit")
        ch = input("Choose: ")
        if ch=="1": add_expense(expenses)
        elif ch=="2": monthly_summary(expenses)
        elif ch=="3": set_budget(expenses)
        elif ch=="4": break

if __name__ == "__main__":
    main()
