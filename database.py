from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Add your PostgreSQL URL here
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:24225873@localhost:5432/calibration_db"

# Removed connect_args={"check_same_thread": False} as it is invalid for PostgreSQL
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    """Dependency to get a database session and ensure it closes after use."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
