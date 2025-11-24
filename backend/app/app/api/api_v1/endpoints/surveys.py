import json
from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app import crud, models, schemas
from app.api import deps
from app.utils import parse_query_params
from app.core.celery_app import celery_app

router = APIRouter()


@router.get("/", response_model=List[schemas.Survey])
def read_surveys(
    response: Response,
    request: Request,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve surveys.
    """
    filter, range, sort = parse_query_params(request)

    surveys = crud.survey.get_multi(
        db,
        skip=range[0],
        limit=(range[1] - range[0]),
        sort_by=sort[0],
        sort_order=sort[1],
        filters=filter,
    )
    count = crud.survey.count(db)
    response.headers["Content-Range"] = f"surveys {range[0]}-{range[1]}/{count}"

    return surveys


@router.get("/{id}", response_model=schemas.Survey)
def read_survey(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get survey by ID.
    """
    survey = crud.survey.get(db=db, id=id)
    if not survey:
        raise HTTPException(
            status_code=404,
            detail="Survey not found",
        )
    return survey


@router.delete("/{id}", response_model=schemas.Survey)
def delete_survey(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_superuser),
) -> Any:
    """
    Delete survey.
    """
    survey = crud.survey.remove(db=db, id=id)

    return survey
