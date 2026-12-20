Day 10 - AI-Assisted Coding

Date: 20 Dec 2026 | Time spent: ~2 hrs

What I did today:
Used an AI assistant to help write, test, and understand a simple Python expense tracker script that runs in Command Prompt. It lets you add expenses, view all entries, and see the total spent.

Main takeaway:
AI is great for getting a working draft fast, especially for boilerplate stuff like menus and loops. Still, reading every line and testing edge cases (like typing letters instead of a number) is what actually makes you understand how the code works.

Questions / stuck on:
- How do I save the expenses to a local file (like JSON or CSV) so they don't disappear every time I close Command Prompt?
- What is the cleanest way to split a growing script into separate functions or files so it stays easy to read?

Sources:
- https://docs.python.org/3/tutorial/
- https://docs.python.org/3/library/functions.html

---

The Program: Simple Python Expense Tracker (expense_tracker.py)

def main():
    expenses = []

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
                print(f"Added: {name} - {amount:.2f}")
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

---

How the Code Works (Step-by-Step Explanation)

1. expenses = []
Creates an empty list to store each expense while the program is running. Each expense is saved as a dictionary with two keys: "name" and "amount".

2. while True:
Keeps showing the menu in a loop until the user picks option 4, which runs break and exits the loop.

3. choice = input(...).strip()
Reads what the user types and removes any accidental leading or trailing spaces.

4. try / except ValueError
When adding an expense, float(raw_amount) tries to turn the text into a decimal number. If someone types "abc" instead of a number, Python won't crash—it jumps to except ValueError and prints a friendly message.

5. if amount < 0:
A quick sanity check so negative numbers don't mess up the total.

6. enumerate(expenses, start=1)
Loops through the list and numbers each item starting from 1 instead of 0 when printing.

7. sum(item["amount"] for item in expenses)
Adds up the "amount" value from every dictionary in the list to calculate the total.

8. if __name__ == "__main__":
Makes sure main() runs only when you execute this file directly (python expense_tracker.py).

---

How to Run It Locally (Windows Command Prompt)
1. Save the code above as expense_tracker.py inside your c1x-internship-2026 folder.
2. Open Command Prompt in that folder and run: python expense_tracker.py
