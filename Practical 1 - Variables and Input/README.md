# Practical 1 — Variables, Data Types and Input

**Student:** ____________________  **Roll number:** ____________________  
**Department/section:** ____________________  **Instructor:** ____________________

## Apparatus and objective

Python 3.10 or newer and an editor such as IDLE or VS Code. The objective is to store values in variables, read keyboard input, convert numeric input, and display calculated results.

## Theory and example

Variables name values; common types include `int`, `float`, `str`, and `bool`. `input()` returns text, so numeric input needs conversion such as `float(input(...))`. `type(value)` can be used to inspect a value's type.

```python
name = input("Enter your name: ")
marks = float(input("Enter your marks: "))
print("Hello", name)
print("Marks:", marks, "Type:", type(marks))
```

## Experimental procedure

1. Open a Python editor and run the task file you want to test.
2. Enter the requested values when prompted; try changing a value and predict the result.
3. Compare the output with the sample answers below.
4. Show the working output to the instructor for signature.

## Lab tasks and correct sample answers

| No. | Task / file | Sample input | Correct output |
|---|---|---|---|
| 1 | Print student details — `task_1_print_student_details.py` | `Amina`, `24`, `Computer Science` | Name: Amina; Roll number: 24; Department: Computer Science |
| 2 | Arithmetic — `task_2_basic_calculator.py` | `12`, `3` | Sum: 15; Difference: 9; Product: 36; Division: 4 |
| 3 | Circle area — `task_3_circle_area.py` | radius `2` | Area: 12.56636 |
| 4 | Celsius conversion — `task_4_celsius_to_fahrenheit.py` | `25` | 25 C = 77 F |
| 5 | Swap values — `task_5_swap_variables.py` | a=`red`, b=`blue` | Before: a=red, b=blue; After: a=blue, b=red |

Task 2 also reports division as undefined when the second number is zero. Task 3 rejects a negative radius.

## Outcomes and results

- Store text and numeric values in variables and use converted input in calculations.
- Apply the circle-area and Celsius-to-Fahrenheit formulas.
- Swap two values using tuple assignment without a temporary variable.
- The sample runs produce the outputs shown above.

**Instructor signature:** _______________________________

See [results screenshot](results.png) for a captured sample run of every task.
