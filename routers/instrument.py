from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db

from schemas.instrument import InstrumentCreate, InstrumentUpdate, InstrumentOut

from crud import instrument as crud_instrument

from auth import get_current_user
from permissions import require_supervisor, require_admin

from model import User


router = APIRouter(
    prefix="/instruments",
    tags=["Instruments"]
)


@router.post("/", response_model=InstrumentOut, status_code=status.HTTP_201_CREATED)
def create_instrument(
    instrument: InstrumentCreate,
    db: Session = Depends(get_db),
    user: User = Depends(require_supervisor)
):
    return crud_instrument.create_instrument(
        db=db,
        instrument=instrument
    )


@router.get("/", response_model=List[InstrumentOut])
def get_instruments(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):
    return crud_instrument.get_instruments(
        db=db,
        skip=skip,
        limit=limit
    )


@router.get("/{instrument_id}", response_model=InstrumentOut)
def get_instrument(
    instrument_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user)
):

    db_instrument = crud_instrument.get_instrument(
        db=db,
        instrument_id=instrument_id
    )

    if db_instrument is None:
        raise HTTPException(
            status_code=404,
            detail="Instrument not found"
        )

    return db_instrument


@router.patch("/{instrument_id}", response_model=InstrumentOut)
def update_instrument(
    instrument_id: int,
    instrument: InstrumentUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(require_supervisor)
):

    db_instrument = crud_instrument.get_instrument(
        db=db,
        instrument_id=instrument_id
    )

    if db_instrument is None:
        raise HTTPException(
            status_code=404,
            detail="Instrument not found"
        )

    return crud_instrument.update_instrument(
        db=db,
        instrument_id=instrument_id,
        instrument_data=instrument
    )


@router.delete("/{instrument_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_instrument(
    instrument_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(require_admin)
):

    db_instrument = crud_instrument.get_instrument(
        db=db,
        instrument_id=instrument_id
    )

    if db_instrument is None:
        raise HTTPException(
            status_code=404,
            detail="Instrument not found"
        )

    crud_instrument.delete_instrument(
        db=db,
        instrument_id=instrument_id
    )

    return None