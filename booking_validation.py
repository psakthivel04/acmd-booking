def validate(reservation):
    """A reservation can be booked only if it has an id and at least one passenger."""
    return bool(reservation.get("id")) and len(reservation.get("passengers", [])) > 0
