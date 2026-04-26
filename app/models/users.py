from typing import Annotated

from sqlmodel import Field, Session, SQLModel
import datetime

class User(SQLModel, table=True):
    user_id: int | None = Field(default = None, primary_key=True)
    first_name: str 
    last_name: str
    date_of_birth: datetime.date | None = None
    handicap: float = 54.0 -
    
