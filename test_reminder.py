
import unittest
from datetime import datetime, timedelta
from booking_v2 import prepare_reminder


class ReminderTests(unittest.TestCase):

    def setUp(self):
        self.appointment_time = datetime(2027, 1, 2, 10, 0)
        self.current_time = self.appointment_time - timedelta(hours=24)

        self.appointment = {
            "patient_id": "P003",
            "contact": "patient@example.com",
            "status": "CONFIRMED",
            "appointment_time": self.appointment_time
        }

    def test_reminder_ready_within_24_hours(self):
        result = prepare_reminder(
            self.appointment, self.current_time
        )
        self.assertEqual(result["status"], "READY")

    def test_reminder_not_due_too_early(self):
        current = self.appointment_time - timedelta(hours=25)
        result = prepare_reminder(self.appointment, current)
        self.assertEqual(result, "NOT_DUE")

    def test_unconfirmed_appointment(self):
        self.appointment["status"] = "PENDING"
        result = prepare_reminder(self.appointment, self.current_time)
        self.assertEqual(result, "NOT_CONFIRMED")

    def test_missing_contact(self):
        self.appointment["contact"] = ""
        result = prepare_reminder(self.appointment, self.current_time)
        self.assertEqual(result, "INVALID_CONTACT")

    def test_reminder_message_content(self):
        result = prepare_reminder(self.appointment, self.current_time)
        self.assertIn("P003", result["message"])
        self.assertIn("2027-01-02 10:00", result["message"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
