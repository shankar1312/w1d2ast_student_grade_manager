
students = []


# 1. Get student name
def get_student_name():

    while True:
        name = input("Enter student name: ").strip()

        if name:
            return name
        else:
            print("Student name cannot be empty.")


# 2. Get and validate student marks
def get_student_mark():

    while True:
        try:
            mark = int(input("Enter student marks (0-100): "))

            if 0 <= mark <= 100:
                return mark
            else:
                print("Marks must be between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter numbers only.")


# 3. Calculate student grade
def get_grade(mark):

    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


# 4. Add student details
def add_student():

    name = get_student_name()
    mark = get_student_mark()
    grade = get_grade(mark)

    student = {
        "name": name,
        "mark": mark,
        "grade": grade
    }

    students.append(student)

    print(f"\nStudent {name} added successfully!")


# 5. Display student results
def show_results():

    if not students:
        print("\nNo student records found.")
        return

    print("\n" + "=" * 40)
    print(f"{'Name':<20} {'Mark':<10} {'Grade':<5}")
    print("-" * 40)

    for student in students:
        print(
            f"{student['name']:<20} "
            f"{student['mark']:<10} "
            f"{student['grade']:<5}"
        )

    print("=" * 40)


# 6. Main menu
def main():

    while True:

        print("\n===== STUDENT GRADE MANAGER =====")
        print("1. Add Student")
        print("2. Show Results")
        print("3. Quit")

        choice = input("\nEnter your choice (1-3): ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            show_results()

        elif choice == "3":
            print("\nThank you for using Student Grade Manager!")
            break

        else:
            print("\nInvalid choice. Please select 1, 2 or 3.")


# Start the program
if __name__ == "__main__":
    main()
