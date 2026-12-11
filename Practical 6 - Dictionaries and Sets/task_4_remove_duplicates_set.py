numbers = [int(value) for value in input("Enter integers separated by spaces: ").split()]
unique_numbers = sorted(set(numbers))
print("Unique values:", *unique_numbers)
