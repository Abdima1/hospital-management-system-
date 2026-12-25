from sqlalchemy import String, Date, Time
from sqlalchemy.orm import Mapped, mapped_column
from .database import Base

class Patient(Base):
    __tablename__="patients"
    id: Mapped[int]=mapped_column(primary_key=True,index=True)
    full_name: Mapped[str]=mapped_column(String(140))
    date_of_birth: Mapped[str]=mapped_column(String(10))
    email: Mapped[str]=mapped_column(String(160),unique=True,index=True)
    phone: Mapped[str]=mapped_column(String(40),default="")

class Appointment(Base):
    __tablename__="appointments"
    id: Mapped[int]=mapped_column(primary_key=True,index=True)
    patient_name: Mapped[str]=mapped_column(String(140))
    doctor_name: Mapped[str]=mapped_column(String(140))
    department: Mapped[str]=mapped_column(String(100))
    appointment_date: Mapped[str]=mapped_column(String(10))
    appointment_time: Mapped[str]=mapped_column(String(5))
    status: Mapped[str]=mapped_column(String(30),default="Scheduled")
