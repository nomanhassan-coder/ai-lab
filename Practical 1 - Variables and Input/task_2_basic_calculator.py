first = float(input("First number: "))
second = float(input("Second number: "))

print(f"Sum: {first + second:g}")
print(f"Difference: {first - second:g}")
print(f"Product: {first * second:g}")
if second == 0:
    print("Division: undefined (cannot divide by zero)")
else:
    print(f"Division: {first / second:g}")
