from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.event import Event
from app.schemas.event_schema import EventCreate, EventResponse
from app.services.auth_dependency import get_current_user

router = APIRouter(prefix="/events", tags=["Events"])


# 🔓 GET - público (NO protegido)
@router.get("/", response_model=list[EventResponse])
def get_events(db: Session = Depends(get_db)):
    return db.query(Event).all()


# 🔓 GET por ID - público
@router.get("/{event_id}", response_model=EventResponse)
def get_event(event_id: int, db: Session = Depends(get_db)):
    event = db.query(Event).filter(Event.id == event_id).first()
    if not event:
        raise HTTPException(status_code=404, detail="Evento no encontrado")
    return event


# 🔒 POST - protegido
@router.post("/", response_model=EventResponse)
def create_event(
    event: EventCreate,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)  # 👈 ESTA LÍNEA PROTEGE
):
    new_event = Event(**event.dict())

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return new_event


# 🔒 PUT - protegido
@router.put("/{event_id}", response_model=EventResponse)
def update_event(
    event_id: int,
    updated_event: EventCreate,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)  # 👈 PROTEGIDO
):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(status_code=404, detail="Evento no encontrado")

    for key, value in updated_event.dict().items():
        setattr(event, key, value)

    db.commit()
    db.refresh(event)

    return event


# 🔒 DELETE - protegido
@router.delete("/{event_id}")
def delete_event(
    event_id: int,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)  # 👈 PROTEGIDO
):
    event = db.query(Event).filter(Event.id == event_id).first()

    if not event:
        raise HTTPException(status_code=404, detail="Evento no encontrado")

    db.delete(event)
    db.commit()

    return {"message": "Evento eliminado"}