marks = {
    "Amina": 82,
    "Bilal": 74,
    "Sara": 91,
    "Hamza": 68,
    "Noor": 88,
}
topper = max(marks, key=marks.get)
print(f"Topper: {topper} ({marks[topper]} marks)")
