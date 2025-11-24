from typing import Any, Sequence

from fastapi import APIRouter, Depends, Response, Request
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps

router = APIRouter()


class PublicSurveyResponse(BaseModel):
    questions: Sequence[schemas.SurveyQuestion]
    domains: Sequence[schemas.SurveyDomain]


@router.get("/", response_model=PublicSurveyResponse)
def read_public_survey_questions(
    response: Response,
    request: Request,
    db: Session = Depends(deps.get_db),
) -> Any:
    """
    Retrieve survey_questions.
    """
    survey_questions = crud.survey_question.get_multi(
        db,
        limit=1000,
    )
    survey_domains = crud.survey_domain.get_multi(
        db,
        limit=1000,
    )
    return PublicSurveyResponse(
        questions=survey_questions,
        domains=survey_domains,
    )
