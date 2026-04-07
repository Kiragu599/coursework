"""
Student Academic Monitoring and Support System (SAMSS)
SECTION B – IMPLEMENTATION

This program allows:
- Registering students
- Computing average, grade, and risk level
- Validating input
- Saving and retrieving data from a file
- Menu-driven interaction
"""

import json

FILE_NAME = "students.json"


def validate_score(score):
    """
    Validates that a score is between 0 and 100.
    Returns True if valid, False otherwise.
    """
    return 0 <= score <= 100


def calculate_average(scores):
    """
    Calculates the average score from a list of scores.
    """
    return sum(scores) / len(scores)


def classify_grade(average):
    """
    Classifies grade based on average score.
    """
    if average >= 70:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def assess_risk(average):
    """
    Determines academic risk level.
    """
    if average >= 60:
        return "Low"
    elif average >= 40:
        return "Moderate"
    else:
        return "High"


def load_data():
    """
    Loads student records from a file.
    Returns a list of students.
    """
    try:
        with open(FILE_NAME, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_data(data):
    """
    Saves student records to a file.
    """
    with open(FILE_NAME, 'w') as file:
        json.dump(data, file, indent=4)


def register_student():
    """
    Registers a new student by collecting input and validating it.
    Returns a dictionary containing student data.
    """
    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")

    scores = []
    num_units = int(input("Enter number of units: "))

    for i in range(num_units):
        while True:
            try:
                score = float(input(f"Enter score for unit {i+1}: "))
                if validate_score(score):
                    scores.append(score)
                    break
                else:
                    print("Score must be between 0 and 100.")
            except ValueError:
                print("Invalid input. Enter a number.")

    average = calculate_average(scores)
    grade = classify_grade(average)
    risk = assess_risk(average)

    student = {
        "name": name,
        "id": student_id,
        "scores": scores,
        "average": average,
        "grade": grade,
        "risk": risk
    }

    return student


def display_students(data):
    """
    Displays all stored student records.
    """
    if not data:
        print("No records found.")
        return

    for student in data:
        print("\n--- Student Record ---")
        print(f"Name: {student['name']}")
        print(f"ID: {student['id']}")
        print(f"Scores: {student['scores']}")
        print(f"Average: {student['average']:.2f}")
        print(f"Grade: {student['grade']}")
        print(f"Risk Level: {student['risk']}")


def menu():
    """
    Displays the menu and handles user choices.
    """
    data = load_data()

    while True:
        print("\n--- SAMSS MENU ---")
        print("1. Register Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            student = register_student()
            data.append(student)
            save_data(data)
            print("Student registered successfully.")

        elif choice == '2':
            display_students(data)

        elif choice == '3':
            print("Exiting system...")
            break

        else:
            print("Invalid choice. Try again.")


# Run the program
if __name__ == "__main__":
    menu()
