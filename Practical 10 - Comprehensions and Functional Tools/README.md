# Practical 10 — Comprehensions, Lambda, Map and Filter

**Student:** ____________________  **Roll number:** ____________________  
**Department/section:** ____________________  **Instructor:** ____________________

## Apparatus and objective

Python 3.10 or newer and an editor such as IDLE or VS Code. Use concise comprehensions, lambda expressions, `map()`, `filter()`, and sorting keys for common list and dictionary tasks.

## Theory and example

List comprehensions have the form `[expression for item in items if condition]`; dictionary comprehensions create key-value mappings. A `lambda` is a short anonymous function. `map()` transforms every item, `filter()` keeps items that satisfy a condition, and `sorted(..., key=...)` sorts by a chosen rule.

```python
squares = [n**2 for n in range(1, 6)]
evens = [n for n in range(1, 11) if n % 2 == 0]
marks = {"Ali": 55, "Sara": 82}
passed = {name: score for name, score in marks.items() if score >= 60}
double = lambda value: value * 2
print(double(4))
print(list(map(lambda value: value + 1, [1, 2, 3])))
print(list(filter(lambda value: value > 1, [1, 2, 3])))
```

## Experimental procedure

1. Run each task file and provide input when prompted.
2. Compare the results with the sample answers and inspect the ordering.
3. Show the working output to the instructor for signature.

## Lab tasks and correct sample answers

| No. | Task / file | Sample input | Correct output |
|---|---|---|---|
| 1 | Cubes with a comprehension — `task_1_cubes.py` | — | Cubes: 1 8 27 64 125 216 343 512 729 1000 |
| 2 | Keep values divisible by 3 — `task_2_filter_divisible_by_three.py` | — | Divisible by 3: 3 15 9 |
| 3 | Uppercase names with `map()` and `lambda` — `task_3_uppercase_map_lambda.py` | `Ali Sara Noor` | Uppercase: ALI SARA NOOR |
| 4 | Sort by last letter — `task_4_sort_by_last_letter.py` | `pear fig apple` | Sorted by last letter: apple fig pear |
| 5 | Keep marks >= 50 — `task_5_filter_student_marks.py` | `Ali=55 Sara=82 Bilal=48` | Marks >= 50: `{'Ali': 55.0, 'Sara': 82.0}` |

The sort is case-insensitive, with a second key for deterministic ordering when last letters match. For Task 5, enter each pair as `name=marks`.

## Outcomes and results

- Write list and dictionary comprehensions.
- Apply `lambda`, `map()`, `filter()`, and `sorted(key=...)`.
- The sample runs produce the outputs shown above.

**Instructor signature:** _______________________________

See [results screenshot](results.png) for captured sample runs of all five tasks.
