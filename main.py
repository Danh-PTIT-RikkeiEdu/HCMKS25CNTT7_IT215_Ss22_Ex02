from fastapi import FastAPI
from app.db.database import Base, engine
from app.routers import medical

Base.metadata.create_all(bind=engine)

app = FastAPI(title="MedCare E-Prescription Auth Service")

app.include_router(medical.router)


@app.get("/")
def root():
    return {"status": "ok"}
