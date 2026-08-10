from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class CalibrationRecordBase(BaseModel):
    """
    Base schema for Calibration Record.
    'instrumentId' is strictly required to link the record to an existing instrument.
    """
    instrumentId: int
    standardId: Optional[int] = None
    vendorId: Optional[int] = None
    calDate: Optional[datetime] = None
    dueDate: Optional[datetime] = None
    calType: Optional[str] = None
    certificateNo: Optional[str] = None
    result: Optional[str] = None
    asFoundResult: Optional[str] = None
    asLeftResult: Optional[str] = None
    isOOT: Optional[bool] = None
    decisionRule: Optional[str] = None
    status: Optional[str] = None
    createdTs: Optional[datetime] = None
    createdBy: Optional[int] = None
    performedBy: Optional[int] = None

class CalibrationRecordCreate(CalibrationRecordBase):
    """
    Schema for creating a Calibration Record.
    """
    pass

class CalibrationRecordUpdate(BaseModel):
    """
    Schema for updating a Calibration Record. All fields are optional.
    """
    instrumentId: Optional[int] = None
    standardId: Optional[int] = None
    vendorId: Optional[int] = None
    calDate: Optional[datetime] = None
    dueDate: Optional[datetime] = None
    calType: Optional[str] = None
    certificateNo: Optional[str] = None
    result: Optional[str] = None
    asFoundResult: Optional[str] = None
    asLeftResult: Optional[str] = None
    isOOT: Optional[bool] = None
    decisionRule: Optional[str] = None
    status: Optional[str] = None
    createdTs: Optional[datetime] = None
    createdBy: Optional[int] = None
    performedBy: Optional[int] = None

class CalibrationRecordOut(CalibrationRecordBase):
    """
    Schema for returning a Calibration Record, including the generated primary key.
    """
    id: int

    model_config = ConfigDict(from_attributes=True)