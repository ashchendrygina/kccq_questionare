from enum import Enum
from datetime import datetime
from typing import Optional
from sqlalchemy import UniqueConstraint, func

from sqlalchemy.orm import relationship, Mapped, mapped_column

from app.db.base_class import Base

from .survey import Survey  # noqa: F401


class Gender(Enum):
    MALE = "MALE"
    FEMALE = "FEMALE"
    OTHER = "OTHER"


class HeartFailureType(Enum):
    # ХСНнФВ
    HFrEF = "HFrEF"
    # ХСНсФВ
    HFpEF = "HFpEF"


class PatientDisposition(Enum):
    STATIONARY = "STATIONARY"
    AMBULATORY = "AMBULATORY"


class PatientLanguage(Enum):
    RU = "RU"
    EN = "EN"


class Patient(Base):
    __tablename__ = "patient"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    external_id: Mapped[str] = mapped_column(index=True)
    date_added: Mapped[datetime] = mapped_column(
        index=True,
        default=func.now(),
    )
    gender: Mapped[Gender]
    height: Mapped[int]
    weight: Mapped[int]
    systolic: Mapped[int]
    diastolic: Mapped[int]
    heart_failure_type: Mapped[HeartFailureType]
    disposition: Mapped[PatientDisposition]
    language: Mapped[PatientLanguage]

    telegram_id: Mapped[Optional[str]]
    invite_code: Mapped[Optional[str]]
    surveys: Mapped[Survey] = relationship(
        back_populates="patient", cascade="all, delete-orphan"
    )

    survey_access_code: Mapped[Optional[str]] = mapped_column(index=True)
    last_survey_time: Mapped[Optional[datetime]] = mapped_column(index=True)
    # Make sure invite_code is unique
    __table_args__ = (UniqueConstraint("invite_code", name="uix_patient_invite"),)
