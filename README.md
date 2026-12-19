# ShelterMatch AI

AI-Assisted Disaster Shelter Recommendation
and Evacuation Decision-Support Platform.

Project: DIS02
Team Project
Region: Simulated Purba Medinipur, West Bengal

## 1. Project Overview

ShelterMatch AI is a software-only disaster management
hackathon prototype.

It supports:

- Citizen shelter recommendations
- Household requirement matching
- Shelter occupancy management
- Control room monitoring
- Capacity-aware assignment
- GIS visualization
- Coverage gap analysis
- Cyclone scenario simulation
- Offline application shell

All bundled shelter records are synthetic.

This application is not an official emergency service.

## 2. Technology Stack

Backend:
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- JWT

Frontend:
- HTML
- CSS
- JavaScript

GIS:
- Leaflet
- OpenStreetMap

Charts:
- Chart.js

Testing:
- Pytest

Optimization:
- Deterministic fallback

## 3. Requirements

- Python 3.11
- VS Code
- Internet connection for initial installation
- Modern web browser

## 4. Installation

Create a virtual environment:

py -3.11 -m venv .venv

Activate:

.\.venv\Scripts\Activate.ps1

Install packages:

python -m pip install --upgrade pip

pip install -r requirements.txt

Create environment file:

Copy-Item .env.example .env

## 5. Run

python run.py

Open:

http://127.0.0.1:8000

API documentation:

http://127.0.0.1:8000/docs

## 6. Demo Credentials

Citizen:
citizen / Demo123!

Manager:
manager / Demo123!

Control Room:
control / Demo123!

Change credentials and secret key
before any shared deployment.

## 7. Main API Endpoints

POST /api/auth/login

GET /api/auth/me

GET /api/shelters/

GET /api/shelters/{shelter_id}

POST /api/citizen/recommendations

POST /api/manager/shelters/{shelter_id}/occupancy

POST /api/manager/shelters/{shelter_id}/check-in

GET /api/control/overview

GET /api/control/coverage

POST /api/control/optimize

GET /api/control/audit

POST /api/scenarios/cyclone

GET /health

## 8. Database

SQLite database:

sheltermatch.db

Database tables:

- users
- villages
- shelters
- shelter_facilities
- occupancy_reports
- check_ins
- road_segments
- hazard_zones
- incidents
- evacuation_assignments
- recommendations
- audit_logs
- scenario_runs
- synchronization_queue

## 9. Testing

Run:

pytest -v

## 10. Limitations

- Bundled data is synthetic.
- Route safety is not certified.
- No official government integration.
- No real emergency communication.
- OR-Tools optimization is not yet integrated.
- Offline shell caching is implemented;
  robust offline synchronization is pending.
- No production security certification.
- No verified real-time road network.

## 11. Safety

Official evacuation instructions override
all application recommendations.

Do not use synthetic recommendations
for actual emergency decisions.

## 12. Future Scope

- PostgreSQL and PostGIS
- Government shelter datasets
- Official disaster alerts
- Real-time road routing
- OR-Tools optimization
- IndexedDB synchronization
- Mobile application
- LoRa and mesh networking research