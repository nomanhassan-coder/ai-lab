# Practical 7 — Functions and Recursion

**Student:** ____________________  **Roll number:** ____________________  
**Department/section:** ____________________  **Instructor:** ____________________

## Apparatus and objective

Python 3.10 or newer and an editor such as IDLE or VS Code. Define reusable functions, return results, and use recursion with a stopping case.

## Theory and example

`def` declares a function and `return` sends a result back to its caller. Default parameters make arguments optional; local variables exist inside their function. A recursive function calls itself and must have a base case.

```python
def area_rect(length, width=1):
    return length * width

def stats(numbers):
    return min(numbers), max(numbers), sum(numbers) / len(numbers)

print(area_rect(4, 5))
low, high, average = stats([4, 8, 6])
print(low, high, average)
```

## Experimental procedure

1. Run each task file and provide input when prompted.
2. Compare the results with the sample answers; try boundary values such as 0 and 1.
3. Show the working output to the instructor for signature.

## Lab tasks and correct sample answers

| No. | Task / file | Sample input | Correct output |
|---|---|---|---|
| 1 | Prime test — `task_1_is_prime.py` | `17` | True (`1` is False) |
| 2 | Grade function — `task_2_grade_function.py` | `82` | Grade: A |
| 3 | Filter even values — `task_3_filter_even_numbers.py` | `1 2 3 4 6` | Even numbers: 2 4 6 |
| 4 | Recursive factorial — `task_4_recursive_factorial.py` | `5` | 5! = 120 |
| 5 | Sum any number of arguments — `task_5_total_arguments.py` | `1 2 3.5` | Total: 6.5 |
| 6 | Temperature conversion — `task_6_temperature_conversions.py` | — | 0 C = 32 F = 0 C; 37 C = 98.6 F = 37 C; 100 C = 212 F = 100 C |

Grades use the manual's thresholds: A >= 80, B >= 60, C >= 40, otherwise F. Invalid marks and negative factorial inputs are rejected.

## Outcomes and results

- Define functions with parameters and return values.
- Filter values and accept a variable number of function arguments.
- Use recursion with a base case and convert temperatures in both directions.
- The sample runs produce the outputs shown above.

**Instructor signature:** _______________________________

See [results screenshot](results.png) for captured sample runs of all six tasks.
