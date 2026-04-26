from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from fastapi import Query
from typing import Annotated

from enum import Enum
from app.database import create_dband_tables


app = FastAPI()

@app.on_event("start_up")
def on_startup():
    create_db_and_tables()