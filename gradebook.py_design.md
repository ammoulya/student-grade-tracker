```markdown
# gradebook.py - Design for Student Gradebook Management System

## Overview
This module contains a single class `Gradebook` which manages students, their grades across subjects, and provides various reports such as averages, top performers, failing students, and class averages. The design emphasizes self-contained functionality, input validation, and easy extensibility.

---

## Class: Gradebook

### Data Structures:
- `students`: A dictionary mapping student IDs (string/number) to student name (string).
- `grades`: A nested dictionary mapping student IDs to another dictionary mapping subject names (string) to a list of grades (ints 0-100).
- `passing_threshold`: A float or int that defines the minimum average grade required to not be considered failing (default can be 60).

### Methods:

#### 1. `__init__(self, passing_threshold: float = 60) -> None`
- Initializes the gradebook with empty records and a passing threshold.

#### 2. `add_student(self, student_id: str, student_name: str) -> None`
- Adds a new student to the system.
- Raises an exception if `student_id` already exists.

#### 3. `add_grade(self, student_id: str, subject: str, grade: int) -> None`
- Records a grade for a given student in a specific subject.
- Validates that the grade is in the inclusive range 0-100.
- Raises an exception if the student does not exist or grade is out of bounds.

#### 4. `get_student_average(self, student_id: str) -> float`
- Calculates and returns the average grade of the student across all subjects.
- If no grades exist, returns 0 or None (design choice: 0 recommended).
- Raises an exception if student doesn't exist.

#### 5. `get_top_performer(self, subject: str) -> tuple[str, float]`
- Returns a tuple `(student_id, average_grade)` for the student with the highest average grade in the specified subject.
- Computes average per student for the subject.
- Returns `(None, 0)` or raises an error if no grades exist for the subject. (Design: return `(None, 0)`)

#### 6. `list_failing_students(self) -> list[tuple[str, str, float]]`
- Returns a list of tuples `(student_id, student_name, average_grade)` for students who have an overall average below the passing threshold.
- Considers students with no grades as failing or not? Design: They are considered failing (average 0).

#### 7. `get_class_average_per_subject(self) -> dict[str, float]`
- Returns a dictionary mapping each subject to the average grade across all students who have grades in that subject.
- Ignores students without grades for a given subject.

#### 8. `get_all_students(self) -> list[tuple[str, str]]`
- Utility method: Returns a list of all `(student_id, student_name)` tuples registered in the Gradebook.
- Useful for UI or testing.

---

## Notes on Implementation:

- All methods should handle invalid input gracefully, raising `ValueError` or custom exceptions with clear messages.
- Internal data structures should be private to `Gradebook` class.
- The module contains only this one class.
- The design assumes student IDs are unique and immutable identifiers.
- Subjects are identified by string names and case-sensitive.
- Grades are integers in the range 0-100 inclusive.
- Average calculations use standard arithmetic mean.
- No dependencies on external libraries; all in pure Python.

---

## Summary of Class and Method Signatures

```python
class Gradebook:
    def __init__(self, passing_threshold: float = 60) -> None:
        ...

    def add_student(self, student_id: str, student_name: str) -> None:
        ...

    def add_grade(self, student_id: str, subject: str, grade: int) -> None:
        ...

    def get_student_average(self, student_id: str) -> float:
        ...

    def get_top_performer(self, subject: str) -> tuple[str | None, float]:
        ...

    def list_failing_students(self) -> list[tuple[str, str, float]]:
        ...

    def get_class_average_per_subject(self) -> dict[str, float]:
        ...

    def get_all_students(self) -> list[tuple[str, str]]:
        ...
```

This completes the detailed design for the engineer to implement a fully self-contained student gradebook management system.
```