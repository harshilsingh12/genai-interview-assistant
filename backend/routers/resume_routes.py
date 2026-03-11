from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
import os
from datetime import datetime
from models import User, Resume, JobDescription, ScreeningResult
from schemas import ResumeResponse, ScreeningResultResponse, ScreeningRequest
from auth import get_current_user
from database import get_db
from agents.resume_screening_agent import ResumeScreeningAgent
from config import UPLOAD_DIR, MAX_FILE_SIZE

router = APIRouter(prefix="/resumes", tags=["resumes"])

# Initialize screening agent
screening_agent = ResumeScreeningAgent()

# Ensure upload directory exists
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload", response_model=ResumeResponse)
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only PDF files are allowed"
        )
    
    content = await file.read()
    
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File size exceeds maximum allowed size of {MAX_FILE_SIZE / 1024 / 1024}MB"
        )
    
    timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    filename = f"resume_{timestamp}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    with open(file_path, 'wb') as f:
        f.write(content)
    
    try:
        extracted_text = screening_agent.extract_text_from_pdf(file_path)
    except Exception as e:
        os.remove(file_path)
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error processing PDF: {str(e)}"
        )
    
    new_resume = Resume(
        user_id=1,
        file_path=file_path,
        extracted_text=extracted_text
    )
    
    db.add(new_resume)
    db.commit()
    db.refresh(new_resume)
    
    return new_resume


@router.post("/screen", response_model=ScreeningResultResponse)
def screen_resume(
    screening_request: ScreeningRequest,
    db: Session = Depends(get_db)
):
    resume = db.query(Resume).filter(
        Resume.id == screening_request.resume_id
    ).first()
    
    if not resume:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Resume not found"
        )
    
    job_description = db.query(JobDescription).filter(
        JobDescription.id == screening_request.jd_id
    ).first()
    
    if not job_description:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job description not found"
        )
    
    try:
        screening_result = screening_agent.screen_resume(
            resume_text=resume.extracted_text,
            jd_text=job_description.description,
            jd_required_skills=job_description.required_skills
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error during screening: {str(e)}"
        )
    
    new_screening = ScreeningResult(
        resume_id=screening_request.resume_id,
        jd_id=screening_request.jd_id,
        similarity_score=screening_result["similarity_score"],
        matched_skills=screening_result["matched_skills"],
        missing_skills=screening_result["missing_skills"],
        report=screening_result["report"],
        status=screening_result["status"]
    )
    
    db.add(new_screening)
    db.commit()
    db.refresh(new_screening)
    
    return new_screening


@router.get("/my-resumes", response_model=list[ResumeResponse])
def get_my_resumes(db: Session = Depends(get_db)):
    resumes = db.query(Resume).all()
    return resumes


@router.get("/screening-results/{resume_id}", response_model=list[ScreeningResultResponse])
def get_screening_results(
    resume_id: int,
    db: Session = Depends(get_db)
):
    results = db.query(ScreeningResult).filter(
        ScreeningResult.resume_id == resume_id
    ).all()
    
    return results
