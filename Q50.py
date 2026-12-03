"""Assignment 4 - Question 50: Create a user-defined package with two modules and import functions from both."""

from my_package.math_utils import is_even, power
from my_package.string_utils import count_words, to_title_case

print("power(2, 6) =", power(2, 6))
print("is_even(14) =", is_even(14))

sample_sentence = "python packages organize modules cleanly"
print("Title case:", to_title_case(sample_sentence))
print("Word count:", count_words(sample_sentence))
