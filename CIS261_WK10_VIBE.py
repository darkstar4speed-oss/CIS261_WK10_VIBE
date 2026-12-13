# Raeff Saulat
# CIS261
# WK10 VIBE Coding

# Student Grade Calculator
# Uses a list of dictionaries and pipe-delimited file storage

import os

DATA_FILE = "student_grades.txt"
students = []

def calculate_average(test1, test2, test3):
    """Calculate average of three test scores."""
    return (test1 + test2 + test3) / 3

def calculate_letter_grade(average):
    """Return letter grade based on average."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

def load_students():
    """Load student records from file when program starts."""
    global students
    if not os.path.exists(DATA_FILE):
        return
    try:
        with open(DATA_FILE, "r") as file:
            for line in file:
                line = line.strip()
                if line:
                    parts = line.split("|")
                    if len(parts) == 7:
                        student = {
                            "name": parts[0],
                            "id": parts[1],
                            "test1": float(parts[2]),
                            "test2": float(parts[3]),
                            "test3": float(parts[4]),
                            "average": float(parts[5]),
                            "grade": parts[6]
                        }
                        students.append(student)
    except Exception as e:
        print(f"Error loading file: {e}")

def save_students():
    """Save all student records to student_grades.txt."""
    try:
        with open(DATA_FILE, "w") as file:
            for s in students:
                line = f"{s['name']}|{s['id']}|{s['test1']:.2f}|{s['test2']:.2f}|{s['test3']:.2f}|{s['average']:.2f}|{s['grade']}\n"
                file.write(line)
        print(f"\n✓ Saved {len(students)} student record(s) to file.")
    except Exception as e:
        print(f"Error saving file: {e}")

def add_student():
    """Prompt user to add a new student."""
    print("\n" + "="*50)
    print("ADD NEW STUDENT")
    print("="*50)
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()
    try:
        test1 = float(input("Enter Test 1 score: "))
        test2 = float(input("Enter Test 2 score: "))
        test3 = float(input("Enter Test 3 score: "))
    except ValueError:
        print("Invalid score. Please enter numbers only.")
        return

    average = calculate_average(test1, test2, test3)
    grade = calculate_letter_grade(average)

    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": grade
    }
    students.append(student)
    print(f"\n✓ Added student: {name} (ID: {student_id})")
    print(f"  Average: {average:.2f} | Grade: {grade}")

def display_all():
    """Display all students in a formatted table."""
    if not students:
        print("\nNo students to display.")
        return
    print("\n" + "="*80)
    print("ALL STUDENT RECORDS")
    print("="*80)
    print(f"{'Name':<20} {'ID':<10} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Average':>8} {'Grade':>6}")
    print("-"*80)
    for s in students:
        print(f"{s['name']:<20} {s['id']:<10} {s['test1']:>8.2f} {s['test2']:>8.2f} {s['test3']:>8.2f} {s['average']:>8.2f} {s['grade']:>6}")
    print("="*80)
    print(f"Total students: {len(students)}")

def search_student():
    """Search for a student by name (case-insensitive)."""
    if not students:
        print("\nNo students to search.")
        return
    print("\n" + "="*50)
    print("SEARCH STUDENT")
    print("="*50)
    search_name = input("Enter student name to search: ").strip().lower()
    found = False
    for s in students:
        if s["name"].lower() == search_name:
            print("\nFound student:")
            print(f"  Name: {s['name']}")
            print(f"  ID: {s['id']}")
            print(f"  Test 1: {s['test1']:.2f}")
            print(f"  Test 2: {s['test2']:.2f}")
            print(f"  Test 3: {s['test3']:.2f}")
            print(f"  Average: {s['average']:.2f}")
            print(f"  Grade: {s['grade']}")
            found = True
            break
    if not found:
        print(f"No student found with name: {search_name}")

def view_statistics():
    """Display class statistics."""
    if not students:
        print("\nNo students to calculate statistics.")
        return
    averages = [s["average"] for s in students]
    class_avg = sum(averages) / len(averages)
    highest = max(students, key=lambda x: x["average"])
    lowest = min(students, key=lambda x: x["average"])

    print("\n" + "="*50)
    print("CLASS STATISTICS")
    print("="*50)
    print(f"Class Average: {class_avg:.2f}")
    print(f"Highest Average: {highest['average']:.2f} ({highest['name']})")
    print(f"Lowest Average: {lowest['average']:.2f} ({lowest['name']})")

    grades = {}
    for s in students:
        grades[s["grade"]] = grades.get(s["grade"], 0) + 1
    print("\nGrade Distribution:")
    for grade in sorted(grades.keys()):
        print(f"  {grade}: {grades[grade]} student(s)")

def main_menu():
    """Main menu loop. ESC exits and saves."""
    load_students()
    print("\n" + "="*50)
    print("WELCOME TO STUDENT GRADE CALCULATOR")
    print("="*50)

    while True:
        print("\n" + "="*50)
        print("STUDENT GRADE CALCULATOR")
        print("="*50)
        print("1. Add New Student")
        print("2. Display All Students")
        print("3. Search Student by Name")
        print("4. View Class Statistics")
        print("5. Save and Exit (or press ESC)")
        print("="*50)
        choice = input("Select an option (1-5) or press ESC to exit: ").strip()

        if choice == "\x1b" or choice.lower() == "esc":
            save_students()
            print("\nThank you for using Student Grade Calculator!")
            break
        elif choice == "1":
            add_student()
        elif choice == "2":
            display_all()
        elif choice == "3":
            search_student()
        elif choice == "4":
            view_statistics()
        elif choice == "5":
            save_students()
            print("\nThank you for using Student Grade Calculator!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main_menu()