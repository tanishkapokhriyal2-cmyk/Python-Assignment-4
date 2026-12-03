"""Assignment 4 - Question 39: Modify a global variable inside a function using the global keyword."""

counter = 0


def increment_counter():
    """Modify the global counter variable using the global keyword."""
    global counter
    counter += 1
    print("Inside function, counter incremented to:", counter)


print("Initial counter:", counter)
increment_counter()
increment_counter()
print("Final global counter:", counter)
