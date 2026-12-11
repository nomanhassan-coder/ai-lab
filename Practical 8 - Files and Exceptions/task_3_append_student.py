import csv

name = input("Student name: ").strip()
marks = float(input("Marks: "))
if not name:
    raise SystemExit("Student name cannot be empty.")

with open("students.txt", "a", encoding="utf-8", newline="") as file:
    csv.writer(file).writerow([name, marks])

print(f"Saved {name} with {marks:g} marks to students.txt.")
