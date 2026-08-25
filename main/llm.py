import os
import json
from dotenv import load_dotenv
from groq import Groq


load_dotenv()


class LLM:

    def __init__(self):

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is missing from .env"
            )

        self.client = Groq(
            api_key=api_key
        )

        self.model = os.getenv(
            "GROQ_MODEL",
            "llama-3.1-8b-instant"
        )



    def extract_information(
        self,
        user_message: str,
        current_agent: str = None,
        current_step: str = None
    ) -> dict:

        system_prompt = f"""
    You are an information extraction system for a
    Patient Appointment Booking System.

    You must return ONLY valid JSON.

    Current agent:
    {current_agent}

    Current step:
    {current_step}

    Possible intents:
    - appointment
    - checkup
    - cancellation
    - information
    - unknown

    Extract:

    {{
        "intent": null,
        "patient_name": null,
        "doctor": null,
        "date": null,
        "time": null,
        "confirmation": null,
        "checkup_type": null,
        "checkup_details": null,
        "appointment_id": null
    }}

    IMPORTANT CONTEXT RULES:

    1. The current agent and current step have priority.

    2. If current_agent is "appointment":
    extract appointment-related information.

    3. If current_step is "patient_name":
    interpret the user's message as a patient name.

    4. If current_step is "doctor":
    interpret the user's message as a doctor name.

    5. If current_step is "date":
    interpret the user's message as a date.

    6. If current_step is "time":
    interpret the user's message as a time.

    7. If current_step is "confirmation":
    "yes", "yes please", "confirm", "okay", "book it"
    means confirmation=true.

    8. "no", "don't book", "cancel" means confirmation=false.

    9. If current_agent is "cancellation":
    extract appointment_id if provided.

    10. Do not invent information.

    11. Return null when information is unavailable.

    12. Return ONLY JSON.

    User message:
    {user_message}
    """


        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            temperature=0
        )

        content = response.choices[0].message.content.strip()

        return self._parse_json(content)

    def _parse_json(self, content: str) -> dict:

        try:
            return json.loads(content)

        except json.JSONDecodeError:

            start = content.find("{")
            end = content.rfind("}")

            if start != -1 and end != -1:
                json_content = content[start:end + 1]

                try:
                    return json.loads(json_content)

                except json.JSONDecodeError:
                    pass

            return {
                "intent": "unknown",
                "patient_name": None,
                "doctor": None,
                "date": None,
                "time": None,
                "confirmation": None
            }