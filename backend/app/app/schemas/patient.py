from typing import Optional
from datetime import date, datetime

from pydantic import BaseModel

from app.models.patient import (
    Gender,
    HeartFailureType,
    PatientDisposition,
    PatientLanguage,
)


# Shared properties
class PatientBase(BaseModel):
    external_id: Optional[str] = None
    gender: Gender = Gender.OTHER
    height: Optional[int] = None
    weight: Optional[int] = None
    systolic: Optional[int] = None
    diastolic: Optional[int] = None
    heart_failure_type: HeartFailureType = HeartFailureType.HFrEF
    disposition: PatientDisposition = PatientDisposition.STATIONARY
    language: PatientLanguage = PatientLanguage.RU
    telegram_id: Optional[str] = None
    invite_code: Optional[str] = None
    last_survey_time: Optional[date] = None


# Properties to receive on item creation
class PatientCreate(PatientBase):
    external_id: str
    height: int
    weight: int
    systolic: int
    diastolic: int


# Properties to receive on item update
class PatientUpdate(PatientBase):
    pass


# Properties shared by models stored in DB
class PatientInDBBase(PatientBase):
    id: int
    date_added: datetime

    class Config:
        orm_mode = True


# Properties to return to client
class Patient(PatientInDBBase):
    pass


# Properties properties stored in DB
class PatientInDB(PatientInDBBase):
    survey_access_code: Optional[str] = None
    pass
