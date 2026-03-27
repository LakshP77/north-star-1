from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import JobApplication
from app.schemas import JobCreate, JobResponse, JobStatusUpdate

router = APIRouter(prefix="/jobs", tags=["jobs"])

ALLOWED_STATUSES = {"not_applied", "applied", "interview", "rejected", "offer"}


@router.post("", response_model=JobResponse)
def create_job(job: JobCreate, db: Session = Depends(get_db)):
    if job.status not in ALLOWED_STATUSES:
        raise HTTPException(status_code=400, detail="Invalid status")

    db_job = JobApplication(
        company=job.company,
        role=job.role,
        job_description=job.job_description,
        master_resume=job.master_resume,
        match_score=job.match_score,
        tailored_resume=job.tailored_resume,
        cover_letter=job.cover_letter,
        application_answers=job.application_answers,
        status=job.status,
    )

    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job


@router.get("", response_model=list[JobResponse])
def list_jobs(db: Session = Depends(get_db)):
    jobs = db.query(JobApplication).order_by(JobApplication.created_at.desc()).all()
    return jobs


@router.get("/{job_id}", response_model=JobResponse)
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = db.query(JobApplication).filter(JobApplication.id == job_id).first()

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return job


@router.patch("/{job_id}/status", response_model=JobResponse)
def update_job_status(job_id: int, payload: JobStatusUpdate, db: Session = Depends(get_db)):
    if payload.status not in ALLOWED_STATUSES:
        raise HTTPException(status_code=400, detail="Invalid status")

    job = db.query(JobApplication).filter(JobApplication.id == job_id).first()

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    job.status = payload.status
    db.commit()
    db.refresh(job)
    return job