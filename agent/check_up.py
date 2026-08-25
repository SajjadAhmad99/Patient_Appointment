from state.state import PatientState


def checkup_agent(state: PatientState) -> PatientState:
    if state["current_step"] is None:

        state["current_step"] = "checkup_type"

        state["response"] = (
            "Sure, I can help you with a checkup. "
            "What type of checkup do you need?"
        )

        return state


    if state["current_step"] == "checkup_type":

        state["current_step"] = "checkup_details"

        state["response"] = (
            "Please briefly describe the reason for "
            "the checkup or any symptoms you are experiencing."
        )

        return state

    if state["current_step"] == "checkup_details":

        state["current_step"] = "checkup_completed"

        state["response"] = (
            "Thank you for providing the information. "
            "A doctor can evaluate your condition and "
            "recommend the appropriate checkup."
        )

        return state

    return state