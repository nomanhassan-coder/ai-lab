marks = {}
for entry in input("Enter name=marks pairs separated by spaces: ").split():
    try:
        name, mark_text = entry.rsplit("=", maxsplit=1)
        marks[name] = float(mark_text)
    except ValueError as error:
        raise SystemExit(f"Invalid entry {entry!r}; use name=marks.") from None

passed = {name: score for name, score in marks.items() if score >= 50}
print("Marks >= 50:", passed)
