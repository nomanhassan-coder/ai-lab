# Practical 6 — Dictionaries and Sets

**Student:** ____________________  **Roll number:** ____________________  
**Department/section:** ____________________  **Instructor:** ____________________

## Apparatus and objective

Python 3.10 or newer and an editor such as IDLE or VS Code. Store data as key-value pairs and remove or compare unique values.

## Theory and example

A dictionary maps keys to values; `get(key, default)` safely handles missing keys. Iterate through `items()` to access each pair. A set contains unique values and supports union (`|`), intersection (`&`), and difference (`-`).

```python
student = {"name": "Ali", "marks": 55}
student["marks"] = 60
student["dept"] = "CS"
for key, value in student.items():
    print(key, "->", value)
print(student.get("age", "not found"))
unique = {1, 2, 2, 3}
print(unique, 2 in unique)
```

## Experimental procedure

1. Run each task file and enter the requested name or values.
2. Compare the output with the sample answers.
3. Show the working output to the instructor for signature.

## Lab tasks and correct sample answers

| No. | Task / file | Sample input | Correct output |
|---|---|---|---|
| 1 | Phonebook — `task_1_phonebook_lookup.py` | `Sara` | Sara: 555-0103 |
| 2 | Letter frequency — `task_2_letter_frequency.py` | `banana` | a: 3; b: 1; n: 2 |
| 3 | Student topper — `task_3_student_topper.py` | — | Topper: Sara (91 marks) |
| 4 | Remove duplicates with a set — `task_4_remove_duplicates_set.py` | `3 1 3 2 1` | Unique values: 1 2 3 |
| 5 | Compare roll-number sets — `task_5_compare_roll_numbers.py` | first `1 2 3`, second `2 3 4` | In both: 2 3; Only in first: 1 |
| 6 | Swap keys and values — `task_6_swap_dictionary.py` | — | Islamabad: Pakistan; Paris: France; Tokyo: Japan |

Set output is sorted for consistent display. Swapping dictionary keys and values requires unique original values; the challenge checks that requirement.

## Outcomes and results

- Store and retrieve key-value pairs, safely handle a missing name, and count frequencies.
- Use sets to deduplicate values and find intersections and differences.
- The sample runs produce the outputs shown above.

**Instructor signature:** _______________________________

See [results screenshot](results.png) for captured sample runs of all six tasks.
