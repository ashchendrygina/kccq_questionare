import json
from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app import crud, models, schemas
from app.api import deps
from app.utils import parse_query_params

router = APIRouter()


@router.get("/", response_model=List[schemas.SurveyDomain])
def read_survey_domains(
    response: Response,
    request: Request,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve survey_domains.
    """
    filter, range, sort = parse_query_params(request)

    survey_domains = crud.survey_domain.get_multi(
        db,
        skip=range[0],
        limit=(range[1] - range[0]),
        sort_by=sort[0],
        sort_order=sort[1],
    )
    count = crud.survey_domain.count(db)
    response.headers["Content-Range"] = f"survey_domains {range[0]}-{range[1]}/{count}"

    return survey_domains


@router.post("/", response_model=schemas.SurveyDomain)
def create_survey_domain(
    *,
    db: Session = Depends(deps.get_db),
    survey_domain_in: schemas.SurveyDomainCreate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new survey_domain.
    """
    try:
        survey_domain = crud.survey_domain.create(
            db=db,
            obj_in=survey_domain_in,
        )
    except IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Домен с таким именем уже существует, выберите другое",
        )
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Передан несуществующий вопрос",
        )
    return survey_domain


@router.put("/{id}", response_model=schemas.SurveyDomain)
def update_survey_domain(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    survey_domain_in: schemas.SurveyDomainUpdate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an survey_domain.
    """
    survey_domain = crud.survey_domain.get(db=db, id=id)
    if not survey_domain:
        raise HTTPException(
            status_code=404,
            detail="Домен не найден",
        )
    try:
        survey_domain = crud.survey_domain.update(
            db=db, db_obj=survey_domain, obj_in=survey_domain_in
        )
    except IntegrityError:
        raise HTTPException(
            status_code=400,
            detail="Домен с таким именем уже существует, выберите другое",
        )
    return survey_domain


@router.get("/{id}", response_model=schemas.SurveyDomain)
def read_survey_domain_by_id(
    id: int,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get survey_domain by ID.
    """
    survey_domain = crud.survey_domain.get(db=db, id=id)
    if not survey_domain:
        raise HTTPException(
            status_code=404,
            detail="Домен не найден",
        )
    return survey_domain


@router.delete("/{id}", response_model=schemas.SurveyDomain)
def delete_survey_domain(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete an survey_domain.
    """
    survey_domain = crud.survey_domain.get(db=db, id=id)
    if not survey_domain:
        raise HTTPException(
            status_code=404,
            detail="Домен не найден",
        )
    survey_domain = crud.survey_domain.remove(db=db, id=id)
    return survey_domain
