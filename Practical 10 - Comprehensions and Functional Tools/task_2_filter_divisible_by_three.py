numbers = [3, 8, 15, 22, 9, 40]
divisible_by_three = [number for number in numbers if number % 3 == 0]
print("Divisible by 3:", *divisible_by_three)
