from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class VendorBase(BaseModel):
    """
    Base schema for Vendor.
    The 'name' field is strictly required as per the database model.
    """
    vendorId: Optional[str] = None
    name: str
    accredBody: Optional[str] = None
    accredNo: Optional[str] = None
    scope: Optional[str] = None
    accredFrom: Optional[datetime] = None
    accredTo: Optional[datetime] = None
    contact: Optional[str] = None
    active: bool = True

class VendorCreate(VendorBase):
    """
    Schema for creating a Vendor. Inherits from VendorBase.
    """
    pass

class VendorUpdate(BaseModel):
    """
    Schema for updating a Vendor. All fields are optional to allow partial updates.
    """
    vendorId: Optional[str] = None
    name: Optional[str] = None
    accredBody: Optional[str] = None
    accredNo: Optional[str] = None
    scope: Optional[str] = None
    accredFrom: Optional[datetime] = None
    accredTo: Optional[datetime] = None
    contact: Optional[str] = None
    active: Optional[bool] = None

class VendorOut(VendorBase):
    """
    Schema for returning a Vendor, mapping database attributes to the model.
    """
    id: int
    
    model_config = ConfigDict(from_attributes=True)