# Practical 3 — Loops

**Student:** ____________________  **Roll number:** ____________________  
**Department/section:** ____________________  **Instructor:** ____________________

## Apparatus and objective

Python 3.10 or newer and an editor such as IDLE or VS Code. The objective is to repeat work using `for` and `while` loops.

## Theory and example

`for` with `range(start, stop, step)` iterates over a fixed sequence (excluding `stop`). A `while` loop repeats while its condition is true, so its state must change to avoid an infinite loop. `break` exits a loop and `continue` skips to its next iteration.

```python
for i in range(1, 6):
    print("5 x", i, "=", 5 * i)
total = 0
n = 1
while n <= 10:
    total += n
    n += 1
print("Sum 1 to 10 =", total)
```

## Experimental procedure

1. Run each task file and enter the requested value, where prompted.
2. Check loop boundaries and compare the output with the sample answers.
3. For the guessing task, enter guesses until the secret number is reached.
4. Show the working output to the instructor for signature.

## Lab tasks and correct sample answers

| No. | Task / file | Sample input | Correct output |
|---|---|---|---|
| 1 | Multiplication table — `task_1_multiplication_table.py` | `5` | Lines `5 x 1 = 5` through `5 x 10 = 50` |
| 2 | Sum even numbers — `task_2_sum_even_numbers.py` | — | Sum of even numbers from 1 to 100: 2550 |
| 3 | Factorial — `task_3_factorial.py` | `5` | 5! = 120 |
| 4 | Star pyramid — `task_4_star_pyramid.py` | — | Centered rows contain 1, 3, 5, 7, and 9 stars |
| 5 | Guessing game — `task_5_number_guessing.py` | `2`, `7` | Correct! Attempts: 2 |
| 6 | Fibonacci challenge — `task_6_fibonacci.py` | — | 0 1 1 2 3 5 8 13 21 34 |

The factorial program rejects negative inputs. The guessing game counts every guess, including the correct one.

## Outcomes and results

- Use loops for fixed-count work and repeated input.
- Build a table, sum, factorial, pattern, guessing game, and Fibonacci sequence.
- The sample runs produce the outputs shown above.

**Instructor signature:** _______________________________

See [results screenshot](results.png) for a captured sample run of every task.
