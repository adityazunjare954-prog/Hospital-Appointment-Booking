
import time
from appointment import (
    book_appointment,
    get_appointments,
    cancel_appointment
)


def main():
    start_time = time.perf_counter()

    print("\n===== HOSPITAL APPOINTMENT BOOKING =====")

    while True:
        print("\n1. Book Appointment")
        print("2. View Appointments")
        print("3. Cancel Appointment")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                patient = input("Patient name: ")
                doctor = input("Doctor name: ")
                date = input("Date (YYYY-MM-DD): ")
                appointment_time = input("Time: ")

                result = book_appointment(
                    patient, doctor, date, appointment_time
                )
                print("\nAppointment booked successfully!")
                print(result)

            elif choice == "2":
                records = get_appointments()

                if not records:
                    print("No appointments found.")
                else:
                    for record in records:
                        print(record)

            elif choice == "3":
                appointment_id = int(
                    input("Enter appointment ID: ")
                )

                if cancel_appointment(appointment_id):
                    print("Appointment cancelled.")
                else:
                    print("Appointment not found.")

            elif choice == "4":
                break

            else:
                print("Invalid choice. Try again.")

        except (ValueError, TypeError) as error:
            print("Error:", error)

    elapsed = time.perf_counter() - start_time
    print(f"\nExecution time: {elapsed:.6f} seconds")


if __name__ == "__main__":
    main()
