from enum import Enum
from datetime import datetime
from typing import List, TYPE_CHECKING

from sqlalchemy import Column, ForeignKey, Table, UniqueConstraint, func
from sqlalchemy.orm import relationship, Mapped, mapped_column

from app.db.base_class import Base

if TYPE_CHECKING:
    from .patient import Patient  # noqa: F401


class DiureticType(Enum):
    NONE = "NONE"
    FUROSEMIDE = "FUROSEMIDE"
    TORASEMIDE = "TORASEMIDE"


class SurveyQuestion(Base):
    __tablename__ = "survey_question"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    position: Mapped[int] = mapped_column(index=True)
    text: Mapped[str] = mapped_column(index=True)
    text_en: Mapped[str] = mapped_column(index=True)
    exported_column_name: Mapped[str]
    options: Mapped[List["SurveyQuestionOption"]] = relationship(
        back_populates="question", cascade="all, delete-orphan"
    )
    answers: Mapped[List["SurveyQuestionAnswer"]] = relationship(
        back_populates="question", cascade="all, delete-orphan"
    )
    domains: Mapped[List["SurveyDomain"]] = relationship(
        secondary="survey_domain_question", back_populates="questions"
    )
    # make sure position is unique
    __table_args__ = (UniqueConstraint("position", name="uix_question_position"),)


class SurveyDomain(Base):
    __tablename__ = "survey_domain"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(index=True)
    name_en: Mapped[str] = mapped_column(index=True)
    questions: Mapped[List["SurveyQuestion"]] = relationship(
        "SurveyQuestion",
        secondary="survey_domain_question",
        back_populates="domains",
    )


survey_domain_question = Table(
    "survey_domain_question",
    Base.metadata,
    Column("survey_domain_id", ForeignKey("survey_domain.id")),
    Column("survey_question_id", ForeignKey("survey_question.id")),
)


class SurveyQuestionOption(Base):
    __tablename__ = "survey_question_option"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    value: Mapped[int] = mapped_column(index=True)
    text: Mapped[str] = mapped_column(index=True)
    text_en: Mapped[str] = mapped_column(index=True)
    question_id: Mapped[int] = mapped_column(ForeignKey("survey_question.id"))
    question: Mapped["SurveyQuestion"] = relationship(back_populates="options")


class Survey(Base):
    __tablename__ = "survey"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    patient_id: Mapped[int] = mapped_column(ForeignKey("patient.id"))
    patient: Mapped["Patient"] = relationship(back_populates="surveys")
    date_added: Mapped[datetime] = mapped_column(
        index=True,
        default=func.now(),
    )
    answers: Mapped[List["SurveyQuestionAnswer"]] = relationship(
        back_populates="survey", cascade="all, delete-orphan"
    )

    weight: Mapped[int]
    systolic: Mapped[int]
    diastolic: Mapped[int]
    heart_rate: Mapped[int]
    diuretic_type: Mapped[DiureticType]
    diuretic_dose: Mapped[int]


class SurveyQuestionAnswer(Base):
    __tablename__ = "survey_question_answer"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    survey_id: Mapped[int] = mapped_column(ForeignKey("survey.id"))
    survey: Mapped["Survey"] = relationship(back_populates="answers")
    question_id: Mapped[int] = mapped_column(ForeignKey("survey_question.id"))
    question: Mapped["SurveyQuestion"] = relationship(back_populates="answers")
    value: Mapped[int] = mapped_column(index=True)
