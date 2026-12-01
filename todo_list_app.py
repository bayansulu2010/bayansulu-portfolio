tasks = []

while True:
    print("\n===== MY TO-DO LIST =====")
    print("1. Add a task")
    print("2. Show tasks")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Enter a new task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif choice == "2":
        print("\nYour tasks:")

        for number, task in enumerate(tasks, start=1):
            print(number, "-", task)

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
