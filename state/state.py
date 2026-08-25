from typing import TypedDict,Optional
from pydantic import BaseModel

class Questions(BaseModel):
    patient_name : str =" please enter your name"
    doctor_name : str = "which doctor would you like to appointment?"
    date : str = "what date would you prefer"
    time : str = "what time would you prefer"
    confirm : str = "would you like to confirm your appointment? (yes/no)"
    change: str = (
        "Your requested appointment is already booked. "
        "Would you like to change the doctor or the date?"
    )


class PatientState(BaseModel):
    patient_id : Optional[str] = None
    user_msg : Optional[str] = None
    patient_name : Optional[str] = None
    doctor_name: Optional [str] = None
    date : Optional[str] = None
    time : Optional[str] = None
    confirm : Optional[bool] = None
    appointment_saved: bool = False

    current_step : str = "patient_name"

    questions : Questions = Questions()






