DOCTORS = [
    {
        "name": "Dr. Arfa",
        "specialization": "Cardiologist",
        "available_days": ["Monday", "Wednesday", "Friday"],
        "timings": "09:00 AM - 01:00 PM"
    },
    {
        "name": "Dr. Aima",
        "specialization": "Dermatologist",
        "available_days": ["Tuesday", "Thursday", "Saturday"],
        "timings": "10:00 AM - 02:00 PM"
    },
    {
        "name": "Dr. Fahham",
        "specialization": "General Physician",
        "available_days": [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday"
        ],
        "timings": "09:00 AM - 05:00 PM"
    },
    {
        "name": "Dr. Arya",
        "specialization": "Gynecologist",
        "available_days": ["Monday", "Wednesday", "Saturday"],
        "timings": "11:00 AM - 03:00 PM"
    }
]


def get_doctors():
    return DOCTORS


def find_doctor(name: str):

    for doctor in DOCTORS:

        if doctor["name"].lower() == name.lower():
            return doctor

    return None