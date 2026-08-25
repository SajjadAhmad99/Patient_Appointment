from encodings import johab
from shlex import join

from state.state import PatientState

from data.patients import (get_or_create_patient,add_patient_appointment,patient_has_same_doctor_on_date)

from data.doctors import (doctor_slot_available,add_doctor_appointment)
from data.data import get_doctors

def apointment_agent(state: PatientState):

    # Patient name
    if state.patient_name is None:

        state.current_step = "patient_name"

        return state.questions.patient_name


    # Doctor
    if state.doctor_name is None:

        state.current_step = "doctor_name"
        doctors=get_doctors()
        doctor_list=[]
        for doctor in doctors:
            doctor_list.append(f"{doctor['name']} - {doctor['specialization']}")
                              

        return (
            f"{state.questions.doctor_name}\n\n"
                 + "\n".join(doctor_list)
        )
        # return state.questions.doctor_name


    # Date
    if state.date is None:

        state.current_step = "date"

        return state.questions.date


    # Time
    if state.time is None:

        state.current_step = "time"

        return state.questions.time

    # Change doctor or date
    if state.current_step == "change_doctor_or_date":

        return (
            "Would you like to change the doctor or the date?\n"
            "Please enter: doctor or date"
        )


    # Change doctor
    if state.current_step == "change_doctor":

        state.confirm = None

        return state.questions.doctor_name


    # Change date
    if state.current_step == "change_date":

        state.confirm = None

        return state.questions.date


    # Confirmation
    if state.confirm is None:

        state.current_step = "confirm"

        return (
            "Please confirm your appointment:\n\n"
            f"Patient: {state.patient_name}\n"
            f"Doctor: {state.doctor_name}\n"
            f"Date: {state.date}\n"
            f"Time: {state.time}\n\n"
            f"{state.questions.confirm}"
        )


    # Confirm
    if state.confirm is True:

        # Get patient
        patient_id = get_or_create_patient(
            state.patient_name
        )

        state.patient_id = patient_id


        # RULE 1:
        # Same patient + same doctor + same date
        # Check if patient already has this doctor on this date
        if patient_has_same_doctor_on_date(
            patient_id,
            state.doctor_name,
            state.date
        ):

            state.confirm = None
            state.current_step = "change_doctor_or_date"

            return (
                f"You already have an appointment with "
                f"{state.doctor_name} on {state.date}.\n\n"
                "Would you like to change the doctor or the date?"
            )


        # RULE 2:
        # Same doctor + same date + same time
        if not doctor_slot_available(
            state.doctor_name,
            state.date,
            state.time
        ):

            state.current_step = "time"

            state.confirm = None

            return (
                f"{state.doctor_name} is already booked "
                f"on {state.date} at {state.time}.\n\n"
                "Please choose another time."
            )


        # Save patient history
        add_patient_appointment(
            patient_id=patient_id,
            doctor_name=state.doctor_name,
            date=state.date,
            time=state.time
        )


        # Save doctor schedule
        add_doctor_appointment(
            doctor_name=state.doctor_name,
            patient_id=patient_id,
            patient_name=state.patient_name,
            date=state.date,
            time=state.time
        )


        state.appointment_saved = True

        state.current_step = "completed"


        return (
            "Your appointment has been booked successfully.\n\n"
            f"Patient ID: {state.patient_id}\n"
            f"Patient: {state.patient_name}\n"
            f"Doctor: {state.doctor_name}\n"
            f"Date: {state.date}\n"
            f"Time: {state.time}"
        )


    # No
    if state.confirm is False:

        state.current_step = "cancelled"

        return "Your appointment has been cancelled."