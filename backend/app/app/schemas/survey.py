from typing import Optional
from datetime import datetime

from pydantic import BaseModel

from app.models.survey import DiureticType


class SurveyAnswerBase(BaseModel):
    question_id: int
    value: Optional[int] = None


class SurveyAnswerCreate(SurveyAnswerBase):
    pass


class SurveyAnswerInDBBase(SurveyAnswerBase):
    id: int
    survey_id: int

    class Config:
        orm_mode = True


class SurveyAnswer(SurveyAnswerInDBBase):
    pass


# Shared properties
class SurveyBase(BaseModel):
    weight: Optional[int] = None
    systolic: Optional[int] = None
    diastolic: Optional[int] = None
    heart_rate: Optional[int] = None
    diuretic_type: DiureticType = DiureticType.NONE
    diuretic_dose: int = 0


# Properties to receive on Survey creation
class SurveyCreate(SurveyBase):
    weight: int
    systolic: int
    diastolic: int
    heart_rate: int
    diuretic_type: DiureticType
    diuretic_dose: int
    answers: list[SurveyAnswerCreate]


# Properties to receive on Survey update
class SurveyUpdate(SurveyBase):
    pass


# Properties shared by models stored in DB
class SurveyInDBBase(SurveyBase):
    id: int
    patient_id: int
    date_added: datetime

    class Config:
        orm_mode = True


# Properties to return to client
class Survey(SurveyInDBBase):
    answers: list[SurveyAnswer]
    pass


# Properties properties stored in DB
class SurveyInDB(SurveyInDBBase):
    pass
