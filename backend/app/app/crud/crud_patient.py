from datetime import datetime
from typing import Optional
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.patient import Patient, PatientDisposition
from app.schemas.patient import PatientCreate, PatientUpdate

from secrets import randbelow, token_urlsafe


class InviteCodeInvalid(Exception):
    pass


class AlreadyAuthenticated(Exception):
    pass


class CRUDPatient(CRUDBase[Patient, PatientCreate, PatientUpdate]):
    def generate_invite_code(
        self,
        db: Session,
        *,
        id: int,
    ) -> Optional[Patient]:
        # Invide code are random 6 digit numbers
        # The invite code is unique
        patient = db.get(self.model, id)
        if not patient:
            return
        invite_code = randbelow(1000000)
        # pad with zeros
        invite_code = str(invite_code).zfill(6)
        # check if invite code is unique
        if db.query(self.model).filter(self.model.invite_code == invite_code).first():
            # if not unique, generate a new one
            return self.generate_invite_code(db, id=id)
        # update invite code
        patient.invite_code = invite_code
        patient.telegram_id = None
        db.commit()
        db.refresh(patient)
        return patient

    def use_invite_code(
        self,
        db: Session,
        *,
        telegram_id: str,
        invite_code: str,
    ) -> Patient:
        # Check if patient is already authenticated
        patient = (
            db.query(self.model).filter(self.model.telegram_id == telegram_id).first()
        )
        if patient:
            raise AlreadyAuthenticated
        # Find patient with invite code
        patient = (
            db.query(self.model).filter(self.model.invite_code == invite_code).first()
        )
        if not patient:
            raise InviteCodeInvalid
        # Update telegram id
        patient.telegram_id = telegram_id
        # Remove invite code
        patient.invite_code = None
        db.commit()
        db.refresh(patient)
        return patient

    def generate_access_token(
        self,
        db: Session,
        *,
        id: int,
    ) -> Optional[Patient]:
        patient = db.get(self.model, id)
        if not patient:
            return
        patient.survey_access_code = token_urlsafe(32)
        db.commit()
        db.refresh(patient)
        return patient

    def check_access_token(
        self,
        db: Session,
        *,
        access_token: str,
    ) -> Optional[Patient]:
        patient = (
            db.query(self.model)
            .filter(self.model.survey_access_code == access_token)
            .first()
        )
        if not patient:
            return
        return patient

    def use_access_token(
        self,
        db: Session,
        *,
        id: int,
    ) -> Optional[Patient]:
        patient = db.get(self.model, id)
        if not patient:
            return
        patient.survey_access_code = None
        patient.last_survey_time = datetime.now()
        db.commit()
        db.refresh(patient)
        return patient

    def count_by_disposition(
        self,
        db: Session,
        *,
        disposition: PatientDisposition,
    ) -> int:
        return (
            db.query(self.model).filter(self.model.disposition == disposition).count()
        )


patient = CRUDPatient(Patient)
