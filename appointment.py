
from datetime import datetime


appointments = []


def book_appointment(patient, doctor, date, time):
    if not patient.strip():
        raise ValueError("Patient name cannot be empty")

    if not doctor.strip():
        raise ValueError("Doctor name cannot be empty")

    appointment_date = datetime.strptime(date, "%Y-%m-%d").date()

    if appointment_date < datetime.today().date():
        raise ValueError("Appointment date cannot be in the past")

    appointment = {
        "id": len(appointments) + 1,
        "patient": patient.strip(),
        "doctor": doctor.strip(),
        "date": date,
        "time": time,
        "status": "Booked"
    }

    appointments.append(appointment)
    return appointment


def get_appointments():
    return appointments


def cancel_appointment(appointment_id):
    for appointment in appointments:
        if appointment["id"] == appointment_id:
            appointment["status"] = "Cancelled"
            return True

    return False
