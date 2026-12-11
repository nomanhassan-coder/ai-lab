def safe_divide(first, second):
    if second == 0:
        print("Cannot divide by zero.")
        return None
    return first / second


first = float(input("First number: "))
second = float(input("Second number: "))
answer = safe_divide(first, second)
if answer is not None:
    print(f"Answer: {answer:g}")
