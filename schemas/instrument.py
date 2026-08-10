from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional

class InstrumentBase(BaseModel):
    """
    Base schema containing shared properties for all Instrument models.
    The 'tag' field is required because the database column sets nullable=False.
    """
    tag: str
    name: Optional[str] = None
    serial: Optional[str] = None
    department: Optional[str] = None
    room: Optional[str] = None
    system: Optional[str] = None
    area: Optional[str] = None
    frequency: Optional[str] = None
    calType: Optional[str] = None
    calPerformer: Optional[str] = None
    criticality: Optional[str] = None
    resolution: Optional[str] = None
    dueDate: Optional[datetime] = None
    active: bool = True
    kind: Optional[str] = None


class InstrumentCreate(InstrumentBase):
    """
    Schema for creating a new Instrument.
    Inherits everything directly from InstrumentBase. No additional fields are needed
    because 'tag' is already required and the rest correctly default to None or True.
    """
    pass


class InstrumentUpdate(BaseModel):
    """
    Schema for updating an existing Instrument via PATCH/PUT.
    Does not inherit from InstrumentBase because every single field must be strictly
    optional here to allow partial updates without overwriting existing data.
    """
    tag: Optional[str] = None
    name: Optional[str] = None
    serial: Optional[str] = None
    department: Optional[str] = None
    room: Optional[str] = None
    system: Optional[str] = None
    area: Optional[str] = None
    frequency: Optional[str] = None
    calType: Optional[str] = None
    calPerformer: Optional[str] = None
    criticality: Optional[str] = None
    resolution: Optional[str] = None
    dueDate: Optional[datetime] = None
    active: Optional[bool] = None
    kind: Optional[str] = None


class InstrumentOut(InstrumentBase):
    """
    Schema for returning Instrument data to the client.
    Inherits the core fields and adds the auto-generated database primary key.
    """
    id: int

    # Configures Pydantic to read data directly from the SQLAlchemy model attributes
    model_config = ConfigDict(from_attributes=True)