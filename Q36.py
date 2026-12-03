"""Assignment 4 - Question 36: Demonstrate the use of local variables inside a function."""


def compute_discount():
    """Demonstrate local variables scoped strictly inside the function."""
    price = 500
    discount = 50
    final_price = price - discount
    print("Inside function -> price:", price, ", discount:", discount, ", final_price:", final_price)


compute_discount()
print("Local variables (price, discount, final_price) only exist inside compute_discount().")
