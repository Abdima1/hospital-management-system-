from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import select
from .database import Base,engine,get_db
from .models import Patient,Appointment
from .schemas import PatientCreate,PatientOut,AppointmentCreate,AppointmentOut

@asynccontextmanager
async def lifespan(app:FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app=FastAPI(title="Hospital Management API",version="1.0.0",lifespan=lifespan)
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_methods=["*"],allow_headers=["*"])

@app.get("/health")
def health(): return {"status":"healthy","service":"hospital-api"}

@app.get("/patients",response_model=list[PatientOut])
def patients(db:Session=Depends(get_db)):
    return db.scalars(select(Patient).order_by(Patient.full_name)).all()

@app.post("/patients",response_model=PatientOut,status_code=201)
def create_patient(payload:PatientCreate,db:Session=Depends(get_db)):
    if db.scalar(select(Patient).where(Patient.email==payload.email)):
        raise HTTPException(status_code=409,detail="A patient with this email already exists")
    item=Patient(**payload.model_dump());db.add(item);db.commit();db.refresh(item);return item

@app.delete("/patients/{patient_id}",status_code=204)
def delete_patient(patient_id:int,db:Session=Depends(get_db)):
    item=db.get(Patient,patient_id)
    if not item: raise HTTPException(status_code=404,detail="Patient not found")
    db.delete(item);db.commit()

@app.get("/appointments",response_model=list[AppointmentOut])
def appointments(db:Session=Depends(get_db)):
    return db.scalars(select(Appointment).order_by(Appointment.appointment_date,Appointment.appointment_time)).all()

@app.post("/appointments",response_model=AppointmentOut,status_code=201)
def create_appointment(payload:AppointmentCreate,db:Session=Depends(get_db)):
    item=Appointment(**payload.model_dump());db.add(item);db.commit();db.refresh(item);return item

@app.patch("/appointments/{appointment_id}/status",response_model=AppointmentOut)
def update_appointment_status(appointment_id:int,status:str,db:Session=Depends(get_db)):
    if status not in {"Scheduled","Completed","Cancelled"}: raise HTTPException(status_code=422,detail="Invalid status")
    item=db.get(Appointment,appointment_id)
    if not item: raise HTTPException(status_code=404,detail="Appointment not found")
    item.status=status;db.commit();db.refresh(item);return item
