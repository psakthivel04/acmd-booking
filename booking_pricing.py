def price(reservation, base_fare=100):
    """Total fare for a reservation: one base fare per passenger."""
    return base_fare * len(reservation.get("passengers", []))
