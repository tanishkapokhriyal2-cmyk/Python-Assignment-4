"""Assignment 4 - Question 30: Function to demonstrate keyword arguments."""


def book_ticket(passenger_name, destination, seat_class):
    """Display booking details passed via keyword arguments."""
    print(f"Passenger: {passenger_name} | Destination: {destination} | Class: {seat_class}")


# Order does not matter when using keyword arguments
book_ticket(seat_class="Economy", passenger_name="Kabir", destination="New Delhi")
book_ticket(destination="Mumbai", seat_class="Business", passenger_name="Sara")
