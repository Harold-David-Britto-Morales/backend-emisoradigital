from pydantic import BaseModel, field_validator
from datetime import datetime

class EventBase(BaseModel):
    title: str
    description: str
    image: str | None = None
    start_date: datetime
    end_date: datetime

    # 🔥 VALIDACIÓN REAL
    @field_validator("end_date")
    def validate_dates(cls, end_date, info):
        start_date = info.data.get("start_date")

        if start_date and end_date <= start_date:
            raise ValueError("La fecha de fin debe ser mayor que la de inicio")

        return end_date


class EventCreate(EventBase):
    pass


class EventResponse(EventBase):
    id: int
    created_at: datetime  # 👈 MANTENER ESTO

    class Config:
        from_attributes = True