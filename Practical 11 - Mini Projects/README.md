# Practical 11 — Mini Projects

**Student:** ____________________  **Roll number:** ____________________  
**Department/section:** ____________________  **Instructor:** ____________________

## Apparatus and objective

Python 3.10 or newer and an editor such as IDLE or VS Code. Combine classes, lists, file storage, menus, and exception handling in a working mini project. The manual's appendix also offers an ATM Simulator, To-Do List, and Contact Book; this practical implements its Student Result Manager example.

## Theory and example

A `Student` class groups a student's name, roll number, and marks. A list stores student objects, functions implement menu actions, and a CSV-formatted `results.txt` file saves records for the next run. The grade thresholds follow Practical 2: A >= 80, B >= 60, C >= 40, otherwise F.

The complete solution is [`student_result_manager.py`](./student_result_manager.py). Its main menu is:

```text
1 Add 2 Show all 3 Topper 4 Save and exit
```

## Experimental procedure

1. Run `python student_result_manager.py` from this folder.
2. Add student records, show all records, and find the topper from the menu.
3. Try a wrong menu choice and non-numeric marks; the program reports the problem and continues.
4. Choose 4 to save, then run the program again to confirm saved records load.
5. Show the working output to the instructor for signature.

## Lab tasks and correct sample answers

| No. | Task | Sample input/action | Correct result |
|---|---|---|---|
| 1 | Student class with `name`, `roll_no`, `marks`, and `grade()` | Add Amina, `24`, `82` | Amina is stored with Grade A |
| 2 | Keep a list; implement `add_student()`, `show_all()`, and `find_topper()` | Add Amina (82) and Bilal (74); choose 2 and 3 | Both students display; topper is Amina (82, Grade A) |
| 3 | Menu loop with Add, Show all, Topper, and Save and exit | Choose `9`, then `4` | Invalid-choice message, then saved and exited |
| 4 | Load on startup and save on exit | Run once to save; run again and choose 2 | Previously saved students are loaded and displayed |
| 5 | Handle invalid menu choices, non-numeric marks, and missing file | First run without `results.txt`; add marks `abc`, then `82` | Missing file starts an empty list; invalid marks are rejected and input is retried |

Marks must be numeric and within 0–100. Roll numbers cannot be duplicated. Invalid rows in an existing results file are reported and skipped.

## Outcomes and results

- Combine classes, lists, functions, and persistent file storage.
- Validate menu choices and student marks without terminating the menu.
- The program saves records on exit and restores them on the next run.

**Instructor signature:** _______________________________

See [results screenshot](results.png) for a captured sample run, including saving and loading records.
