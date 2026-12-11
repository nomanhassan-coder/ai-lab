# Practical 5 — Lists and Tuples

**Student:** ____________________  **Roll number:** ____________________  
**Department/section:** ____________________  **Instructor:** ____________________

## Apparatus and objective

Python 3.10 or newer and an editor such as IDLE or VS Code. The objective is to store and process multiple values using lists and tuples.

## Theory and example

Lists are ordered and mutable; methods include `append()`, `insert()`, `remove()`, `pop()`, `sort()`, and `reverse()`. Helpers include `len()`, `max()`, `min()`, `sum()`, and `sorted()`. Tuples use parentheses and cannot be changed.

```python
marks = [55, 82, 71, 48]
marks.append(90)
marks.sort()
print(marks, len(marks))
print(max(marks), min(marks), sum(marks) / len(marks))
point = (3, 4)
x, y = point
print(x, y)
```

## Experimental procedure

1. Run each task file and provide values separated by spaces when asked.
2. Check the output against the sample answers.
3. Show the working output to the instructor for signature.

## Lab tasks and correct sample answers

| No. | Task / file | Sample input | Correct output |
|---|---|---|---|
| 1 | Largest and average — `task_1_largest_and_average.py` | `2`, `4`, `6`, `8`, `10` | Largest: 10; Average: 6 |
| 2 | Remove duplicates — `task_2_remove_duplicates.py` | `3 1 3 2 1` | Without duplicates: 3 1 2 |
| 3 | Second largest — `task_3_second_largest.py` | `4 9 2 9 7` | Second largest: 7 |
| 4 | Reverse with loop — `task_4_reverse_list_loop.py` | `a b c` | Reversed list: c b a |
| 5 | Merge and sort — `task_5_merge_and_sort.py` | first `4 1`, second `3 2` | Merged and sorted: 1 2 3 4 |
| 6 | Count evens and odds — `task_6_count_even_odd.py` | `1 2 3 4 6` | Even: 3; Odd: 2 |

Task 3 counts distinct values when finding the second-largest number and reports an error if fewer than two distinct values are entered. Task 2 preserves the original order of first appearances.

## Outcomes and results

- Create, iterate through, and sort lists.
- Apply list helpers for maxima and averages.
- Keep first occurrences when removing duplicates and distinguish list behavior from immutable tuple behavior.
- The sample runs produce the outputs shown above.

**Instructor signature:** _______________________________

See [results screenshot](results.png) for a captured sample run of every task.
