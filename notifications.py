"""Create notification messages for booking updates."""


def booking_notification(student_id, status):
    """Return a message for a booking status."""
    messages = {
        "confirmed": "Your school trip booking is confirmed.",
        "held": "Your booking is on hold while parent consent is pending.",
        "cancelled": "Your booking was cancelled because parent consent was not received within 48 hours.",
        "waiting_list": "The bus is full. You have been added to the waiting list.",
        "closed": "Bookings are closed for this trip.",
    }

    if status not in messages:
        raise ValueError("Unknown booking status.")

    return f"Booking update for {student_id}: {messages[status]}"


def waiting_list_notification(student_id):
    """Return a waiting-list notification."""
    return booking_notification(student_id, "waiting_list")
