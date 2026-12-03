"""Assignment 4 - Question 49: Use a user-defined module for student marks calculation."""

import student_marks

marks = []
for i in range(1, 6):
    score = float(input(f"Enter marks for subject {i} (out of 100): "))
    marks.append(score)

total = student_marks.calculate_total(marks)
percentage = student_marks.calculate_percentage(marks)
grade = student_marks.assign_grade(percentage)

print(f"Total Marks : {total:.2f}")
print(f"Percentage  : {percentage:.2f}%")
print(f"Grade       : {grade}")
