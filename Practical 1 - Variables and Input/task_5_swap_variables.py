a = input("Value of a: ")
b = input("Value of b: ")
print(f"Before: a={a}, b={b}")

a, b = b, a

print(f"After: a={a}, b={b}")
