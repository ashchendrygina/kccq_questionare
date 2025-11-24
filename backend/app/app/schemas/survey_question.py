from typing import Optional

from pydantic import BaseModel

from app.models.survey import SurveyQuestion as SurveyQuestionModel


class SurveyQuestionOptionBase(BaseModel):
    text: Optional[str] = None
    text_en: Optional[str] = None
    value: Optional[int] = None

    class Meta:
        orm_model = SurveyQuestionModel


class SurveyQuestionOptionCreate(SurveyQuestionOptionBase):
    text: str
    text_en: str
    value: Optional[int] = None


class SurveyQuestionOptionCreateWithId(SurveyQuestionOptionCreate):
    question_id: int


class SurveyQuestionOptionUpdate(SurveyQuestionOptionBase):
    pass


class SurveyQuestionOptionInDBBase(SurveyQuestionOptionBase):
    id: int
    question_id: int

    class Config:
        orm_mode = True


class SurveyQuestionOption(SurveyQuestionOptionInDBBase):
    pass


class SurveyQuestionOptionInDB(SurveyQuestionOptionInDBBase):
    pass


class SurveyQuestionBase(BaseModel):
    position: Optional[int] = None
    text: Optional[str] = None
    text_en: Optional[str] = None
    exported_column_name: Optional[str] = None
    options: Optional[list[SurveyQuestionOption]] = None


class SurveyQuestionCreate(SurveyQuestionBase):
    position: int
    text: str
    text_en: str
    exported_column_name: str
    options: list[SurveyQuestionOptionCreate]


class SurveyQuestionUpdate(SurveyQuestionBase):
    options: Optional[list[SurveyQuestionOptionCreate]] = None


class SurveyQuestionInDBBase(SurveyQuestionBase):
    id: int
    options: list[SurveyQuestionOption]

    class Config:
        orm_mode = True


class SurveyQuestion(SurveyQuestionInDBBase):
    pass


class SurveyQuestionInDB(SurveyQuestionInDBBase):
    pass


class SurveyDomainBase(BaseModel):
    name: Optional[str] = None
    name_en: Optional[str] = None
    questions: Optional[list[SurveyQuestion]] = None


class SurveyDomainCreate(SurveyDomainBase):
    name: str
    name_en: str
    questions: list[int]


class SurveyDomainUpdate(SurveyDomainBase):
    questions: Optional[list[int]]


class SurveyDomainInDBBase(SurveyDomainBase):
    id: int
    questions: list[SurveyQuestion]

    class Config:
        orm_mode = True


class SurveyDomain(SurveyDomainInDBBase):
    pass


class SurveyDomainInDB(SurveyDomainInDBBase):
    pass
