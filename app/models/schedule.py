from sqlalchemy import Column, Integer, String, Time
from app.database import Base

class Schedule(Base):

    __tablename__ = "schedule"

    id = Column(Integer, primary_key=True, index=True)
    program_name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    day_of_week = Column(String, nullable=False)
    start_time = Column(Time)
    end_time = Column(Time)