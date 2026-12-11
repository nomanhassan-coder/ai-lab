def only_evens(numbers):
    return [number for number in numbers if number % 2 == 0]


numbers = [int(value) for value in input("Enter integers separated by spaces: ").split()]
print("Even numbers:", *only_evens(numbers))
