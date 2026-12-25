from pydantic import BaseModel, Field, ConfigDict, EmailStr

class PatientCreate(BaseModel):
    full_name: str=Field(min_length=2,max_length=140)
    date_of_birth: str=Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    email: EmailStr
    phone: str=""

class PatientOut(PatientCreate):
    model_config=ConfigDict(from_attributes=True)
    id:int

class AppointmentCreate(BaseModel):
    patient_name:str=Field(min_length=2,max_length=140)
    doctor_name:str=Field(min_length=2,max_length=140)
    department:str=Field(min_length=2,max_length=100)
    appointment_date:str=Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    appointment_time:str=Field(pattern=r"^\d{2}:\d{2}$")
    status:str="Scheduled"

class AppointmentOut(AppointmentCreate):
    model_config=ConfigDict(from_attributes=True)
    id:int
