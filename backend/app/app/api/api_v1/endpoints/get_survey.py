import json
from typing import Any, List, Sequence

from fastapi import APIRouter, Depends, HTTPException, Response, Request
from pydantic import BaseModel
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app import crud, models, schemas
from app.api import deps
from app.utils import parse_query_params
from app.core.celery_app import celery_app
from app.models.patient import PatientLanguage

router = APIRouter()


class UserSurveyResponse(BaseModel):
    questions: Sequence[schemas.SurveyQuestion]
    language: PatientLanguage


@router.get("/{token}", response_model=UserSurveyResponse)
def read_survey_questions(
    response: Response,
    request: Request,
    token: str,
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Retrieve survey_questions.
    """
    # check if token is valid
    # if not, raise 401
    # if valid, return survey_questions
    patient = crud.patient.check_access_token(db, access_token=token)
    if not patient:
        raise HTTPException(
            status_code=401,
            detail="Неверный ключ доступа к опросу",
        )

    survey_questions = crud.survey_question.get_multi(
        db,
        limit=1000,
    )

    return UserSurveyResponse(
        questions=survey_questions,
        language=patient.language,
    )


@router.post("/{token}")
def create_survey_question(
    *,
    db: Session = Depends(deps.get_db),
    survey_in: schemas.SurveyCreate,
    token: str,
) -> Any:
    """
    Create new survey_question.
    """
    patient = crud.patient.check_access_token(db, access_token=token)
    if not patient:
        raise HTTPException(
            status_code=401,
            detail="Неверный ключ доступа к опросу",
        )
    crud.survey.create(
        db=db,
        obj_in=survey_in,
        patient_id=patient.id,
    )
    crud.patient.use_access_token(db, id=patient.id)
    celery_app.send_task(
        "app.worker.send_telegram_message",
        args=[
            patient.telegram_id,
            "Ваша анкета была успешно сохранена, спасибо!",
        ],
    )
    return "OK"
