# Practical 9 — Object-Oriented Programming

**Student:** ____________________  **Roll number:** ____________________  
**Department/section:** ____________________  **Instructor:** ____________________

## Apparatus and objective

Python 3.10 or newer and an editor such as IDLE or VS Code. Model real-world data and behavior with classes, objects, and inheritance.

## Theory and example

A class is a blueprint for objects. `__init__` initializes an object and `self` refers to that object. A child class inherits from a parent; `super()` invokes parent behavior. A leading underscore signals that an attribute is intended for internal use.

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def grade(self):
        return "Pass" if self.marks >= 40 else "Fail"

    def __str__(self):
        return f"{self.name}: {self.marks} ({self.grade()})"

class GradStudent(Student):
    def __init__(self, name, marks, thesis):
        super().__init__(name, marks)
        self.thesis = thesis
```

## Experimental procedure

1. Run each task file and enter the requested values.
2. Compare the output with the sample answers; for the bank account, enter a too-large withdrawal followed by a valid one.
3. Show the working output to the instructor for signature.

## Lab tasks and correct sample answers

| No. | Task / file | Sample input | Correct output |
|---|---|---|---|
| 1 | Rectangle — `task_1_rectangle.py` | length `5`, width `3` | Area: 15; Perimeter: 16 |
| 2 | Bank account — `task_2_bank_account.py` | starting `100`, deposit `50`, withdrawals `200`, `30` | Withdrawal refused: insufficient balance.; Balance: 120 |
| 3 | Car speed — `task_3_car_speed.py` | start `10`, accelerate `5`, brake `30` | Speed: 0 |
| 4 | Animal inheritance — `task_4_animal_inheritance.py` | — | Animal makes a sound.; Woof!; Meow! |
| 5 | Library challenge — `task_5_library.py` | start `The Hobbit, Dune`, add `Foundation`, remove `Dune`, search `the` | Added: True; Removed: True; Matches: The Hobbit |

Rectangle dimensions and car changes cannot be negative. Braking clamps speed to zero. A bank withdrawal above the current balance is refused without changing the balance.

## Outcomes and results

- Create classes and objects with attributes and methods.
- Use inheritance and method overriding.
- Keep account state encapsulated and enforce class-level rules.
- The sample runs produce the outputs shown above.

**Instructor signature:** _______________________________

See [results screenshot](results.png) for captured sample runs of all five tasks.
