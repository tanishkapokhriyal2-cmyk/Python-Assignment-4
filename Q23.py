"""Assignment 4 - Question 23: Write a function to calculate the average of a list of numbers."""


def calculate_average(numbers):
    """Return the arithmetic mean of numbers, or None if empty."""
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


values = [10, 20, 30, 40, 50]
avg = calculate_average(values)
print("Numbers:", values)
print(f"Average: {avg:.2f}")
