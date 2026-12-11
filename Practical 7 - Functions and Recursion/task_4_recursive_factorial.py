def factorial(number):
    if number < 0:
        raise ValueError("Factorial is not defined for negative integers.")
    if number <= 1:
        return 1
    return number * factorial(number - 1)


number = int(input("Enter a non-negative integer: "))
try:
    print(f"{number}! = {factorial(number)}")
except ValueError as error:
    raise SystemExit(str(error)) from error
