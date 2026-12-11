first = float(input("First number: "))
operator = input("Operator (+, -, *, /): ").strip()
second = float(input("Second number: "))

if operator == "+":
    answer = first + second
elif operator == "-":
    answer = first - second
elif operator == "*":
    answer = first * second
elif operator == "/":
    if second == 0:
        raise SystemExit("Cannot divide by zero.")
    answer = first / second
else:
    raise SystemExit("Operator must be +, -, *, or /.")

print(f"Answer: {answer:g}")
