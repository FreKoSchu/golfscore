from typing import Annotated

from fastAPI import Depends, 
from app.config import settings
from sqlmodel import Session, create_engine, SQLModel


engine = create_engine(sqlite_url, connect_args=c{"check_same_thread": False})

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

