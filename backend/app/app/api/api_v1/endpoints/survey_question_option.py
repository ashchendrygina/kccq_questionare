import json
from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app import crud, models, schemas
from app.api import deps
from app.utils import parse_query_params

router = APIRouter()


@router.get("/", response_model=List[schemas.SurveyQuestionOption])
def read_survey_question_options(
    response: Response,
    request: Request,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve survey_question_options.
    """
    filter, range, sort = parse_query_params(request)

    survey_question_options = crud.survey_question_option.get_multi(
        db,
        skip=range[0],
        limit=(range[1] - range[0]),
        sort_by=sort[0],
        sort_order=sort[1],
    )
    count = crud.survey_question_option.count(db)
    response.headers[
        "Content-Range"
    ] = f"survey_question_options {range[0]}-{range[1]}/{count}"

    return survey_question_options


@router.post("/", response_model=schemas.SurveyQuestionOption)
def create_survey_question_option(
    *,
    db: Session = Depends(deps.get_db),
    survey_question_option_in: schemas.SurveyQuestionOptionCreateWithId,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new survey_question_option.
    """
    try:
        survey_question_option = crud.survey_question_option.create_with_question_id(
            db=db,
            obj_in=survey_question_option_in,
        )
    except IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="SurveyQuestionOption with this value already exists",
        )

    return survey_question_option


@router.put("/{id}", response_model=schemas.SurveyQuestionOption)
def update_survey_question_option(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    survey_question_option_in: schemas.SurveyQuestionOptionUpdate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an survey_question_option.
    """
    survey_question_option = crud.survey_question_option.get(db=db, id=id)
    if not survey_question_option:
        raise HTTPException(status_code=404, detail="SurveyQuestionOption not found")

    try:
        survey_question_option = crud.survey_question_option.update(
            db=db,
            db_obj=survey_question_option,
            obj_in=survey_question_option_in,
        )
    except IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="SurveyQuestionOption with this value already exists",
        )
    return survey_question_option


@router.get("/{id}", response_model=schemas.SurveyQuestionOption)
def read_survey_question_option(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get survey_question_option by ID.
    """
    survey_question_option = crud.survey_question_option.get(db=db, id=id)
    if not survey_question_option:
        raise HTTPException(status_code=404, detail="SurveyQuestionOption not found")
    return survey_question_option


@router.delete("/{id}", response_model=schemas.SurveyQuestionOption)
def delete_survey_question_option(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an survey_question_option.
    """
    survey_question_option = crud.survey_question_option.get(db=db, id=id)
    if not survey_question_option:
        raise HTTPException(status_code=404, detail="SurveyQuestionOption not found")
    survey_question_option = crud.survey_question_option.remove(db=db, id=id)
    return survey_question_option
