"""Assignment 4 - Question 40: Demonstrate how local variables behave when two different functions use variables with the same name."""


def function_one():
    """Use a local variable named 'score'."""
    score = 85
    print("Inside function_one, score =", score)


def function_two():
    """Use an independent local variable also named 'score'."""
    score = 99
    print("Inside function_two, score =", score)


function_one()
function_two()
function_one()
