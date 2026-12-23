"""Booking rules for the school trip.

Rules
- The bus has 45 seats.
- Booking closes 3 days before the trip.
- When the bus is full, new bookings go on the waiting list.
- Special rule: a booking without parent consent is held for 48 hours.
  Then it is cancelled.
"""

BUS_SEATS = 45
CLOSE_DAYS = 3
CONSENT_HOURS = 48


def can_book(booked_seats, days_before_trip):
    """Decide what happens when a student tries to book a seat.

    Input:  booked_seats (seats already booked), days_before_trip (days left)
    Output: "booked", "waiting_list" or "closed"
    If input is wrong (a negative number): returns "closed"
    """
    if booked_seats < 0 or days_before_trip < 0:
        return "closed"
    if days_before_trip <= CLOSE_DAYS:
        return "closed"
    if booked_seats >= BUS_SEATS:
        return "waiting_list"
    return "booked"


def booking_status(has_consent, hours_since_booking):
    """Give the status of a booking.

    Input:  has_consent (True or False), hours_since_booking (hours)
    Output: "confirmed", "held" or "cancelled"
    If input is wrong (a negative number): returns "cancelled"
    """
    if hours_since_booking < 0:
        return "cancelled"
    if has_consent:
        return "confirmed"
    if hours_since_booking >= CONSENT_HOURS:
        return "cancelled"
    return "held"
