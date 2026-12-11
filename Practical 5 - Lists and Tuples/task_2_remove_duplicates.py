numbers = input("Enter numbers separated by spaces: ").split()
unique_numbers = []
for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print("Without duplicates:", *unique_numbers)
