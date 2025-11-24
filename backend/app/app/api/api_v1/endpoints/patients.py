import json
from typing import Any, List

from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy.orm import Session

from app import crud, models, schemas
from app.api import deps
from app.utils import parse_query_params
from app.core.celery_app import celery_app

router = APIRouter()


@router.get("/", response_model=List[schemas.Patient])
def read_patients(
    response: Response,
    request: Request,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Retrieve patients.
    """
    filter, range, sort = parse_query_params(request)

    patients = crud.patient.get_multi(
        db,
        skip=range[0],
        limit=(range[1] - range[0]),
        sort_by=sort[0],
        sort_order=sort[1],
    )
    count = crud.patient.count(db)
    response.headers["Content-Range"] = f"patients {range[0]}-{range[1]}/{count}"

    return patients


@router.post("/", response_model=schemas.Patient)
def create_patient(
    *,
    db: Session = Depends(deps.get_db),
    patient_in: schemas.PatientCreate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Create new patient.
    """
    patient = crud.patient.create(db=db, obj_in=patient_in)

    return patient


@router.put("/{id}", response_model=schemas.Patient)
def update_patient(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    patient_in: schemas.PatientUpdate,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Update an patient.
    """
    patient = crud.patient.get(db=db, id=id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    patient = crud.patient.update(db=db, db_obj=patient, obj_in=patient_in)

    return patient


@router.get("/{id}", response_model=schemas.Patient)
def read_patient(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Get patient by ID.
    """
    patient = crud.patient.get(db=db, id=id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


@router.delete("/{id}", response_model=schemas.Patient)
def delete_patient(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Delete a patient.
    """
    patient = crud.patient.get(db=db, id=id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    patient = crud.patient.remove(db=db, id=id)

    return patient


# Generate an invite code for a patient
@router.post("/{id}/invite", response_model=schemas.Patient)
def invite_patient(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    patient = crud.patient.get(db=db, id=id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    # If patient already authorized, send them a notification
    print(patient.telegram_id)
    if patient.telegram_id is not None:
        print("Sending a notification to the patient")
        celery_app.send_task(
            "app.worker.send_telegram_message",
            args=[
                patient.telegram_id,
                "Администратор отвязал Вас от этого профиля Telegram.",
            ],
        )

    # Generate an invite code
    patient = crud.patient.generate_invite_code(db=db, id=id)

    return patient


@router.post("/{id}/send_message", response_model=schemas.Patient)
def send_message_to_patient(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    message: schemas.Msg,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    patient = crud.patient.get(db=db, id=id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    if not patient.telegram_id:
        raise HTTPException(
            status_code=404, detail="Patient does not have a Telegram ID"
        )

    # Send a message to the patient
    celery_app.send_task(
        "app.worker.send_telegram_message",
        args=[
            patient.telegram_id,
            f"Вам сообщение от администратора:\n\n{message.msg}",
        ],
    )

    return patient


@router.post("/{id}/send_survey", response_model=schemas.Patient)
def send_survey_to_patient(
    *,
    db: Session = Depends(deps.get_db),
    id: int,
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    patient = crud.patient.generate_access_token(db=db, id=id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    if not patient.telegram_id:
        raise HTTPException(
            status_code=404, detail="Patient does not have a Telegram ID"
        )

    # Send a message to the patient
    celery_app.send_task(
        "app.worker.send_survey_in_telegram",
        args=[
            patient.telegram_id,
            patient.survey_access_code,
            patient.language.value,
        ],
    )

    return patient
