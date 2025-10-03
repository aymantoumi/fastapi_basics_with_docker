from fastapi import APIRouter, Depends, HTTPException
from .models import EventModel, EventListModel, get_utc_now
from ..db import get_session
from sqlmodel import Session, select, delete
router = APIRouter()
# from ..db import DATABASE_URL

# print(DATABASE_URL)

# get methods here 
@router.get("/", response_model=EventListModel)
def read_events(session: Session = Depends(get_session)):
    query = select(EventModel).limit(100)
    db_results = session.exec(query).all()

    return {
        "results": db_results,
        "count": len(db_results)
    }

@router.get("/{event_id}", response_model=EventModel)
def read_events(event_id:int, session: Session = Depends(get_session)):
    # search for rows
    query = select(EventModel).where(EventModel.id == event_id)
    db_results = session.exec(query).first()
    if not db_results:
        raise HTTPException(status_code=404, detail="event not found")
    return db_results

# post methods
# sending data to endpoint and recieve a response

@router.post("/", response_model=EventModel)
def post_event(
        payload: EventModel, 
        session: Session = Depends(get_session)
    ):
    db_obj = EventModel.model_validate(payload)
    session.add(db_obj)
    session.commit()
    session.refresh(db_obj)
    return db_obj


@router.put('/{event_id}', response_model=EventModel)
def update_event(event_id:int, payload:EventModel, session: Session = Depends(get_session)):

    query = select(EventModel).where(EventModel.id == event_id)
    db_obj = session.exec(query).first()
    if not db_obj:
        raise HTTPException(status_code=404, detail="event not found")
    
    data = payload.model_dump(exclude_unset=False)

    protected_fields = {"id", "created_at"} 

    for key, value in data.items():
        if key not in protected_fields: 
            setattr(db_obj, key, value)

    db_obj.updated_at = get_utc_now()
    session.add(db_obj)
    session.commit()
    session.refresh(db_obj)
    
    return db_obj

@router.delete('/{event_id}', response_model=EventModel)
def delete_event(event_id:int, session: Session = Depends(get_session)):
    # 
    result = session.exec(delete(EventModel).where(EventModel.id == event_id))
    # result.rowcount tells us how many rows were deleted
    if result.rowcount == 0:
        raise HTTPException(status_code=404, detail="Event not found")

    session.commit()
    return {"message": "Deleted with success"}