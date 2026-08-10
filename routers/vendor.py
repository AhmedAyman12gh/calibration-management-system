from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db

from schemas.vendor import VendorCreate, VendorUpdate, VendorOut

from crud import vendor as crud_vendor

from auth import get_current_user
from permissions import require_technician, require_supervisor

from model import User


router = APIRouter(
    prefix="/vendors",
    tags=["Vendors"]
)


@router.post("/", response_model=VendorOut, status_code=status.HTTP_201_CREATED)
def create_vendor(
    vendor: VendorCreate,
    db: Session = Depends(get_db),
    user: User = Depends(require_supervisor)
):
    return crud_vendor.create_vendor(
        db=db,
        vendor=vendor
    )


@router.get("/", response_model=List[VendorOut])
def get_vendors(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    user: User = Depends(require_technician)
):
    return crud_vendor.get_vendors(
        db=db,
        skip=skip,
        limit=limit
    )


@router.get("/{vendor_id}", response_model=VendorOut)
def get_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(require_technician)
):

    db_vendor = crud_vendor.get_vendor(
        db=db,
        vendor_id=vendor_id
    )

    if db_vendor is None:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    return db_vendor


@router.patch("/{vendor_id}", response_model=VendorOut)
def update_vendor(
    vendor_id: int,
    vendor: VendorUpdate,
    db: Session = Depends(get_db),
    user: User = Depends(require_supervisor)
):

    db_vendor = crud_vendor.get_vendor(
        db=db,
        vendor_id=vendor_id
    )

    if db_vendor is None:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    return crud_vendor.update_vendor(
        db=db,
        vendor_id=vendor_id,
        vendor_data=vendor
    )


@router.delete("/{vendor_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_vendor(
    vendor_id: int,
    db: Session = Depends(get_db),
    user: User = Depends(require_supervisor)
):

    db_vendor = crud_vendor.get_vendor(
        db=db,
        vendor_id=vendor_id
    )

    if db_vendor is None:
        raise HTTPException(
            status_code=404,
            detail="Vendor not found"
        )

    crud_vendor.delete_vendor(
        db=db,
        vendor_id=vendor_id
    )

    return None