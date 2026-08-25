import json
import os


APPOINTMENTS_FILE = "appointments.json"


def load_appointments():

    if not os.path.exists(APPOINTMENTS_FILE):
        return []

    with open(
        APPOINTMENTS_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def save_appointments(appointments):

    with open(
        APPOINTMENTS_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            appointments,
            file,
            indent=4,
            ensure_ascii=False
        )


def is_slot_available(
    doctor: str,
    date: str,
    time: str
) -> bool:

    appointments = load_appointments()

    for appointment in appointments:

        if (
            appointment["doctor"].lower() == doctor.lower()
            and appointment["date"] == date
            and appointment["time"].lower() == time.lower()
        ):
            return False

    return True


def book_appointment(
    patient_name: str,
    doctor: str,
    date: str,
    time: str
):

    appointments = load_appointments()

    appointment_id = (
        f"APT-{len(appointments) + 1}"
    )

    appointment = {
        "appointment_id": appointment_id,
        "patient_name": patient_name,
        "doctor": doctor,
        "date": date,
        "time": time
    }

    appointments.append(appointment)

    save_appointments(appointments)

    return appointment


def get_patient_appointments(
    patient_name: str
):

    appointments = load_appointments()

    return [
        appointment
        for appointment in appointments
        if appointment["patient_name"].lower()
        == patient_name.lower()
    ]


def find_appointment(
    appointment_id: str
):

    appointments = load_appointments()

    for appointment in appointments:

        if (
            appointment["appointment_id"].lower()
            == appointment_id.lower()
        ):
            return appointment

    return None


def cancel_appointment(
    appointment_id: str
):

    appointments = load_appointments()

    appointment = find_appointment(
        appointment_id
    )

    if appointment is None:
        return False

    appointments = [
        item
        for item in appointments
        if item["appointment_id"].lower()
        != appointment_id.lower()
    ]

    save_appointments(appointments)

    return True