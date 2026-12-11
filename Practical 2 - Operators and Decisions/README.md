# Practical 2 — Operators and Decision Making

**Student:** ____________________  **Roll number:** ____________________  
**Department/section:** ____________________  **Instructor:** ____________________

## Apparatus and objective

Python 3.10 or newer and an editor such as IDLE or VS Code. The objective is to use operators and conditional branches to select the correct result.

## Theory and example

Arithmetic operators include `+`, `-`, `*`, `/`, `//`, and `%`. Comparison and logical operators form conditions. `if`, `elif`, and `else` choose which indented block runs.

```python
marks = int(input("Marks: "))
if marks >= 80:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
elif marks >= 40:
    print("Grade C")
else:
    print("Fail")
```

## Experimental procedure

1. Run each task file and enter the requested values.
2. Try inputs that exercise both sides of each decision.
3. Compare the output with the sample answers.
4. Show the working output to the instructor for signature.

## Lab tasks and correct sample answers

| No. | Task / file | Sample input | Correct output |
|---|---|---|---|
| 1 | Even or odd — `task_1_even_or_odd.py` | `8` | 8 is even. |
| 2 | Largest of three — `task_2_largest_of_three.py` | `4`, `9`, `6` | Largest: 9 |
| 3 | Leap year — `task_3_leap_year.py` | `2000` | 2000 is a leap year. (1900 is not.) |
| 4 | Calculator — `task_4_calculator.py` | `9`, `*`, `3` | Answer: 27 |
| 5 | Login — `task_5_login_check.py` | `admin`, `1234` | Welcome (any other pair: Access denied) |

The calculator accepts `+`, `-`, `*`, and `/`; invalid operators and division by zero are reported as errors.

## Outcomes and results

- Use arithmetic, comparison, and logical operators.
- Write correctly indented `if`/`elif`/`else` branches.
- The sample runs produce the outputs shown above, with exceptional calculator inputs rejected.

**Instructor signature:** _______________________________

See [results screenshot](results.png) for a captured sample run of every task.
