"""
Core booking rules for the School Trip Booking System.

PROJECT NOTE:
This starter version contains one intentional bug in booking_status().
The team should find and fix it using the tests.
"""

BUS_CAPACITY = 45
BOOKING_CUTOFF_DAYS = 3
CONSENT_HOLD_HOURS = 48


def can_book(booked_seats, days_before_trip):
    """Return 'booked', 'waiting_list', or 'closed'."""
    if booked_seats < 0 or days_before_trip < 0:
        raise ValueError("Seat count and days before the trip cannot be negative.")

    if days_before_trip <= BOOKING_CUTOFF_DAYS:
        return "closed"

    if booked_seats >= BUS_CAPACITY:
        return "waiting_list"

    return "booked"


def booking_status(has_consent, hours_since_booking):
    """Return 'confirmed', 'held', or 'cancelled'."""
    if hours_since_booking < 0:
        raise ValueError("Hours since booking cannot be negative.")

    if has_consent:
        return "confirmed"

    # INTENTIONAL STARTER BUG:
    # At exactly 48 hours this returns 'held', but it should be 'cancelled'.
    if hours_since_booking <= CONSENT_HOLD_HOURS:
        return "held"

    return "cancelled"
