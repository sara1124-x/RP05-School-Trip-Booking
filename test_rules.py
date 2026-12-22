"""Tests for the School Trip Booking System rules."""

import unittest
from rules import can_book, booking_status


class TestBookingRules(unittest.TestCase):

    def test_booking_allowed_when_seats_available_and_before_cutoff(self):
        self.assertEqual(can_book(20, 5), "booked")

    def test_full_bus_places_student_on_waiting_list(self):
        self.assertEqual(can_book(45, 5), "waiting_list")

    def test_booking_closed_at_three_days_before_trip(self):
        self.assertEqual(can_book(20, 3), "closed")

    def test_no_consent_is_cancelled_at_exactly_48_hours(self):
        # Expected to fail until the intentional bug in rules.py is fixed.
        self.assertEqual(booking_status(False, 48), "cancelled")


if __name__ == "__main__":
    unittest.main()
