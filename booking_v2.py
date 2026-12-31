
"""Clinic appointment booking - version 2.1.
Implements BR1 and appointment reminder preparation.
"""

from datetime import datetime, timedelta


def book_appointment(patient_id, requested_time, schedule):
    if not patient_id:
        return "INVALID_PATIENT"

    # A patient may hold only one appointment.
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


def prepare_reminder(appointment, current_time):
    """
    Prepare a reminder when the appointment is
    between 23h45m and 24h15m away.
    """

    if appointment.get("status") != "CONFIRMED":
        return "NOT_CONFIRMED"

    contact = appointment.get("contact")
    if not contact:
        return "INVALID_CONTACT"

    appointment_time = appointment.get("appointment_time")

    if not isinstance(appointment_time, datetime):
        return "INVALID_APPOINTMENT_TIME"

    if appointment_time.tzinfo != current_time.tzinfo:
        return "TIMEZONE_MISMATCH"

    reminder_start = appointment_time - timedelta(hours=24, minutes=15)
    reminder_end = appointment_time - timedelta(hours=23, minutes=45)

    if not reminder_start <= current_time <= reminder_end:
        return "NOT_DUE"

    message = (
        f"Reminder: Patient {appointment['patient_id']}, "
        f"your appointment is scheduled for "
        f"{appointment_time.strftime('%Y-%m-%d %H:%M')}."
    )

    return {
        "status": "READY",
        "patient_id": appointment["patient_id"],
        "contact": contact,
        "message": message
    }


if __name__ == "__main__":
    today = [
        {"time": "09:00", "patient": None},
        {"time": "09:30", "patient": None}
    ]

    print(book_appointment("P001", "09:00", today))
    print(book_appointment("P001", "09:30", today))
