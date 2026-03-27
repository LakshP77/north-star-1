from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class GenerateRequest(BaseModel):
    company: str
    role: str
    job_description: str
    master_resume: str


class GenerateResponse(BaseModel):
    match_score: int
    tailored_resume: str
    cover_letter: str
    application_answers: str


class JobCreate(BaseModel):
    company: str
    role: str
    job_description: str
    master_resume: str
    match_score: Optional[int] = None
    tailored_resume: Optional[str] = None
    cover_letter: Optional[str] = None
    application_answers: Optional[str] = None
    status: str = "not_applied"


class JobStatusUpdate(BaseModel):
    status: str


class JobResponse(BaseModel):
    id: int
    company: str
    role: str
    job_description: str
    master_resume: str
    match_score: Optional[int] = None
    tailored_resume: Optional[str] = None
    cover_letter: Optional[str] = None
    application_answers: Optional[str] = None
    status: str
    created_at: datetime

    class Config:
        from_attributes = True