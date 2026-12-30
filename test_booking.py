import importlib.util, sys, unittest

# Change FILE to your own file name, e.g. "12345.py"
FILE = sys.argv.pop(1) if len(sys.argv) > 1 else "YourID.py"
spec = importlib.util.spec_from_file_location("booking", FILE)
booking = importlib.util.module_from_spec(spec)
spec.loader.exec_module(booking)
book = booking.book_appointment

def day():
    return [{"time": "09:00", "patient": None}, {"time": "09:30", "patient": "P002"}]

class BasisPathTests(unittest.TestCase):
    def test_tc01_invalid_patient(self):
        self.assertEqual(book("", "09:00", day()), "INVALID_PATIENT")
    def test_tc02_empty_schedule(self):
        self.assertEqual(book("P001", "09:00", []), "SLOT_NOT_FOUND")
    def test_tc03_free_slot(self):
        s = day()
        self.assertEqual(book("P001", "09:00", s), "CONFIRMED")
        self.assertEqual(s[0]["patient"], "P001")
    def test_tc04_booked_slot(self):
        s = day()
        self.assertEqual(book("P001", "09:30", s), "ALREADY_BOOKED")
        self.assertEqual(s[1]["patient"], "P002")
    def test_tc05_unknown_time(self):
        self.assertEqual(book("P001", "17:00", day()), "SLOT_NOT_FOUND")

    @unittest.skipUnless("PATIENT_ALREADY_HAS_BOOKING" in open(FILE).read(), "version 2 only")
    def test_tc06_patient_already_booked(self):
        self.assertEqual(book("P002", "09:00", day()), "PATIENT_ALREADY_HAS_BOOKING")

if __name__ == "__main__":
    unittest.main(verbosity=2)
