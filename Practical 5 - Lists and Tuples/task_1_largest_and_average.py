numbers = [float(input(f"Number {index}: ")) for index in range(1, 6)]
print(f"Largest: {max(numbers):g}")
print(f"Average: {sum(numbers) / len(numbers):g}")
