# Practical 4 — Strings

**Student:** ____________________  **Roll number:** ____________________  
**Department/section:** ____________________  **Instructor:** ____________________

## Apparatus and objective

Python 3.10 or newer and an editor such as IDLE or VS Code. The objective is to read, inspect, slice, and transform text.

## Theory and example

String indexes start at zero; negative indexes count from the end. Slices select a range, and methods such as `upper()`, `strip()`, `replace()`, `split()`, and `title()` return new strings because strings are immutable. F-strings format values inside text.

```python
text = " Data Science "
clean = text.strip()
print(clean.upper(), len(clean))
print(clean[0:4], clean[-7:])
print(clean.replace("Data", "Big Data"))
print(clean.split(" "))
name, marks = "Sara", 88.5
print(f"{name} scored {marks:.1f}")
```

## Experimental procedure

1. Run each task file and enter the requested text.
2. Compare the results with the sample answers and test mixed case or extra spaces.
3. Show the working output to the instructor for signature.

## Lab tasks and correct sample answers

| No. | Task / file | Sample input | Correct output |
|---|---|---|---|
| 1 | Count vowels — `task_1_count_vowels.py` | `Hello World` | Vowel count: 3 |
| 2 | Palindrome — `task_2_palindrome.py` | `madam` | 'madam' is a palindrome. |
| 3 | Reverse — `task_3_reverse_string.py` | `Python` | Reversed: nohtyP |
| 4 | Count words — `task_4_count_words.py` | `Python is fun` | Word count: 3 |
| 5 | Capitalize words — `task_5_capitalize_words.py` | `python is FUN` | Using title(): Python Is Fun; Without title(): Python Is Fun |

The palindrome check ignores letter case and surrounding whitespace. The word counter uses `split()`, which also handles repeated spaces.

## Outcomes and results

- Index, slice, search, and transform strings.
- Use `split()` for word counting and slicing to reverse text.
- Reproduce title-style capitalization both with and without `title()`.
- The sample runs produce the outputs shown above.

**Instructor signature:** _______________________________

See [results screenshot](results.png) for a captured sample run of every task.
