first = {int(value) for value in input("First set of roll numbers: ").split()}
second = {int(value) for value in input("Second set of roll numbers: ").split()}

print("In both:", *sorted(first & second))
print("Only in first:", *sorted(first - second))
