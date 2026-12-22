"""Booking records and waiting-list handling."""

from rules import can_book, booking_status


def create_booking(student_id, booked_seats, days_before_trip,
                   has_consent, hours_since_booking=0):
    """Create a booking record using the project's rules."""
    seat_decision = can_book(booked_seats, days_before_trip)
    consent_decision = booking_status(has_consent, hours_since_booking)

    if seat_decision == "closed":
        overall_status = "closed"
    elif seat_decision == "waiting_list":
        overall_status = "waiting_list"
    else:
        overall_status = consent_decision

    return {
        "student_id": student_id,
        "seat_decision": seat_decision,
        "consent_status": consent_decision,
        "status": overall_status,
    }


def add_to_waiting_list(booking, waiting_list):
    """Add a waiting-list booking to the supplied list."""
    if booking.get("status") != "waiting_list":
        raise ValueError("Only waiting-list bookings can be added.")
    waiting_list.append(booking)
    return waiting_list


def get_waiting_list(waiting_list):
    """Return a copy of the current waiting list."""
    return list(waiting_list)
