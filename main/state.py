from typing import TypedDict, Optional, List, Dict, Any


class PatientState(TypedDict):
    patient_name: str | None
    user_message: str
    intent: Optional[str]
    current_agent: Optional[str]
    current_step: Optional[str]
    doctor: Optional[str]
    date: Optional[str]
    time: Optional[str]
    appointment_confirmed: bool
    appointment_id: Optional[str]
    checkup_type: Optional[str]
    checkup_details: Optional[str]
    cancellation_confirmed: bool
    cancellation_appointment_id: Optional[str]
    response: str
    conversation_history: List[Dict[str, Any]]

def create_initial_state() -> PatientState:

        return {
            "patient_name": None,

            "user_message": "",

            "intent": None,

            "current_agent": None,
            "current_step": None,

            "doctor": None,
            "date": None,
            "time": None,

            "appointment_confirmed": False,
            "appointment_id": None,

            "checkup_type": None,
            "checkup_details": None,

            "cancellation_confirmed": False,
            "cancellation_appointment_id": None,

            "response": "",

            "conversation_history": []
        }


class QUestiontate(TypedDict):
    patient_name: "what is pateint name",
    user_message: str