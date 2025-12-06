from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declaractive_base


SQLAlCHEMY_DATABASE_URL = "postgresql:///postgres:postgres@localhost:5432"

engine = create_engine(SQLAlCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, bind=engine)

Base = declaractive_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()