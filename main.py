from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from sqlalchemy.orm import Session

from app.config import settings
from app.database import Base, engine, SessionLocal

from app.models import (
    User,
    Village,
    Shelter
)

from app.dependencies import hash_password

from app.routers import (
    auth,
    shelters,
    citizen,
    manager,
    control_room,
    scenarios
)

from app.services.audit import log

from datetime import datetime, timezone


ROOT = Path(__file__).resolve().parent.parent

FRONTEND = ROOT / "frontend"


def initialize_database():

    Base.metadata.create_all(bind=engine)

    db: Session = SessionLocal()

    try:

        # -----------------------------
        # DEMO USERS
        # -----------------------------

        if db.query(User).count() == 0:

            demo_users = [

                ("citizen", "citizen"),

                ("manager", "manager"),

                ("control", "control_room")

            ]

            for username, role in demo_users:

                user = User(

                    username=username,

                    password_hash=hash_password(
                        "Demo123!"
                    ),

                    role=role

                )

                db.add(user)

        # -----------------------------
        # SYNTHETIC VILLAGES
        # -----------------------------

        villages = [

            {
                "name": "Nandigram",
                "block": "Nandigram I",
                "lat": 21.70,
                "lon": 87.78,
                "population": 12000
            },

            {
                "name": "Contai",
                "block": "Contai I",
                "lat": 21.78,
                "lon": 87.75,
                "population": 9000
            },

            {
                "name": "Khejuri",
                "block": "Khejuri I",
                "lat": 21.86,
                "lon": 87.83,
                "population": 7000
            },

            {
                "name": "Ramnagar",
                "block": "Ramnagar I",
                "lat": 21.68,
                "lon": 87.55,
                "population": 6500
            }

        ]

        for item in villages:

            exists = db.query(Village).filter_by(
                name=item["name"]
            ).first()

            if not exists:

                db.add(Village(**item))

        # -----------------------------
        # SYNTHETIC SHELTERS
        # -----------------------------

        shelters = [

            {
                "name": "Nandigram Demo Cyclone Centre",
                "village": "Nandigram",
                "lat": 21.705,
                "lon": 87.785,
                "capacity": 500,
                "occupancy": 120,
                "wheelchair": True,
                "accessible_toilet": True,
                "medical": True,
                "child_friendly": True,
                "livestock": False,
                "family_space": True
            },

            {
                "name": "Contai Demo School Shelter",
                "village": "Contai",
                "lat": 21.79,
                "lon": 87.76,
                "capacity": 350,
                "occupancy": 210,
                "wheelchair": False,
                "accessible_toilet": True,
                "medical": True,
                "child_friendly": True,
                "livestock": False,
                "family_space": True
            },

            {
                "name": "Khejuri Demo Community Hall",
                "village": "Khejuri",
                "lat": 21.865,
                "lon": 87.84,
                "capacity": 250,
                "occupancy": None,
                "wheelchair": False,
                "accessible_toilet": False,
                "medical": True,
                "child_friendly": False,
                "livestock": True,
                "family_space": False
            },

            {
                "name": "Ramnagar Demo Relief Centre",
                "village": "Ramnagar",
                "lat": 21.69,
                "lon": 87.56,
                "capacity": 400,
                "occupancy": 390,
                "wheelchair": True,
                "accessible_toilet": True,
                "medical": False,
                "child_friendly": True,
                "livestock": True,
                "family_space": True
            }

        ]

        for item in shelters:

            exists = db.query(Shelter).filter_by(
                name=item["name"]
            ).first()

            if not exists:

                db.add(

                    Shelter(

                        **item,

                        occupancy_updated=(
                            datetime.now(timezone.utc)
                            if item["occupancy"] is not None
                            else None
                        ),

                        source_type="synthetic",

                        source_name=(
                            "ShelterMatch AI synthetic dataset"
                        ),

                        confidence=0.65,

                        verification_status="unverified",

                        status="open"

                    )

                )

        db.commit()

    except Exception:

        db.rollback()

        raise

    finally:

        db.close()


@asynccontextmanager
async def lifespan(app: FastAPI):

    initialize_database()

    yield


app = FastAPI(

    title=settings.app_name,

    version="1.0.0",

    description=(
        "Synthetic hackathon disaster decision-support "
        "prototype. Not an official emergency service."
    ),

    lifespan=lifespan

)


app.add_middleware(

    CORSMiddleware,

    allow_origins=settings.allowed_origins,

    allow_credentials=True,

    allow_methods=["GET", "POST", "PATCH"],

    allow_headers=["Authorization", "Content-Type"]

)


# -----------------------------
# API ROUTERS
# -----------------------------

app.include_router(auth.router)

app.include_router(shelters.router)

app.include_router(citizen.router)

app.include_router(manager.router)

app.include_router(control_room.router)

app.include_router(scenarios.router)


# -----------------------------
# FRONTEND STATIC FILES
# -----------------------------

app.mount(

    "/static",

    StaticFiles(directory=str(FRONTEND)),

    name="static"

)


@app.get("/")
def home():

    return FileResponse(
        FRONTEND / "index.html"
    )


@app.get("/manifest.json")
def manifest():

    return FileResponse(
        FRONTEND / "manifest.json",
        media_type="application/manifest+json"
    )


@app.get("/sw.js")
def service_worker():

    return FileResponse(

        FRONTEND / "sw.js",

        media_type="application/javascript",

        headers={
            "Service-Worker-Allowed": "/"
        }

    )


@app.get("/health")
def health():

    return {

        "status": "ok",

        "application": "ShelterMatch AI",

        "mode": "synthetic_demo",

        "official_emergency_service": False

    }


@app.get("/{page}.html")
def frontend_pages(page: str):

    allowed_pages = {

        "index",

        "login",

        "citizen",

        "manager",

        "control-room"

    }

    if page not in allowed_pages:

        raise HTTPException(
            status_code=404,
            detail="Page not found"
        )

    return FileResponse(
        FRONTEND / f"{page}.html"
    )