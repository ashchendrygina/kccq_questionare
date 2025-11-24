import json
from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app import crud, models, schemas
from app.api import deps
from app.utils import parse_query_params

router = APIRouter()


@router.get("/", response_model=List[schemas.SurveyQuestion])
def read_survey_questions(
    response: Response,
    request: Request,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve survey_questions.
    """
    filter, range, sort = parse_query_params(request)

    survey_questions = crud.survey_question.get_multi(
        db,
        skip=range[0],
        limit=(range[1] - range[0]),
        sort_by=sort[0],
        sort_order=sort[1],
    )
    count = crud.survey_question.count(db)
    response.headers[
        "Content-Range"
    ] = f"survey_questions {range[0]}-{range[1]}/{count}"

    return survey_questions


@router.post("/", response_model=schemas.SurveyQuestion)
def create_survey_question(
    *,
    db: Session = Depends(deps.get_db),
    survey_question_in: schemas.SurveyQuestionCreate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new survey_question.
    """
    try:
        survey_question = crud.survey_question.create(
            db=db,
            obj_in=survey_question_in,
        )
    except IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Вопрос на этой позиции уже существует, выберите другую",
        )

    return survey_question


@router.put("/{id}", response_model=schemas.SurveyQuestion)
def update_survey_question(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    survey_question_in: schemas.SurveyQuestionUpdate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an survey_question.
    """
    survey_question = crud.survey_question.get(db=db, id=id)
    if not survey_question:
        raise HTTPException(
            status_code=404,
            detail="The survey_question with this id does not exist in the system",
        )
    survey_question = crud.survey_question.update(
        db=db,
        db_obj=survey_question,
        obj_in=survey_question_in,
    )

    return survey_question


@router.get("/{id}", response_model=schemas.SurveyQuestion)
def read_survey_question_by_id(
    id: int,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get survey_question by ID.
    """
    survey_question = crud.survey_question.get(db=db, id=id)
    if not survey_question:
        raise HTTPException(
            status_code=404,
            detail="The survey_question with this id does not exist in the system",
        )
    return survey_question


@router.delete("/{id}", response_model=schemas.SurveyQuestion)
def delete_survey_question(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an survey_question.
    """
    survey_question = crud.survey_question.get(db=db, id=id)
    if not survey_question:
        raise HTTPException(
            status_code=404,
            detail="The survey_question with this id does not exist in the system",
        )
    survey_question = crud.survey_question.remove(db=db, id=id)
    return survey_question
