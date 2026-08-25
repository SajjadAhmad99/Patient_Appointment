from workflow import PatientWorkflow
from state.state import create_initial_state

state=create_initial_state()


def main():

    print("     PATIENT APPOINTMENT BOOKING SYSTEM")
    
    print("\nHello! How can I help you today?")
    print(
        "\nYou can ask me about:\n"
        "1. Appointment\n"
        "2. Checkup\n"
        "3. Cancellation\n"
        "4. Information\n"
        "5. Exit \n"
    )

    workflow = PatientWorkflow()
    saved_state = workflow.checkpoint.load()
    if saved_state:
        state = saved_state
        

    else:

        state = state

    # Create ONE state for the whole conversation
    state = state
    for message in workflow.memory.get_history():
            print(message)

    while True:

        user_message = input("\nPatient: ").strip()

        if not user_message:
            print("Assistant: Please enter your message.")
            continue

        if user_message.lower() in [
            "exit",
            "quit",
            "bye",
            
        ]:

            print(
                "\nAssistant: Thank you for using "
                "our Patient Appointment Booking System."
            )

            break

        state["user_message"] = user_message

        try:

            state = workflow.process(state)
            print(
                f"\nAssistant: {state['response']}"
            )

        except Exception as e:

            print(
                "\nAssistant: Sorry, something went wrong."
            )

            print(f"Error: {e}")


if __name__ == "__main__":
    main()