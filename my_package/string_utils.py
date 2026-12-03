"""String utilities module inside my_package."""


def to_title_case(text):
    """Return text converted to title case."""
    return text.title()


def count_words(text):
    """Return the number of whitespace-separated words in text."""
    return len(text.split())
