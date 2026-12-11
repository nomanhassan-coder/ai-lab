number = int(input("Enter a non-negative integer: "))
if number < 0:
    raise SystemExit("Factorial is not defined for negative integers.")

factorial = 1
for factor in range(2, number + 1):
    factorial *= factor

print(f"{number}! = {factorial}")
