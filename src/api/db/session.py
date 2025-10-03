"""
we need engine and lifespan for our database 
"""
import sqlmodel
from sqlmodel import SQLModel, Session
from .configuration import DATABASE_URL

if DATABASE_URL == "":
    raise NotImplemented("the DATABASE_URL needs to be set")

engine = sqlmodel.create_engine(DATABASE_URL)

def init_db():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session