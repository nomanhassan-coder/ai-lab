first = [float(value) for value in input("First list (space-separated): ").split()]
second = [float(value) for value in input("Second list (space-separated): ").split()]
merged = sorted(first + second)

print("Merged and sorted:", *[f"{value:g}" for value in merged])
