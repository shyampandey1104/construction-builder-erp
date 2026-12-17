from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app import models
from app.database import Base, SessionLocal, engine, get_db
from app.routers import router
from app.seed import seed_initial_data


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_initial_data(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="BuildStack Construction, EPC & Real Estate Builder ERP API",
    description="Full-Stack Construction & Developer ERP — Sites, BOQ Estimation, Contractor RA Bills & Material GRN",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/health")
def health_check():
    return {"status": "ok", "service": "construction-builder-erp"}


@app.get("/api/dashboard")
def dashboard_summary(db: Session = Depends(get_db)):
    return {
        "service": "BuildStack Construction, EPC & Real Estate Builder ERP",
        "counts": {
            "projects": db.query(models.SiteProject).count(),
        "ra_bills": db.query(models.RaBill).count(),
        "materials": db.query(models.MaterialGrn).count(),
        "boq": db.query(models.BoqItem).count()
        },
    }
