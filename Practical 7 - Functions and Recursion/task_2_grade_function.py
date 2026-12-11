def grade(marks):
    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100.")
    if marks >= 80:
        return "A"
    if marks >= 60:
        return "B"
    if marks >= 40:
        return "C"
    return "F"


marks = float(input("Marks (0-100): "))
try:
    print(f"Grade: {grade(marks)}")
except ValueError as error:
    raise SystemExit(str(error)) from error
