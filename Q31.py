"""Assignment 4 - Question 31: Function to demonstrate default arguments."""


def greet_user(name, greeting="Hello"):
    """Greet the user with a default greeting if none is provided."""
    print(f"{greeting}, {name}!")


greet_user("Ananya")
greet_user("Rohan", "Good morning")
