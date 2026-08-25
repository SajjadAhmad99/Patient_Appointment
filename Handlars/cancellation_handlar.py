from state.Cancellation_state import CancellationState


def process_cancellation(
    state: CancellationState,
    user_message: str
):

    user_message = user_message.strip()

    state.user_msg = user_message

    if state.current_step == "patient_name":

        state.patient_name = user_message


    elif state.current_step == "doctor_name":

        state.doctor_name = user_message


    elif state.current_step == "date":

        state.date = user_message


    


    elif state.current_step == "confirm":

        answer = user_message.lower()

        if answer in ["yes","y","confirm"]:

            state.confirm = True

        elif answer in ["no","n","cancel"]:

            state.confirm = False

        else:

            return "Please answer yes or no."


    return None