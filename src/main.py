from typing import Union
from contextlib import asynccontextmanager
from fastapi import FastAPI
from api import events_router, init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    #before app startup 
    init_db()
    yield
    #clean up 


app = FastAPI(lifespan=lifespan)
app.include_router(events_router, prefix='/api/events')

@app.get("/")
def read_root():
    return {"Hello": "Worlder"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}


@app.get("/my-test")
def read_my_test():
    return {"my test": "works"}