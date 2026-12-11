import csv

try:
    with open("students.txt", encoding="utf-8", newline="") as file:
        records = list(csv.reader(file))
except OSError as error:
    raise SystemExit(f"Could not read students.txt: {error.strerror}.") from error

if not records:
    raise SystemExit("students.txt has no student records.")

try:
    marks = [float(record[1]) for record in records if len(record) == 2]
    if len(marks) != len(records):
        raise ValueError("Each row must contain a name and marks.")
except ValueError as error:
    raise SystemExit(f"Invalid student data: {error}") from error

print(f"Average marks: {sum(marks) / len(marks):g}")
