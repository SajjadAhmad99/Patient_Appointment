from workflow import PatientWorkflow


def main():

    print("PATIENT APPOINTMENT BOOKING SYSTEM")
    print("-----------------------------------")

    workflow = PatientWorkflow()

    print("\nAssistant: Hello! How can I help you today?")
    print()
    print("1. Appointment")
    print("2. Checkup")
    print("3. Information")
    print("4. Cancellation")
    print("5. Exit")

    print()

    response = workflow.start()

    print("Assistant:", response)

    while True:

        user_message = input("Patient: ")

        if user_message.lower().strip() == "exit":
            print("Assistant: Thank you for using our Patient Appointment Booking System.")
            break

        response = workflow.process(user_message)

        print("\nAssistant:", response)

        if workflow.state.current_step == "completed":

            print("\nAssistant: Can I help you with anything else?\n\n")
            


if __name__ == "__main__":
    main()