"""Assignment 4 - Question 1: Demonstrate the use of abs(), round() and pow() functions."""

num = float(input("Enter a negative or decimal number: "))
base = float(input("Enter base for power calculation: "))
exponent = float(input("Enter exponent: "))

print(f"abs({num}) = {abs(num)}")
print(f"round({num}, 2) = {round(num, 2)}")
print(f"pow({base}, {exponent}) = {pow(base, exponent)}")
