
students = {}

def add_student():
    name = input("Enter student name: ")
    
    grades = []
    for i in range(3):
        grade = float(input("Enter grade: "))
        grades.append(grade)

    students[name] = grades
    print("Student added successfully!")

def show_students():
    if not students:
        print("No students found.")
        return

    for name, grades in students.items():
        average = sum(grades) / len(grades)
        print("Name:", name)
        print("Grades:", grades)
        print("Average:", round(average, 2))
        print("----------------")

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add student")
    print("2. Show students")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        show_students()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
