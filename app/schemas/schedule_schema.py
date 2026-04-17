from pydantic import BaseModel
from datetime import time
from typing import Optional

class ScheduleBase(BaseModel):
    program_name: str
    description: Optional[str] = None
    day_of_week: str
    start_time: time
    end_time: time

class ScheduleCreate(ScheduleBase):
    pass

class ScheduleResponse(ScheduleBase):
    id: int

    class Config:
        from_attributes = True