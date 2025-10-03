from sqlmodel import SQLModel, Field
from timescaledb import TimescaleModel
from typing import Optional, List
from datetime import datetime
import pytz
import sqlmodel

UTC = pytz.UTC

def get_utc_now():
    return datetime.now(UTC)

class EventModel(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    item: str
    price: Optional[float] = 0
    description: Optional[str] = ""
    created_at: datetime = Field (
        default_factory=get_utc_now,
        sa_type=sqlmodel.DateTime(timezone=True),
        nullable=False
    )
    updated_at: datetime = Field (
        default_factory=None,
        sa_type=sqlmodel.DateTime(timezone=True),
        nullable=False
    )

class ItemsModel(TimescaleModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    item: str
    price: Optional[float] = 0
    description: Optional[str] = ""
    created_at: datetime = Field (
        default_factory=get_utc_now,
        sa_type=sqlmodel.DateTime(timezone=True),
        nullable=False
    )
    updated_at: datetime = Field (
        default_factory=None,
        sa_type=sqlmodel.DateTime(timezone=True),
        nullable=False
    )


class EventListModel(SQLModel):
     results: List[EventModel] 
     count: int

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