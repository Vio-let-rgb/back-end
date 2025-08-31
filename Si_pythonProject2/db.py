from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# PostgreSQL connection string: postgresql+psycopg2://username:password@host:port/database
DATABASE_URL = "postgresql+psycopg2://postgres:12345@localhost:5432/test"

# Create Engine
engine = create_engine(DATABASE_URL, echo=True)

# Base Class for Models
Base = declarative_base()

# Session Factory
SessionLocal = sessionmaker(bind=engine)

def get_session():
    return SessionLocal()