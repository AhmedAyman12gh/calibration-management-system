from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base, engine

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    fullName = Column(String)
    role = Column(String)
    salt = Column(String)
    hash = Column(String)
    active = Column(Boolean, default=True)
    mustChange = Column(Boolean, default=False)
    failed = Column(Integer, default=0)
    lockedUntil = Column(DateTime, nullable=True)
    lastLogin = Column(DateTime, nullable=True)

    # Relationships
    created_records = relationship("CalibrationRecord", foreign_keys="[CalibrationRecord.createdBy]", back_populates="creator")
    performed_records = relationship("CalibrationRecord", foreign_keys="[CalibrationRecord.performedBy]", back_populates="performer")
    audit_logs = relationship("AuditLogEntry", back_populates="user")
    audit_reviews = relationship("AuditReview", back_populates="user")


class Vendor(Base):
    __tablename__ = "vendors"

    id = Column(Integer, primary_key=True, index=True)
    vendorId = Column(String, unique=True, index=True)
    name = Column(String, nullable=False)
    accredBody = Column(String)
    accredNo = Column(String)
    scope = Column(String)
    accredFrom = Column(DateTime)
    accredTo = Column(DateTime)
    contact = Column(String)
    active = Column(Boolean, default=True)

    # Relationships
    standards = relationship("Standard", back_populates="vendor")
    calibration_records = relationship("CalibrationRecord", back_populates="vendor")


class Standard(Base):
    __tablename__ = "standards"

    id = Column(Integer, primary_key=True, index=True)
    vendorId = Column(Integer, ForeignKey("vendors.id"))
    stdId = Column(String, unique=True, index=True)
    name = Column(String)
    manufacturer = Column(String)
    model = Column(String)
    serial = Column(String)
    certNo = Column(String)
    calDate = Column(DateTime)
    dueDate = Column(DateTime)
    uncertValue = Column(Float)
    k = Column(Float) # Coverage factor
    traceableTo = Column(String)
    accuracyValue = Column(Float)
    accuracyUnit = Column(String)
    range = Column(String)

    # Relationships
    vendor = relationship("Vendor", back_populates="standards")
    calibration_records = relationship("CalibrationRecord", back_populates="standard")


class Instrument(Base):
    __tablename__ = "instruments"

    id = Column(Integer, primary_key=True, index=True)
    tag = Column(String, unique=True, index=True, nullable=False)
    name = Column(String)
    serial = Column(String)
    department = Column(String)
    room = Column(String)
    system = Column(String)
    area = Column(String)
    frequency = Column(String)
    calType = Column(String)
    calPerformer = Column(String)
    criticality = Column(String)
    resolution = Column(String)
    dueDate = Column(DateTime)
    active = Column(Boolean, default=True)
    kind = Column(String)

    # Relationships
    calibration_records = relationship("CalibrationRecord", back_populates="instrument")


class CalibrationRecord(Base):
    __tablename__ = "calibration_records"

    id = Column(Integer, primary_key=True, index=True)
    instrumentId = Column(Integer, ForeignKey("instruments.id"), nullable=False)
    standardId = Column(Integer, ForeignKey("standards.id"), nullable=True)
    vendorId = Column(Integer, ForeignKey("vendors.id"), nullable=True)
    
    calDate = Column(DateTime)
    dueDate = Column(DateTime)
    calType = Column(String)
    certificateNo = Column(String)
    result = Column(String)
    asFoundResult = Column(String)
    asLeftResult = Column(String)
    isOOT = Column(Boolean)
    decisionRule = Column(String)
    status = Column(String)
    createdTs = Column(DateTime)

    # Foreign Keys linking to User table for creator and performer
    createdBy = Column(Integer, ForeignKey("users.id"))
    performedBy = Column(Integer, ForeignKey("users.id"))

    # Relationships
    instrument = relationship("Instrument", back_populates="calibration_records")
    standard = relationship("Standard", back_populates="calibration_records")
    vendor = relationship("Vendor", back_populates="calibration_records")
    creator = relationship("User", foreign_keys=[createdBy], back_populates="created_records")
    performer = relationship("User", foreign_keys=[performedBy], back_populates="performed_records")
    
    test_points = relationship("TestPoint", back_populates="record", cascade="all, delete-orphan")
    balance_tests = relationship("BalanceTest", back_populates="record", cascade="all, delete-orphan")


class TestPoint(Base):
    __tablename__ = "test_points"

    id = Column(Integer, primary_key=True, index=True) # Implicit ID created for DB row management
    recordId = Column(Integer, ForeignKey("calibration_records.id"), nullable=False)
    label = Column(String)
    nominal = Column(Float)
    unit = Column(String)
    tolerance = Column(Float)
    asFound = Column(Float)
    asLeft = Column(Float)
    foundOk = Column(Boolean)
    leftOk = Column(Boolean)
    uncertainty = Column(Float)
    TUR = Column(Float) # Test Uncertainty Ratio

    # Relationships
    record = relationship("CalibrationRecord", back_populates="test_points")


class BalanceTest(Base):
    __tablename__ = "balance_tests"

    id = Column(Integer, primary_key=True, index=True)
    recordId = Column(Integer, ForeignKey("calibration_records.id"), nullable=False)
    test_type = Column(String) # e.g., linearity, repeatability
    readings = Column(Text)    # Storing array of readings as text/JSON depending on DB
    date = Column(DateTime)
    result = Column(String)

    # Relationships
    record = relationship("CalibrationRecord", back_populates="balance_tests")


class AuditLogEntry(Base):
    __tablename__ = "audit_log_entries"

    seq = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    ts = Column(DateTime, nullable=False)
    action = Column(String, nullable=False)
    entity = Column(String)
    entityId = Column(String)
    field = Column(String)
    oldValue = Column(Text)
    newValue = Column(Text)
    reason = Column(String)
    details = Column(Text)
    prev = Column(String) # Hash of the previous entry for chaining
    hash = Column(String) # Hash of the current entry

    # Relationships
    user = relationship("User", back_populates="audit_logs")


class AuditReview(Base):
    __tablename__ = "audit_reviews"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    review_from = Column("from", DateTime) # 'from' is a reserved keyword in Python, mapping it to 'review_from'
    review_to = Column("to", DateTime)     # 'to' mapped to 'review_to'
    entriesCovered = Column(Integer)
    findings = Column(Text)
    name = Column(String)
    role = Column(String)
    ts = Column(DateTime)

    # Relationships
    user = relationship("User", back_populates="audit_reviews")


# Create all tables in the database. This is equivalent to "Create Table" statements in raw SQL.
Base.metadata.create_all(bind=engine)    