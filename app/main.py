from fastapi import FastAPI

from app.db import Base, engine
from app.routes import generate, jobs

Base.metadata.create_all(bind=engine)

app = FastAPI(title="North Star API")

app.include_router(generate.router)
app.include_router(jobs.router)


@app.get("/")
def root():
    return {"message": "North Star backend is running"}