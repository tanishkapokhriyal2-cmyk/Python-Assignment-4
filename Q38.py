"""Assignment 4 - Question 38: Demonstrate the difference between local and global variables having the same name."""

value = "Global Value"


def show_scope():
    """Define a local variable with the same name as the global variable."""
    value = "Local Value"
    print("Inside function, value =", value)


print("Before function call, global value =", value)
show_scope()
print("After function call, global value =", value)
