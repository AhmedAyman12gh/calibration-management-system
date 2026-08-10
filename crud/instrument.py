from sqlalchemy.orm import Session
from model import Instrument
from schemas.instrument import InstrumentCreate, InstrumentUpdate

def get_instrument(db: Session, instrument_id: int):
    """
    Retrieves a single instrument by its primary key ID.
    Returns None if no matching record is found.
    """
    return db.query(Instrument).filter(Instrument.id == instrument_id).first()


def get_instruments(db: Session, skip: int = 0, limit: int = 100):
    """
    Retrieves a list of instruments.
    Applies offset (skip) and limit to allow for basic API pagination.
    """
    return db.query(Instrument).offset(skip).limit(limit).all()


def create_instrument(db: Session, instrument: InstrumentCreate):
    """
    Creates a new instrument record in the database.
    """
    # model_dump() converts the Pydantic model into a dictionary.
    # The ** operator unpacks this dictionary as keyword arguments for the SQLAlchemy model.
    db_instrument = Instrument(**instrument.model_dump())
    
    # Add the new object to the SQLAlchemy session
    db.add(db_instrument)
    
    # Commit the transaction to permanently write the data to the PostgreSQL database
    db.commit()
    
    # Refresh the object to retrieve any auto-generated fields from the database, such as 'id'
    db.refresh(db_instrument)
    
    return db_instrument


def update_instrument(db: Session, instrument_id: int, instrument_data: InstrumentUpdate):
    """
    Updates an existing instrument record. Performs a partial update (PATCH behavior).
    """
    # First, locate the existing record
    db_instrument = get_instrument(db, instrument_id)
    
    if db_instrument:
        # Convert the Pydantic update schema into a dictionary.
        # exclude_unset=True is crucial here: it ensures that we only extract the fields 
        # the client explicitly sent in the request payload. This prevents us from 
        # accidentally overwriting existing database values with 'None'.
        update_data = instrument_data.model_dump(exclude_unset=True)
        
        # Dynamically iterate over the dictionary and update the SQLAlchemy object attributes
        for key, value in update_data.items():
            setattr(db_instrument, key, value)
            
        # Commit the changes and refresh the instance
        db.commit()
        db.refresh(db_instrument)
        
    return db_instrument


def delete_instrument(db: Session, instrument_id: int):
    """
    Deletes an instrument record from the database.
    """
    # Locate the existing record
    db_instrument = get_instrument(db, instrument_id)
    
    if db_instrument:
        # Mark the object for deletion within the current session
        db.delete(db_instrument)
        
        # Commit the transaction to execute the DELETE statement in the database
        db.commit()
        
    return db_instrument