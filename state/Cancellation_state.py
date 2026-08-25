from typing import Optional
from pydantic import BaseModel


class CancellationState(BaseModel):

    patient_id: Optional[str] = None

    patient_name: Optional[str] = None

    doctor_name: Optional[str] = None

    date: Optional[str] = None

    # time: Optional[str] = None

    appointment_id: Optional[int] = None

    confirm: Optional[bool] = None

    current_step: str = "patient_name"

    user_msg: Optional[str] = None

    cancellation_completed: bool = False



class CancellationQuestions(BaseModel):

    patient_name: str = "Please enter your name."

    doctor_name: str = "Which doctor's appointment would you like to cancel?"


    date: str = "What is the date of your appointment?"
    

    # time: str = "What time is your appointment?"

    confirm: str = "Would you like to cancel this appointment? (yes/no)"

    cancelled: str = "Your appointment has been cancelled successfully."