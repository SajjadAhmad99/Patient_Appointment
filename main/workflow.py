from datetime import datetime, date, timedelta
import re

from state.state import PatientState
from llm import LLM
from memory import ConversationMemory

from agent.appiontment import appointment_agent
from agent.check_up import checkup_agent
from agent.cancellation_agent import cancellation_agent
from agent.information_agent import information_agent

from checkpoint import CheckpointManager


# DATE NORMALIZER

def normalize_date(value: str) -> str | None:

    if not value:
        return None

    value = value.strip().lower()

    today = date.today()

    if value == "today":
        return today.isoformat()

    if value in ["tomorrow", "tmrw"]:
        return (
            today + timedelta(days=1)
        ).isoformat()

    if value == "day after tomorrow":
        return (
            today + timedelta(days=2)
        ).isoformat()

    weekdays = {
        "monday": 0,
        "tuesday": 1,
        "wednesday": 2,
        "thursday": 3,
        "friday": 4,
        "saturday": 5,
        "sunday": 6
    }

    if value in weekdays:

        target_day = weekdays[value]

        days_ahead = (
            target_day - today.weekday()
        ) % 7

        if days_ahead == 0:
            days_ahead = 7

        return (
            today + timedelta(days=days_ahead)
        ).isoformat()

    match = re.fullmatch(
        r"next\s+"
        r"(monday|tuesday|wednesday|"
        r"thursday|friday|saturday|sunday)",
        value
    )

    if match:

        target_day = weekdays[match.group(1)]

        days_ahead = (
            target_day - today.weekday()
        ) % 7

        if days_ahead == 0:
            days_ahead = 7

        return (
            today + timedelta(days=days_ahead)
        ).isoformat()

    formats = [
        "%Y-%m-%d",
        "%d-%m-%Y",
        "%d/%m/%Y"
    ]

    for fmt in formats:

        try:

            parsed = datetime.strptime(
                value,
                fmt
            ).date()

            return parsed.isoformat()

        except ValueError:
            continue

    formats = [
        "%d %B",
        "%d %b",
        "%B %d",
        "%b %d"
    ]

    for fmt in formats:

        try:

            parsed = datetime.strptime(
                value,
                fmt
            )

            parsed = parsed.replace(
                year=today.year
            ).date()

            if parsed < today:

                parsed = parsed.replace(
                    year=today.year + 1
                )

            return parsed.isoformat()

        except ValueError:
            continue

    return None


# TIME NORMALIZER

def normalize_time(value: str) -> str | None:

    if not value:
        return None

    value = value.strip().lower()

    replacements = {
        " in the morning": " am",
        " in morning": " am",
        " in the afternoon": " pm",
        " in afternoon": " pm",
        " in the evening": " pm",
        " in evening": " pm",
        " in the night": " pm"
    }

    for old, new in replacements.items():

        value = value.replace(
            old,
            new
        )

    value = re.sub(
        r"\s+",
        " ",
        value
    ).strip()

    formats = [
        "%I %p",
        "%I:%M %p",
        "%I%p",
        "%I:%M%p"
    ]

    for fmt in formats:

        try:

            parsed = datetime.strptime(
                value,
                fmt
            )

            return parsed.strftime("%H:%M")

        except ValueError:
            continue

    formats_24 = [
        "%H:%M",
        "%H"
    ]

    for fmt in formats_24:

        try:

            parsed = datetime.strptime(
                value,
                fmt
            )

            return parsed.strftime("%H:%M")

        except ValueError:
            continue

    return None


# WORKFLOW

class PatientWorkflow:

    def __init__(self):

        self.llm = LLM()

        self.memory = ConversationMemory()

        self.checkpoint = CheckpointManager()


    # PROCESS

    def process(
        self,
        state: PatientState
    ) -> PatientState:

        message = state["user_message"].strip()

        # STEP 1
        # Check whether user explicitly requested
        # a NEW main operation.

        explicit_intent = self.detect_explicit_intent(
            message
        )

        # STEP 2
        # If user explicitly says Appointment,
        # Cancellation, Checkup or Information,
        # switch agent immediately.

        if explicit_intent is not None:

            self.start_new_agent(
                state,
                explicit_intent
            )

        else:

            # STEP 3
            # No new main intent.
            #
            # Ask LLM only for information required by
            # the CURRENT agent.

            extracted = self.llm.extract_information(
                user_message=message,
                current_agent=state["current_agent"],
                current_step=state["current_step"]
            )

            self.update_state(
                state,
                extracted
            )

        # STEP 4
        # Execute ONLY current agent.

        self.route_current_agent(
            state
        )

        # STEP 5
        # Memory

        self.memory.add_message(
            state["user_message"],
            state["response"]
        )

        state["conversation_history"] = (
            self.memory.get_history()
        )

        # STEP 6
        # Checkpoint

        self.checkpoint.save(
            state
        )

        return state


    # EXPLICIT INTENT
    

    def detect_explicit_intent(
        self,
        message: str
    ) -> str | None:

        value = message.strip().lower()

        # Appointment
        if value in [
            "appointment",
            "book appointment",
            "book an appointment",
            "appointment booking"
        ]:
            return "appointment"

        # Checkup
        if value in [
            "checkup",
            "check up",
            "check-up"
        ]:
            return "checkup"

        # Cancellation
        if value in [
            "cancellation",
            "cancel",
            "cancel appointment",
            "cancel my appointment"
        ]:
            return "cancellation"

        # Information
        if value in [
            "information",
            "info",
            "general information"
        ]:
            return "information"

        return None


    # START NEW AGENT

    def start_new_agent(
        self,
        state: PatientState,
        intent: str
    ):

        # Clear previous flow

        state["intent"] = intent

        state["current_agent"] = intent

        state["current_step"] = "start"

        
        # Clear previous temporary values

        state["doctor"] = None

        state["date"] = None

        state["time"] = None

        state["checkup_type"] = None

        state["checkup_details"] = None

        state["cancellation_appointment_id"] = None

        state["appointment_confirmed"] = False

        state["cancellation_confirmed"] = False


    # UPDATE STATE

    def update_state(
        self,
        state: PatientState,
        data: dict
    ):

        # Intent

        intent = data.get("intent")

        if intent is not None:

            state["intent"] = intent


        # Patient

        if data.get("patient_name") is not None:

            name = state["user_message"].strip()

            if name:
                state["patient_name"] = name
        if data.get("doctor") is not None:

            state["doctor"] = (
                data["doctor"]
            )


        # Date

        if data.get("date") is not None:

            normalized_date = normalize_date(
                data["date"]
            )

            if normalized_date is not None:

                state["date"] = normalized_date


        if data.get("time") is not None:

            normalized_time = normalize_time(
                data["time"]
            )

            if normalized_time is not None:

                state["time"] = normalized_time


        # Checkup

        if data.get("checkup_type") is not None:

            state["checkup_type"] = (
                data["checkup_type"]
            )


        if data.get("checkup_details") is not None:

            state["checkup_details"] = (
                data["checkup_details"]
            )


        # Cancellation

        if data.get("appointment_id") is not None:

            state["cancellation_appointment_id"] = (
                data["appointment_id"]
            )


        # Confirmation

        confirmation = data.get(
            "confirmation"
        )

        if confirmation is True:

            if state["current_agent"] == "appointment":

                state["appointment_confirmed"] = True

            elif state["current_agent"] == "cancellation":

                state["cancellation_confirmed"] = True


    # ROUTE CURRENT AGENT

    def route_current_agent(
        self,
        state: PatientState
    ):

        agent = state["current_agent"]

        # ONLY APPOINTMENT

        if agent == "appointment":

            appointment_agent(
                state
            )

            return


        # ONLY CHECKUP

        if agent == "checkup":

            checkup_agent(
                state
            )

            return


        # ONLY CANCELLATION

        if agent == "cancellation":

            cancellation_agent(
                state
            )

            return


        # ONLY INFORMATION

        if agent == "information":

            information_agent(
                state
            )

            return


        # UNKNOWN

        state["response"] = (
            "Please choose Appointment, Checkup, "
            "Cancellation, or Information."
        )


    # SAVE CONVERSATION

    def save_conversation(
        self,
        state: PatientState
    ):

        state["conversation_history"].append(
            {
                "user": state["user_message"],
                "assistant": state["response"]
            }
        )