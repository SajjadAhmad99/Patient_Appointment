from state.state import PatientState

from data.appointments import (
    get_patient_appointments,
    find_appointment,
    cancel_appointment
)


def cancellation_agent(
    state: PatientState
) -> PatientState:


    if state["patient_name"] is None:

        state["current_step"] = "patient_name"

        state["response"] = (
            "Sure, I can help you cancel your appointment. "
            "Please provide your name."
        )

        return state

    appointments = get_patient_appointments(
        state["patient_name"]
    )

    if not appointments:

        state["current_step"] = "not_found"

        state["response"] = (
            "I could not find any appointment under "
            f"the name {state['patient_name']}."
        )

        return state


    if state["cancellation_appointment_id"] is None:

        state["current_step"] = "appointment_selection"

        appointment_text = "\n".join(
            [
                (
                    f"{appointment['appointment_id']} - "
                    f"{appointment['doctor']} - "
                    f"{appointment['date']} - "
                    f"{appointment['time']}"
                )
                for appointment in appointments
            ]
        )

        state["response"] = (
            "I found the following appointment(s):\n\n"
            f"{appointment_text}\n\n"
            "Please provide the Appointment ID "
            "you want to cancel."
        )

        return state

    appointment = find_appointment(
        state["cancellation_appointment_id"]
    )

    if appointment is None:

        state["current_step"] = "appointment_selection"

        state["response"] = (
            "I could not find that appointment ID. "
            "Please provide a valid Appointment ID."
        )

        state["cancellation_appointment_id"] = None

        return state

    if not state["cancellation_confirmed"]:

        state["current_step"] = "cancellation_confirmation"

        state["response"] = (
            "Please confirm the cancellation:\n\n"
            f"Appointment ID: "
            f"{appointment['appointment_id']}\n"
            f"Doctor: {appointment['doctor']}\n"
            f"Date: {appointment['date']}\n"
            f"Time: {appointment['time']}\n\n"
            "Would you like me to cancel this appointment?"
        )

        return state

    success = cancel_appointment(
        appointment["appointment_id"]
    )

    if not success:

        state["response"] = (
            "Sorry, I could not cancel the appointment."
        )

        return state

    state["current_step"] = "cancelled"

    state["response"] = (
        "Your appointment has been cancelled successfully.\n\n"
        f"Appointment ID: {appointment['appointment_id']}\n"
        f"Doctor: {appointment['doctor']}\n"
        f"Date: {appointment['date']}\n"
        f"Time: {appointment['time']}\n\n"
        "Can I help you with anything else?"
    )

    return state