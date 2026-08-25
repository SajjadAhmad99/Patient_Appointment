from datetime import datetime

from state.state import PatientState
from data.doctors import find_doctor, get_doctors
from data.appointments import (
    is_slot_available,
    book_appointment
)


def validate_date(date_value: str) -> bool:

    if not date_value:
        return False

    try:
        appointment_date = datetime.strptime(
            date_value,
            "%Y-%m-%d"
        ).date()

        today = datetime.today().date()

        return appointment_date >= today

    except (ValueError, TypeError):
        return False


# def appointment_agent(state) :

#     doctors = get_doctors()

#     if state["doctor"] is None:
#         if not state["patient_name"] :
        
#                 state["current_step"] = "patient_name"
        
#                 state["response"] = (
#                     "Could you please tell me your name?"
#                 )
        
#                 return 

#         state["current_step"] = "doctor"

#         doctor_list = []

#         for doctor in doctors:

#             doctor_list.append(
#                 f"> {doctor['name']} - "
#                 f"{doctor['specialization']}\n"
#             )


#         state["response"] = (
#             "Sure. Which doctor would you like to see?\n"
#             + "".join(doctor_list)
#         )

#         return state
def appointment_agent(state):

    doctors = get_doctors()

    # STEP 1: Patient name
    if not state["patient_name"]:

        state["current_step"] = "patient_name"

        state["response"] = (
            "Please enter your name."
        )

        return state

    # STEP 2: Doctor
    if state["doctor"] is None:

        state["current_step"] = "doctor"

        doctor_list = []

        for doctor in doctors:

            doctor_list.append(
                f"> {doctor['name']} - "
                f"{doctor['specialization']}\n"
            )

        state["response"] = (
            "Sure. Which doctor would you like to see?\n"
            + "".join(doctor_list)
        )

        return state

    doctor = find_doctor(state["doctor"])

    if doctor is None:

        state["current_step"] = "doctor"

        state["response"] = (
            f"Sorry, {state['doctor']} is not available. "
            "Please choose a doctor from our available doctors."
        )

        state["doctor"] = None

        return state

    if state["date"] is None:

        state["current_step"] = "date"

        state["response"] = (
            f"{doctor['name']} is available. "
            "You day or date you prefer "
            
        )

        return state

    if not validate_date(state["date"]):

        state["current_step"] = "date"

        state["response"] = (
            "The date is not valid. "
            "Please provide a valid future date."
        )

        state["date"] = None

        return state

    appointment_date = datetime.strptime(state["date"],"%Y-%m-%d").date()

    day_name = appointment_date.strftime("%A")

    if day_name not in doctor["available_days"]:

        state["current_step"] = "date"

        available_days = ", ".join(
            doctor["available_days"]
        )

        state["response"] = (
            f"Sorry, {doctor['name']} is not available "
            f"on {day_name}.\n\n"
            f"Available days: {available_days}\n\n"
            "Please choose another date."
        )

        state["date"] = None

        return state

    if state["time"] is None:

        state["current_step"] = "time"

        state["response"] = (
            "What time would you prefer?"
        )
        state["time"] = None

        return state

    if not is_slot_available(
        state["doctor"],
        state["date"],
        state["time"]
    ):

        state["current_step"] = "time"

        state["response"] = (
            "Sorry, this time slot is already booked. "
            "Please choose another time."
        )

        state["time"] = None

        return state


    

    if not state["appointment_confirmed"]:

        state["current_step"] = "confirmation"

        state["response"] = (
            "Please confirm your appointment:\n\n"
            f"Doctor: {doctor['name']}\n"
            f"Patient: {state['patient_name']}\n"
            f"Date: {state['date']}\n"
            f"Time: {state['time']}\n\n"
            "Would you like me to confirm this appointment? "
            "Please say yes or no."
        )

        return state

    appointment = book_appointment(
        patient_name=state["patient_name"],
        doctor=state["doctor"],
        date=state["date"],
        time=state["time"]
    )

    state["current_step"] = "completed"

    state["appointment_id"] = (
        f"APT-{len(appointment)}"
    )

    state["response"] = (
        "Your appointment has been booked successfully.\n\n"
        f"Appointment ID: {state['appointment_id']}\n"
        f"Patient: {state['patient_name']}\n"
        f"Doctor: {doctor['name']}\n"
        f"Date: {state['date']}\n"
        f"Time: {state['time']}\n\n"
        "Is there anything else I can help you with?"
    )

    return state