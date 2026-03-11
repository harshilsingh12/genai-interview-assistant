from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from models import User, JobDescription
from schemas import JobDescriptionCreate, JobDescriptionResponse
from auth import get_current_user
from database import get_db

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.post("/create", response_model=JobDescriptionResponse)
def create_job(
    job_data: JobDescriptionCreate,
    db: Session = Depends(get_db)
):
    new_job = JobDescription(
        user_id=1,
        title=job_data.title,
        company=job_data.company,
        description=job_data.description,
        required_skills=job_data.required_skills
    )
    db.add(new_job)
    db.commit()
    db.refresh(new_job)
    return new_job


@router.get("/", response_model=list[JobDescriptionResponse])
def get_jobs(db: Session = Depends(get_db)):
    jobs = db.query(JobDescription).all()
    return jobs


@router.get("/{job_id}", response_model=JobDescriptionResponse)
def get_job(
    job_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific job description by ID
    
    Args:
        job_id: Job description ID
        db: Database session
        
    Returns:
        Job description details
    """
    job = db.query(JobDescription).filter(JobDescription.id == job_id).first()
    
    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job description not found"
        )
    
    return job
