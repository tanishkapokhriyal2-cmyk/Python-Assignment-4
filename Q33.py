"""Assignment 4 - Question 33: Function that accepts a list as an argument and returns its largest element."""


def get_largest_element(items):
    """Return the largest element from a non-empty list."""
    if not items:
        return None
    largest = items[0]
    for item in items[1:]:
        if item > largest:
            largest = item
    return largest


numbers = [23, 87, 14, 96, 52]
print("List:", numbers)
print("Largest element:", get_largest_element(numbers))
