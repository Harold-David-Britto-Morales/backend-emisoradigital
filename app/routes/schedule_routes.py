from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.schedule import Schedule
from app.schemas.schedule_schema import ScheduleCreate, ScheduleResponse
from app.services.auth_dependency import get_current_user

router = APIRouter(prefix="/schedule", tags=["Schedule"])


@router.post("/", response_model=ScheduleResponse)
def create_schedule(
    schedule: ScheduleCreate,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)
):
    new_item = Schedule(**schedule.dict())
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item


@router.get("/", response_model=list[ScheduleResponse])
def get_schedule(db: Session = Depends(get_db)):
    return db.query(Schedule).all()


@router.put("/{schedule_id}", response_model=ScheduleResponse)
def update_schedule(
    schedule_id: int,
    updated: ScheduleCreate,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)
):
    item = db.query(Schedule).filter(Schedule.id == schedule_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="No encontrado")

    for key, value in updated.dict().items():
        setattr(item, key, value)

    db.commit()
    db.refresh(item)

    return item


@router.delete("/{schedule_id}")
def delete_schedule(
    schedule_id: int,
    db: Session = Depends(get_db),
    user: str = Depends(get_current_user)
):
    item = db.query(Schedule).filter(Schedule.id == schedule_id).first()

    if not item:
        raise HTTPException(status_code=404, detail="No encontrado")

    db.delete(item)
    db.commit()

    return {"message": "Eliminado"}