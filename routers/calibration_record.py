from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db

from schemas.calibration_record import (
    CalibrationRecordCreate,
    CalibrationRecordUpdate,
    CalibrationRecordOut
)

from crud import calibration_record as crud_record

from auth import get_current_user
from permissions import require_technician, require_supervisor

from model import User


router = APIRouter(
    prefix="/calibration-records",
    tags=["Calibration Records"]
)


@router.post("/", response_model=CalibrationRecordOut, status_code=status.HTTP_201_CREATED)
def create_record(
    record: CalibrationRecordCreate,
    db: Session = Depends(get_db),
    user: User = Depends(require_technician)
):
    return crud_record.create_calibration_record(
        db=db,
        record=record
    )


@router.get("/", response_model=List[CalibrationRecordOut])
def get_records(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    return crud_record.get_calibration_records(
        db=db,
        skip=skip,
        limit=limit
    )


@router.get("/{record_id}", response_model=CalibrationRecordOut)
def get_record(
    record_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    db_record = crud_record.get_calibration_record(
        db=db,
        record_id=record_id
    )

    if db_record is None:
        raise HTTPException(
            status_code=404,
            detail="Calibration Record not found"
        )

    return db_record


@router.patch("/{record_id}", response_model=CalibrationRecordOut)
def update_record(
    record_id: int,
    record: CalibrationRecordUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(require_supervisor)
):

    db_record = crud_record.get_calibration_record(
        db=db,
        record_id=record_id
    )

    if db_record is None:
        raise HTTPException(
            status_code=404,
            detail="Calibration Record not found"
        )

    return crud_record.update_calibration_record(
        db=db,
        record_id=record_id,
        record_data=record
    )


@router.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_record(
    record_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(require_supervisor)
):

    db_record = crud_record.get_calibration_record(
        db=db,
        record_id=record_id
    )

    if db_record is None:
        raise HTTPException(
            status_code=404,
            detail="Calibration Record not found"
        )

    crud_record.delete_calibration_record(
        db=db,
        record_id=record_id
    )

    return None