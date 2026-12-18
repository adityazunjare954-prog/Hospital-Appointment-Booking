
import pytest
from appointment import (
    appointments,
    book_appointment,
    get_appointments,
    cancel_appointment
)


@pytest.fixture(autouse=True)
def reset_appointments():
    appointments.clear()


def test_book_appointment():
    result = book_appointment(
        "Rahul", "Dr. Sharma", "2027-01-20", "10:00 AM"
    )
    assert result["status"] == "Booked"


def test_empty_patient():
    with pytest.raises(ValueError):
        book_appointment(
            "", "Dr. Sharma", "2027-01-20", "10:00 AM"
        )


def test_view_appointments():
    book_appointment(
        "Rahul", "Dr. Sharma", "2027-01-20", "10:00 AM"
    )
    assert len(get_appointments()) == 1


def test_cancel_appointment():
    book_appointment(
        "Rahul", "Dr. Sharma", "2027-01-20", "10:00 AM"
    )
    assert cancel_appointment(1) is True
    assert get_appointments()[0]["status"] == "Cancelled"


def test_invalid_appointment_id():
    assert cancel_appointment(99) is False
