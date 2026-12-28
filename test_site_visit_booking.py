import unittest

from site_visit_booking import BUSY, REQUESTS, run


class SiteVisitBookingTest(unittest.TestCase):
    def setUp(self):
        self.rows = {row["name"]: row for row in run(REQUESTS, BUSY)}

    def test_free_slot_is_booked(self):
        self.assertTrue(self.rows["Ravi Demo"]["booked"])

    def test_busy_slot_is_refused_and_other_times_are_offered(self):
        row = self.rows["Asha Demo"]
        self.assertEqual(row["problem"], "slot is taken")
        self.assertEqual(row["options"], ["2027-01-09T10:00", "2027-01-09T13:00", "2027-01-09T14:00"])

    def test_two_people_cannot_book_the_same_slot(self):
        # Ravi and Tara both ask for 15:00. Ravi asked first.
        self.assertFalse(self.rows["Tara Demo"]["booked"])

    def test_time_outside_visiting_hours_is_refused(self):
        self.assertEqual(self.rows["Meera Demo"]["problem"], "outside visiting hours")

    def test_unclear_date_gets_a_question(self):
        self.assertIn("Please send a date", self.rows["Kabir Demo"]["message"])


if __name__ == "__main__":
    unittest.main()
