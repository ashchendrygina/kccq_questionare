from typing import Any
from io import BytesIO
from datetime import datetime

from fastapi import APIRouter, Depends, Response, Request
from sqlalchemy.orm import Session

from app import models
from app.api import deps
from app.export import export_surveys
from fastapi.responses import StreamingResponse

from app.models.patient import PatientDisposition

router = APIRouter()


# We return the xlsx file with the survey results
@router.get("/full")
def export_to_excel(
    response: Response,
    request: Request,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Export to excel
    """
    output = BytesIO()
    export_surveys(output, db)
    output.seek(0)
    # Generate a file name from current datetime
    name = "KCCQ_export_" + datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    return StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{name}.xlsx"'},
    )


@router.get("/stationary")
def export_to_excel_stationary(
    response: Response,
    request: Request,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Export to excel
    """
    output = BytesIO()
    export_surveys(output, db, PatientDisposition.STATIONARY)
    output.seek(0)
    # Generate a file name from current datetime
    name = "KCCQ_export_stationary_" + datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    return StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{name}.xlsx"'},
    )


@router.get("/ambulatory")
def export_to_excel_ambulatory(
    response: Response,
    request: Request,
    db: Session = Depends(deps.get_db),
    current_user: models.User = Depends(deps.get_current_active_user),
) -> Any:
    """
    Export to excel
    """
    output = BytesIO()
    export_surveys(output, db, PatientDisposition.AMBULATORY)
    output.seek(0)
    # Generate a file name from current datetime
    name = "KCCQ_export_ambulatory_" + datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    return StreamingResponse(
        output,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{name}.xlsx"'},
    )
