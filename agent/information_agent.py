from state.state import PatientState
from data.doctors import get_doctors, find_doctor


def information_agent(
    state: PatientState
) -> PatientState:

    user_message = state["user_message"].lower()


    for doctor in get_doctors():

        doctor_name = doctor["name"].lower()

        if doctor_name in user_message:

            state["current_step"] = "doctor_information"

            state["response"] = (
                f"Doctor: {doctor['name']}\n"
                f"Specialization: {doctor['specialization']}\n"
                f"Available Days: "
                f"{', '.join(doctor['available_days'])}\n"
                f"Timings: {doctor['timings']}"
            )

            return state

    # --------------------------------
    # List all doctors
    # --------------------------------

    if (
        "doctor" in user_message
        or "doctors" in user_message
    ):

        doctors = get_doctors()

        doctor_list = "\n\n".join(
            [
                (
                    f"{doctor['name']} - "
                    f"{doctor['specialization']}\n"
                    f"Days: "
                    f"{', '.join(doctor['available_days'])}\n"
                    f"Timing: {doctor['timings']}"
                )
                for doctor in doctors
            ]
        )

        state["current_step"] = "doctor_list"

        state["response"] = (
            "Here are our available doctors:\n\n"
            f"{doctor_list}"
        )

        return state

    # --------------------------------
    # Services
    # --------------------------------

    if (
        "service" in user_message
        or "services" in user_message
    ):

        state["current_step"] = "services"

        state["response"] = (
            "We currently provide:\n\n"
            "• General Checkup\n"
            "• Cardiology\n"
            "• Dermatology\n"
            "• Gynecology\n"
            "• Doctor Appointments\n"
            "• Appointment Cancellation"
        )

        return state

    # --------------------------------
    # Timing
    # --------------------------------

    if (
        "timing" in user_message
        or "timings" in user_message
        or "hours" in user_message
        or "open" in user_message
    ):

        state["current_step"] = "clinic_timings"

        state["response"] = (
            "Our general clinic hours are "
            "09:00 AM to 05:00 PM, Monday to Saturday."
        )

        return state

    # --------------------------------
    # General information
    # --------------------------------

    state["current_step"] = "general_information"

    state["response"] = (
        "I can provide information about:\n\n"
        "• Available doctors\n"
        "• Doctor specializations\n"
        "• Doctor timings\n"
        "• Clinic services\n"
        "• Appointment information\n\n"
        "What information would you like?"
    )

    return state