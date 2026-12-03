"""Assignment 4 - Question 37: Demonstrate the use of global variables inside a function."""

college_name = "Institute of Technology"


def show_college():
    """Access a global variable inside a function."""
    print("Inside function -> College Name:", college_name)


print("Outside function -> College Name:", college_name)
show_college()
