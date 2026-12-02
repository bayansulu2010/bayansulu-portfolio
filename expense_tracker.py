expenses = []

budget = float(input("Enter your monthly budget: "))

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Show remaining budget")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        amount = float(input("Enter expense amount: "))
        expenses.append(amount)
        print("Expense added!")

    elif choice == "2":
        print("Your expenses:", expenses)
        print("Total spent:", sum(expenses))

    elif choice == "3":
        remaining = budget - sum(expenses)
        print("Remaining budget:", remaining)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
