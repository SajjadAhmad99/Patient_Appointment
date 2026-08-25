DOCTORS = [
    {
        "id": 1,
        "name": "Dr. Arfa",
        "specialization": "Cardiologist",
        "available_days": ["Monday", "Wednesday", "Friday"]
    },
    {
        "id": 2,
        "name": "Dr. Aima",
        "specialization": "Dermatologist",
        "available_days": ["Tuesday", "Thursday", "Saturday"]
    },
    {
        "id": 3,
        "name": "Dr. Fahham",
        "specialization": "General Physician",
        "available_days": [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday"
        ]
    },
    {
        "id": 4,
        "name": "Dr. Arya",
        "specialization": "Gynecologist",
        "available_days": ["Monday", "Wednesday", "Saturday"]
    }
]

def get_doctors():

    return DOCTORS


def find_doctor(doctor_name : str):

    for doctor in DOCTORS:
        if doctor["name"].lower() == doctor_name.lower():
            return doctor

    return None

def is_doctor_available_on_date(
    doctor_name: str,
    appointment_date
):

    doctor = find_doctor(doctor_name)

    if doctor is None:
        return False

    day_name = appointment_date.strftime("%A")

    return day_name in doctor["available_days"]

def get_doctor_available_days(doctor_name: str):

    doctor = find_doctor(doctor_name)

    if doctor is None:
        return []

    return doctor["available_days"]