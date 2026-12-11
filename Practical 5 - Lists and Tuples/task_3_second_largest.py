numbers = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
distinct_numbers = sorted(set(numbers), reverse=True)
if len(distinct_numbers) < 2:
    raise SystemExit("Enter at least two distinct numbers.")

print(f"Second largest: {distinct_numbers[1]:g}")
