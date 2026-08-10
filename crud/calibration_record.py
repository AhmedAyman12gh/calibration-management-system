from sqlalchemy.orm import Session
from model import CalibrationRecord
from schemas.calibration_record import CalibrationRecordCreate, CalibrationRecordUpdate

def get_calibration_record(db: Session, record_id: int):
    return db.query(CalibrationRecord).filter(CalibrationRecord.id == record_id).first()

def get_calibration_records(db: Session, skip: int = 0, limit: int = 100):
    return db.query(CalibrationRecord).offset(skip).limit(limit).all()

def create_calibration_record(db: Session, record: CalibrationRecordCreate):
    db_record = CalibrationRecord(**record.model_dump())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

def update_calibration_record(db: Session, record_id: int, record_data: CalibrationRecordUpdate):
    db_record = get_calibration_record(db, record_id)
    if db_record:
        update_data = record_data.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_record, key, value)
        db.commit()
        db.refresh(db_record)
    return db_record

def delete_calibration_record(db: Session, record_id: int):
    db_record = get_calibration_record(db, record_id)
    if db_record:
        db.delete(db_record)
        db.commit()
    return db_record