"""User-defined module for student marks calculation (Assignment 4 Question 49)."""


def calculate_total(marks_list):
    """Return the sum of marks in marks_list."""
    return sum(marks_list)


def calculate_percentage(marks_list, max_marks_per_subject=100):
    """Return percentage score across all subjects."""
    if not marks_list:
        return 0.0
    total = calculate_total(marks_list)
    max_total = len(marks_list) * max_marks_per_subject
    return (total / max_total) * 100


def assign_grade(percentage):
    """Return letter grade based on percentage."""
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "F"
