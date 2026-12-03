"""Assignment 4 - Question 28: Function to calculate simple interest using arguments and a return statement."""


def calculate_simple_interest(principal, rate, time):
    """Return simple interest computed from principal, rate, and time."""
    return (principal * rate * time) / 100


p = float(input("Enter principal amount: "))
r = float(input("Enter rate of interest (%): "))
t = float(input("Enter time (years): "))

if p < 0 or r < 0 or t < 0:
    print("Values cannot be negative.")
else:
    si = calculate_simple_interest(p, r, t)
    print(f"Simple Interest: {si:.2f}")
