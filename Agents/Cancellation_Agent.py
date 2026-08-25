from state.Cancellation_state import (CancellationState, CancellationQuestions)

from data.patients import (find_appointment,cancel_appointment)


questions = CancellationQuestions()


def cancellation_agent(
    state: CancellationState
):

    # 1. Patient name
    if state.patient_name is None:

        state.current_step = "patient_name"

        return questions.patient_name


    # 2. Doctor
    if state.doctor_name is None:

        state.current_step = "doctor_name"

        return questions.doctor_name


    # 3. Date
    if state.date is None:

        state.current_step = "date"

        return questions.date


    # 4. Time
    # if state.time is None:

    #     state.current_step = "time"

    #     return questions.time


    # 5. Find appointment
    if state.appointment_id is None:

        appointment = find_appointment(
            patient_name=state.patient_name,
            doctor_name=state.doctor_name,
            date=state.date     
        )

        if appointment is None:

            state.current_step = "not_found"

            return (
                "I could not find a confirmed appointment "
                "with these details.\n\n"
                f"Patient: {state.patient_name}\n"
                f"Doctor: {state.doctor_name}\n"
                f"Date: {state.date}\n"
                
                "Please check the appointment details."
            )

        state.patient_id = appointment["patient_id"]

        state.appointment_id = appointment["appointment_id"]


    # 6. Confirmation
    if state.confirm is None:

        state.current_step = "confirm"

        return (
            "Please confirm the appointment "
            "you want to cancel:\n\n"

            f"Patient: {state.patient_name}\n"
            f"Doctor: {state.doctor_name}\n"
            f"Date: {state.date}\n"
            

            f"{questions.confirm}"
        )


    # 7. Confirm cancellation
    if state.confirm is True:

        cancelled = cancel_appointment(
            patient_name=state.patient_name,
            doctor_name=state.doctor_name,
            date=state.date
            
        )

        if cancelled:

            state.cancellation_completed = True
            state.current_step = "completed"

            return (
                "Your appointment has been "
                "cancelled successfully.\n\n"

                f"Patient ID: {state.patient_id}\n"
                f"Patient: {state.patient_name}\n"
                f"Doctor: {state.doctor_name}\n"
                f"Date: {state.date}\n"
                
            )

        return (
            "Sorry, I could not cancel "
            "the appointment."
        )


    # 8. User said no
    state.current_step = "cancelled"

    return (
        "Cancellation cancelled.\n\n"
        "Your appointment is still active."
    )