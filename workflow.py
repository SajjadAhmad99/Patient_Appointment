from state.state import PatientState
from state.Cancellation_state import CancellationState

from Agents.Appointment import apointment_agent
from Agents.Cancellation_Agent import cancellation_agent

from Handlars.input_handlars import process
from Handlars.cancellation_handlar import process_cancellation


class PatientWorkflow:

    def __init__(self):

        # Appointment state
        self.state = PatientState()

        # Cancellation state
        self.cancellation_state = CancellationState()

        # Current agent
        self.current_agent = None


    def start(self):

        return self.show_menu()


    def show_menu(self):

        self.current_agent = None

        return (
            "How can I help you today?\n\n"
            "1. Appointment\n"
            "2. Checkup\n"
            "3. Information\n"
            "4. Cancellation\n"
            "5. Exit"
        )


    def process(self, user_message: str) :

        user_message = user_message.strip()

        # =====================================
        # MAIN MENU / NO ACTIVE AGENT
        # =====================================

        if self.current_agent is None:

            if user_message.lower() in ["appointment", "1"]:

                self.state = PatientState()

                self.current_agent = "appointment"

                return apointment_agent(self.state)


            if user_message.lower() in ["cancellation", "4"]:

                self.cancellation_state = CancellationState()

                self.current_agent = "cancellation"

                return cancellation_agent(
                    self.cancellation_state
                )


            if user_message.lower() in ["checkup", "2"]:

                return "Checkup agent is not implemented yet."


            if user_message.lower() in ["information", "3"]:

                return "Information agent is not implemented yet."


            if user_message.lower() in ["exit", "5"]:

                self.current_agent = "exit"

                return (
                    "Thank you for using our "
                    "Patient Appointment Booking System."
                )


            return self.show_menu()


        # =====================================
        # APPOINTMENT AGENT
        # =====================================

        if self.current_agent == "appointment":

            response = process(
                self.state,
                user_message
            )

            # New appointment request
            if response == "NEW_APPOINTMENT":

                self.state = PatientState()

                return apointment_agent(self.state)


            if response is not None:

                return response


            response = apointment_agent(self.state)

            # Appointment completed
            if self.state.current_step == "completed":

                self.current_agent = None

                return (
                    response
                    + "\n\n"
                    + "Can I help you with anything else?"
                )


            # Appointment cancelled
            if self.state.current_step == "cancelled":

                self.current_agent = None

                return (
                    response
                    + "\n\n"
                    + "Can I help you with anything else?"
                )


            return response


        # =====================================
        # CANCELLATION AGENT
        # =====================================

        if self.current_agent == "cancellation":

            response = process_cancellation(
                self.cancellation_state,
                user_message
            )

            if response is not None:

                return response


            response = cancellation_agent(
                self.cancellation_state
            )


            # Cancellation completed
            if self.cancellation_state.current_step == "completed":

                self.current_agent = None

                return (
                    response
                    + "\n\n"
                    + "Can I help you with anything else?"
                )


            # Cancellation rejected
            if self.cancellation_state.current_step == "cancelled":

                self.current_agent = None

                return (
                    response
                    + "\n\n"
                    + "Can I help you with anything else?"
                )


            return response


        # =====================================
        # EXIT
        # =====================================

        if self.current_agent == "exit":

            return (
                "Thank you for using our "
                "Patient Appointment Booking System."
            )