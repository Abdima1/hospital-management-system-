# CarePoint — Hospital Management System

Educational hospital administration demo using fictional records only. Do not enter real patient information or use this for clinical decisions.

## Features
- Register and list patients.
- Delete a patient record.
- Schedule appointments.
- List appointments and mark scheduled appointments completed.
- FastAPI Swagger docs.

## Run backend locally (PowerShell)
```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
Open http://localhost:8000/docs.

Open `frontend/index.html` in a browser. The frontend expects the API at `http://localhost:8000`.

## PostgreSQL for containerization
Set `DATABASE_URL` to:
`postgresql+psycopg://hospital_user:change_me@database:5432/hospital_db`

The database hostname should match your Compose service name.

This project is a learning prototype, not a production healthcare system. It has no authentication, authorization, audit trail, encryption policy, or regulatory compliance controls.
