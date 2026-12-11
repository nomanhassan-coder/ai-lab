def total(*numbers):
    return sum(numbers)


numbers = [float(value) for value in input("Enter numbers separated by spaces: ").split()]
print(f"Total: {total(*numbers):g}")
