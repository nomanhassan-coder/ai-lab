numbers = input("Enter items separated by spaces: ").split()
reversed_numbers = []
for index in range(len(numbers) - 1, -1, -1):
    reversed_numbers.append(numbers[index])

print("Reversed list:", *reversed_numbers)
