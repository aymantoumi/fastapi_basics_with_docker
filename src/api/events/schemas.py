# from pydantic import BaseModel
from typing import List, Optional
from sqlmodel import SQLModel, Field
import sqlmodel 
from datetime import datetime, timezone

"""
All those fields bellow are required 
"""
def get_utc_now():
    return datetime.now(timezone.utc).replace(tzinfo=timezone.utc)

class EventSchema(SQLModel):
    id: Optional[int] = Field(default=None, primary_key=True)
    item: str
    price: Optional[float] = 0
    description: Optional[str] = ""
    updated_at: datetime = Field (
        default_factory=get_utc_now,
        sa_type=sqlmodel.DateTime(timezone=True),
        nullable=False
    )

# class EventSchema(SQLModel):
#     id: Optional[int] = Field(default=None, primary_key=True)
#     path: str

class EventListSchema(SQLModel):
    items: List[EventSchema]

class EventCreateSchema(SQLModel):
    path: str

class EventUpdateSchema(SQLModel):
    description: str

"""
let's wokr with some optional fields 
"""
class EvenetOptionalData(SQLModel):
    id: int
    page: Optional[str] = ""
    path: Optional[str] = ""


'''
in the EventListSchema class we have results the type of it is list of EventSchema
EventSchema is id and th value of it should be int 
think of it like RegEx
'''