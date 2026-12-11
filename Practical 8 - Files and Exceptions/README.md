# Practical 8 — Files and Exception Handling

**Student:** ____________________  **Roll number:** ____________________  
**Department/section:** ____________________  **Instructor:** ____________________

## Apparatus and objective

Python 3.10 or newer and an editor such as IDLE or VS Code. Save and read data in files and handle input or file errors without an unexpected crash.

## Theory and example

File modes are `"r"` (read), `"w"` (write and replace existing content), and `"a"` (append). A `with open(...)` block closes the file automatically. `try` and `except` handle errors such as `ValueError`, `ZeroDivisionError`, and `FileNotFoundError`.

```python
with open("students.txt", "w", encoding="utf-8") as file:
    file.write("Ali,55\n")
    file.write("Sara,82\n")

try:
    with open("students.txt", encoding="utf-8") as file:
        for line in file:
            name, marks = line.strip().split(",")
            print(name, int(marks))
except FileNotFoundError:
    print("File not found")
```

## Experimental procedure

1. Run each task file from this folder; the file tasks read or create files in the current working directory.
2. Compare each output with the sample answers. Practical 8, Task 2 uses the sample `sample.txt` shown below.
3. Show the working output to the instructor for signature.

## Lab tasks and correct sample answers

| No. | Task / file | Sample input or file | Correct output |
|---|---|---|---|
| 1 | Write and read five names — `task_1_write_and_read_names.py` | Ali, Sara, Noor, Bilal, Hamza | Writes `names.txt` and prints those five names |
| 2 | Count lines and words — `task_2_count_lines_and_words.py` | `sample.txt` containing `Python files are useful.` and `Handle errors safely.` | Lines: 2; Words: 7 |
| 3 | Append a student — `task_3_append_student.py` | Sara, 82 | Appends `Sara,82.0` to `students.txt` |
| 4 | Average saved marks — `task_4_average_student_marks.py` | `Ali,55` and `Sara,85` in `students.txt` | Average marks: 70 |
| 5 | Safe division — `task_5_safe_divide.py` | `12`, `3` | Answer: 4 (for divisor 0: Cannot divide by zero.) |
| 6 | Validate integer input — `task_6_validate_integer_input.py` | `hello`, then `7` | Invalid input message, then Valid whole number: 7 |

Task 3 appends rather than replacing old records. Task 4 reports missing or malformed student data; Task 2 reports file access errors.

## Outcomes and results

- Write and read text files and append student records.
- Count lines and words, calculate an average, and validate whole-number input.
- Handle file and arithmetic errors explicitly.
- The sample runs produce the outputs shown above.

**Instructor signature:** _______________________________

See [results screenshot](results.png) for captured sample runs of all six tasks.
