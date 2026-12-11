import csv
from pathlib import Path


class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def grade(self):
        if self.marks >= 80:
            return "A"
        if self.marks >= 60:
            return "B"
        if self.marks >= 40:
            return "C"
        return "F"


RESULTS_FILE = Path("results.txt")


def load_students():
    students = []
    try:
        with RESULTS_FILE.open(encoding="utf-8", newline="") as file:
            for row_number, row in enumerate(csv.reader(file), start=1):
                if len(row) != 3:
                    print(f"Skipping invalid record on line {row_number}.")
                    continue
                name, roll_no, marks_text = row
                try:
                    marks = float(marks_text)
                except ValueError:
                    print(f"Skipping invalid marks on line {row_number}.")
                    continue
                if not name.strip() or not roll_no.strip() or not 0 <= marks <= 100:
                    print(f"Skipping invalid student data on line {row_number}.")
                    continue
                students.append(Student(name, roll_no, marks))
    except FileNotFoundError:
        print("No saved results file found; starting with an empty list.")
    except OSError as error:
        raise SystemExit(f"Could not read results.txt: {error.strerror}.") from None
    print(f"Loaded {len(students)} student(s).")
    return students


def add_student(students):
    name = input("Name: ").strip()
    roll_no = input("Roll no: ").strip()
    if not name or not roll_no:
        print("Name and roll number cannot be empty.")
        return
    if any(student.roll_no == roll_no for student in students):
        print("That roll number already exists.")
        return
    while True:
        try:
            marks = float(input("Marks (0-100): "))
        except ValueError:
            print("Invalid marks. Enter a number from 0 to 100.")
            continue
        if not 0 <= marks <= 100:
            print("Invalid marks. Enter a number from 0 to 100.")
            continue
        students.append(Student(name, roll_no, marks))
        print(f"Added {name}.")
        return


def show_all(students):
    if not students:
        print("No students found.")
        return
    for student in students:
        print(
            f"{student.name} | Roll: {student.roll_no} | "
            f"Marks: {student.marks:g} | Grade: {student.grade()}"
        )


def find_topper(students):
    if not students:
        print("No students found.")
        return
    topper = max(students, key=lambda student: student.marks)
    print(f"Topper: {topper.name} ({topper.marks:g}, Grade {topper.grade()})")


def save_students(students):
    try:
        with RESULTS_FILE.open("w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(
                (student.name, student.roll_no, student.marks) for student in students
            )
    except OSError as error:
        raise SystemExit(f"Could not save results.txt: {error.strerror}.") from None
    print(f"Saved {len(students)} student(s) to results.txt.")


def main():
    students = load_students()
    while True:
        print("1 Add 2 Show all 3 Topper 4 Save and exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_all(students)
        elif choice == "3":
            find_topper(students)
        elif choice == "4":
            save_students(students)
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
