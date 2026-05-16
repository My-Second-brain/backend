# SQLAlchemy is used to talk with database. 
# so you need engine creator, session creator and declarative base so import them

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/secondmind"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(
    bind = engine,
    autocommit = False,
    autoflush = False
)


Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()