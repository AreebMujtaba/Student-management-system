print("student management system start ")
import os

FILE_NAME = "students.txt"

def pause():
    input("\nPress Enter to continue...")

def clear():
    os.system('cls')  # for Windows

def is_valid_roll(roll):
    return roll.isdigit()

def read_students():
    students = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                name, roll, course = line.strip().split(",")
                students.append([name, roll, course])
    except FileNotFoundError:
        pass
    return students

def write_students(students):
    with open(FILE_NAME, "w") as file:
        for s in students:
            file.write(",".join(s) + "\n")

while True:
    clear()
    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Search Student")
    print("5. Update Student")
    print("6. Total Students")
    print("7. Exit")

    choice = input("Enter your choice: ")

    # ADD STUDENT
    if choice == "1":
        name = input("Enter student name: ").strip()
        roll = input("Enter roll number: ").strip()
        course = input("Enter course: ").strip()

        if not name or not course or not is_valid_roll(roll):
            print("Invalid input! Name/Course cannot be empty and Roll must be number.")
        else:
            students = read_students()
            duplicate = False

            for s in students:
                if s[1] == roll:
                    duplicate = True
                    break

            if duplicate:
                print("Student with this roll number already exists!")
            else:
                students.append([name, roll, course])
                write_students(students)
                print("Student added successfully!")

        pause()

    # VIEW STUDENTS
    elif choice == "2":
        students = read_students()

        if not students:
            print("No students found.")
        else:
            students.sort(key=lambda x: int(x[1]))  # sort by roll

            print("\n--- Student List ---")
            for s in students:
                print("-------------------------")
                print("Name   :", s[0])
                print("Roll   :", s[1])
                print("Course :", s[2])
                print("-------------------------")

        pause()

    # DELETE STUDENT
    elif choice == "3":
        roll = input("Enter roll number to delete: ").strip()

        students = read_students()
        new_students = []
        found = False

        for s in students:
            if s[1] == roll:
                found = True
            else:
                new_students.append(s)

        if found:
            write_students(new_students)
            print("Student deleted successfully!")
        else:
            print("Student not found!")

        pause()

    # SEARCH STUDENT
    elif choice == "4":
        roll = input("Enter roll number to search: ").strip()

        students = read_students()
        found = False

        for s in students:
            if s[1] == roll:
                print("\n--- Student Found ---")
                print("-------------------------")
                print("Name   :", s[0])
                print("Roll   :", s[1])
                print("Course :", s[2])
                print("-------------------------")
                found = True
                break

        if not found:
            print("Student not found!")

        pause()

    # UPDATE STUDENT
    elif choice == "5":
        roll = input("Enter roll number to update: ").strip()

        students = read_students()
        found = False

        for s in students:
            if s[1] == roll:
                print("Leave blank to keep old value")

                new_name = input(f"New name ({s[0]}): ").strip()
                new_course = input(f"New course ({s[2]}): ").strip()

                if new_name:
                    s[0] = new_name
                if new_course:
                    s[2] = new_course

                found = True
                break

        if found:
            write_students(students)
            print("Student updated successfully!")
        else:
            print("Student not found!")

        pause()

    # TOTAL STUDENTS
    elif choice == "6":
        students = read_students()
        print("Total Students:", len(students))
        pause()

    # EXIT
    elif choice == "7":
        print("Exiting...")
        break

    else:
        print("Invalid choice")
        pause()
        

