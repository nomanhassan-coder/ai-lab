numbers = [int(value) for value in input("Enter integers separated by spaces: ").split()]
even_count = sum(number % 2 == 0 for number in numbers)
odd_count = len(numbers) - even_count

print(f"Even: {even_count}")
print(f"Odd: {odd_count}")
