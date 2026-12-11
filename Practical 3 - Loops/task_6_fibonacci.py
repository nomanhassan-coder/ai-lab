first, second = 0, 1
sequence = []
for _ in range(10):
    sequence.append(first)
    first, second = second, first + second

print("First 10 Fibonacci numbers:", *sequence)
