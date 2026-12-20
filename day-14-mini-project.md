Day 14 - Mini-Project Upgrade and Repo Review

Date: 20 Dec 2026 | Time spent: ~2 hrs

What I did today:
Upgraded the Python expense tracker from Day 10 so it saves expenses to a local JSON file (expenses.json) instead of losing everything when Command Prompt closes. Also went through my c1x-internship-2026 repo to make sure Days 1 through 13 are all named consistently and formatted cleanly.

Main takeaway:
Moving from in-memory data to saving data in a JSON file is a small code change, but it turns a quick classroom script into something actually usable. Since JSON is basically the same key-value format used in REST APIs and AdTech logs, practicing json.load and json.dump also reinforced what I have been reading about APIs.

Questions / stuck on:
- If two people ran this script on the same file at the exact same time, how do real backend apps prevent data from being overwritten?
- What is the best way to structure the final Day 15 summary so it shows real proof of work without turning into a giant wall of text?

Sources:
- https://docs.python.org/3/library/json.html
- https://docs.python.org/3/library/os.path.html



Upgraded Code: expense_tracker_v2.py

import json
import os

FILE_NAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as f:
        json.dump(expenses, f, indent=2)

def main():
    expenses = load_expenses()

    while True:
        print("\n1. Add expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")

        choice = input("Pick an option (1-4): ").strip()

        if choice == "1":
            name = input("Item name: ").strip()
            raw_amount = input("Amount: ").strip()
            try:
                amount = float(raw_amount)
                if amount < 0:
                    print("Amount cannot be negative.")
                    continue
                expenses.append({"name": name, "amount": amount})
                save_expenses(expenses)
                print(f"Saved: {name} - {amount:.2f}")
            except ValueError:
                print("Please enter a valid number for the amount.")

        elif choice == "2":
            if not expenses:
                print("No expenses recorded yet.")
            else:
                print("\nYour expenses:")
                for i, item in enumerate(expenses, start=1):
                    print(f"{i}. {item['name']} - {item['amount']:.2f}")

        elif choice == "3":
            total = sum(item["amount"] for item in expenses)
            print(f"Total spent: {total:.2f}")

        elif choice == "4":
            print("Bye!")
            break

        else:
            print("Invalid choice. Pick 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()


What Changed from Day 10
- Added import json and import os so the script can check for and read/write expenses.json automatically.
- load_expenses() pulls old entries when the program starts, or returns an empty list if no file exists yet.
- save_expenses() writes the updated list back to disk every time you add a new item.


