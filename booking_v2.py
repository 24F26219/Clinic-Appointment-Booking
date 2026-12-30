"""Clinic appointment booking - version 2.0 (implements BR1 and CR-01)."""

def book_appointment(patient_id, requested_time, schedule):
    if not patient_id:
        return "INVALID_PATIENT"
    # CR-01: a patient may hold only one appointment in a day's schedule
    for slot in schedule:
        if slot["patient"] == patient_id:
            return "PATIENT_ALREADY_HAS_BOOKING"
    for slot in schedule:
        if slot["time"] == requested_time:
            if slot["patient"] is None:
                slot["patient"] = patient_id
                return "CONFIRMED"
            return "ALREADY_BOOKED"
    return "SLOT_NOT_FOUND"


if __name__ == "__main__":
    today = [{"time": "09:00", "patient": None},
             {"time": "09:30", "patient": None}]
    print(book_appointment("P001", "09:00", today))
    print(book_appointment("P001", "09:30", today))
