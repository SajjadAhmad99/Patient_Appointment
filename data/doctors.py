import json

DOCTOR_FILE = "data/doctors.json"


def load_doctors():

    try:

        with open(
            DOCTOR_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):

        return {}


def save_doctors(doctors):

    with open(
        DOCTOR_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            doctors,
            file,
            indent=4
        )


def doctor_slot_available(
    doctor_name: str,
    date: str,
    time: str
):

    doctors = load_doctors()

    doctor_name = doctor_name.strip()

    if doctor_name not in doctors:
        return False

    doctor = doctors[doctor_name]

    for appointment in doctor["appointments"]:

        if (
            appointment["date"].strip().lower()
            == date.strip().lower()
            and
            appointment["time"].strip().lower()
            == time.strip().lower()
        ):

            return False

    return True

def add_doctor_appointment(
    doctor_name: str,
    patient_id: str,
    patient_name: str,
    date: str,
    time: str
):

    doctors = load_doctors()

    if doctor_name not in doctors:

        return False

    doctors[doctor_name]["appointments"].append({

        "patient_id": patient_id,

        "patient_name": patient_name,

        "date": date,

        "time": time

    })

    save_doctors(doctors)

    return True

