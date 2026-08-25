from state.state import PatientState
from Agents.Appointment import apointment_agent
from utils.datetime_utils import (normalize_date,normalize_time)
from data.data import (get_doctor_available_days,is_doctor_available_on_date,find_doctor,get_doctors)
from datetime import datetime

def process(state, user_message : str):

        user_message = user_message.strip()
        state.user_msg = user_message
        if state.current_step == "completed":
            if user_message.lower() in ["appointment","1"]:
                state = PatientState()
                return "New Appointment"   
            return ("Your Appointment has been Complete.\n")        
        if state.current_step == "cancelled":
            if user_message.lower() in ["appointment","1"]:
                state = PatientState()
                return "New Appointment"
            return ("Your appointment has been cancelled.\n")

        # ---------------------------------
        # New appointment after completion
        # ------------------------------




        # ---------------------------------
        # Patient Name
        # ---------------------------------

        if state.current_step == "patient_name":

            state.patient_name = user_message


        # ---------------------------------
        # Doctor
        # ---------------------------------

        elif state.current_step == "doctor_name":

            doctor = find_doctor(user_message)

            if doctor is None:

                doctors = get_doctors()

                doctor_list = "\n".join(
                    f"{doctor['name']} - {doctor['specialization']}"
                    for doctor in doctors
                )

                return (
                    f"Sorry, '{user_message}' is not a valid doctor.\n\n"
                    "Please enter the doctor's name exactly as shown:\n\n"
                    f"{doctor_list}"
                )

            # Save the official doctor name
            state.doctor_name = doctor["name"]


        # ---------------------------------
        # Date
        # ---------------------------------

        elif state.current_step == "date":

            normalized_date = normalize_date(user_message)

            if normalized_date is None:

                return (
                    "I could not understand that date.\n"
                    "Please enter a valid date, "
                    "for example: 12 Aug or tomorrow."
                )

            appointment_date = datetime.strptime(
                normalized_date,
                "%Y-%m-%d"
            ).date()

            # Make sure doctor exists
            if state.doctor_name is None:

                return "Please select a doctor first."

            # Check doctor's available day
            if not is_doctor_available_on_date(
                state.doctor_name,
                appointment_date
            ):

                available_days = get_doctor_available_days(
                    state.doctor_name
                )

                days = ", ".join(available_days)

                return (
                    f"{state.doctor_name} is not available "
                    f"on {appointment_date.strftime('%A')}.\n\n"
                    f"Available days: {days}\n\n"
                    "Please choose another date."
                )

            state.date = normalized_date


        # ---------------------------------
        # Time
        # ---------------------------------

        elif state.current_step == "time":

            normalizetime=normalize_time(user_message)
            if normalizetime is None:
                return (
                    "I could not understand that time.\n"
                    "Please enter a valid time"
                )
            state.time=normalizetime



        # ---------------------------------
        # Confirmation
        # ---------------------------------

        elif state.current_step == "confirm":

            answer = user_message.lower()

            if answer in ["yes", "y", "confirm"]:

                state.confirm = True

            elif answer in ["no", "n", "cancel"]:

                state.confirm = False
                state.current_step="cancelled"
                return ("Your Appointment has beed cancelled.")

            else:

                return "Please answer yes or no."


        # ---------------------------------
        # Change Doctor OR Date
        # ---------------------------------

        elif state.current_step == "change_doctor_or_date":

            answer = user_message.lower()

            if answer in [
                "doctor",
                "change doctor",
                "change the doctor"
            ]:

                state.current_step = "change_doctor"

                return apointment_agent(state)


            elif answer in [
                "date",
                "change date",
                "change the date"
            ]:

                state.current_step = "change_date"

                return apointment_agent(state)


            else:

                return (
                    "Please enter 'doctor' or 'date'."
                )


        # ---------------------------------
        # Change Doctor
        # ---------------------------------

        elif state.current_step == "change_doctor":

            state.doctor_name = user_message

            state.confirm = None

            state.current_step = "confirm"


        # ---------------------------------
        # Change Date
        # ---------------------------------

        elif state.current_step == "change_date":

            state.date = user_message

            state.confirm = None

            state.current_step = "confirm"


        # ---------------------------------
        # Run Appointment Agent
        # ---------------------------------

        return apointment_agent(state)