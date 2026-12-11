radius = float(input("Radius: "))
if radius < 0:
    raise SystemExit("Radius cannot be negative.")

print(f"Area: {3.14159 * radius**2:.5f}")
