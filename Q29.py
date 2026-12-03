"""Assignment 4 - Question 29: Function to demonstrate positional arguments."""


def describe_student(name, age, course):
    """Display student details passed as positional arguments."""
    print(f"Name: {name}, Age: {age}, Course: {course}")


# Arguments are matched in exact parameter order
describe_student("Aarav", 20, "Computer Science")
describe_student("Diya", 21, "Data Science")
