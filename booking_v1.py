"""Clinic appointment booking - version 1.0 (implements BR1)."""

def book_appointment(patient_id, requested_time, schedule):
    if not patient_id:
        return "INVALID_PATIENT"
    for slot in schedule:
        if slot["time"] == requested_time:
            if slot["patient"] is None:
                slot["patient"] = patient_id
                return "CONFIRMED"
            return "ALREADY_BOOKED"
    return "SLOT_NOT_FOUND"


if __name__ == "__main__":
    today = [{"time": "09:00", "patient": None},
             {"time": "09:30", "patient": "P002"}]
    print(book_appointment("P001", "09:00", today))
    print(book_appointment("P003", "09:30", today))
