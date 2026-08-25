import json

PATIENT_FILE = "data/patient.json"


def load_patients():

    try:
        with open(PATIENT_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def save_patients(patients):

    with open(PATIENT_FILE, "w", encoding="utf-8") as file:

        json.dump(
            patients,
            file,
            indent=4
        )


def get_or_create_patient(patient_name: str):

    patients = load_patients()

    patient_name = patient_name.strip()

    # Find existing patient
    for patient_id, patient in patients.items():

        if patient["name"].strip().lower() == patient_name.lower():

            return patient_id

    # Create new patient
    patient_id = str(len(patients) + 1)

    patients[patient_id] = {
        "patient_id": patient_id,
        "name": patient_name,
        "appointments": []
    }

    save_patients(patients)

    return patient_id


def add_patient_appointment(
    patient_id: str,
    doctor_name: str,
    date: str,
    time: str
):

    patients = load_patients()

    if patient_id not in patients:
        return False

    patient = patients[patient_id]

    appointment_id = len(patient["appointments"]) + 1

    appointment = {
        "appointment_id": appointment_id,
        "doctor": doctor_name,
        "date": date,
        "time": time,
        "status": "confirmed"
    }

    patient["appointments"].append(appointment)

    save_patients(patients)

    return True

def patient_has_same_doctor_on_date(
    patient_id: str,
    doctor_name: str,
    date: str
):

    patients = load_patients()

    if patient_id not in patients:
        return False

    patient = patients[patient_id]

    for appointment in patient["appointments"]:

        same_doctor = (
            appointment["doctor"].strip().lower()
            == doctor_name.strip().lower()
        )

        same_date = (
            appointment["date"].strip().lower()
            == date.strip().lower()
        )

        if same_doctor and same_date:

            return True

    return False

def find_appointment(
    patient_name: str,
    doctor_name: str,
    date: str
):
    patients = load_patients()

    for patient in patients.values():

        if patient["name"].lower() != patient_name.lower():
            continue

        for appointment in patient.get("appointments", []):

            if (
                appointment["doctor"].lower()
                == doctor_name.lower()
                and appointment["date"].lower()
                == date.lower()
                
                and appointment["status"] == "confirmed"
            ):

                return {
                    "patient_id": patient["patient_id"],
                    "appointment_id": appointment["appointment_id"],
                    "patient_name": patient["name"],
                    "doctor": appointment["doctor"],
                    "date": appointment["date"],
                }

    return None

def cancel_appointment(
    patient_name: str,
    doctor_name: str,
    date: str
):

    patients = load_patients()

    for patient in patients.values():

        if patient["name"].lower() != patient_name.lower():
            continue

        for appointment in patient.get("appointments", []):

            if (
                appointment["doctor"].lower()
                == doctor_name.lower()
                and appointment["date"].lower()
                == date.lower()
                
                and appointment["status"] == "confirmed"
            ):

                appointment["status"] = "cancelled"

                save_patients(patients)

                return True

    return False