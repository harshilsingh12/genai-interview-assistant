from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime


# ============ AUTH SCHEMAS ============
class UserRegister(BaseModel):
    """Schema for user registration"""
    name: str
    email: EmailStr
    password: str
    role: str  # "interviewer" or "interviewee"


class UserLogin(BaseModel):
    """Schema for user login"""
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    """Schema for JWT token response"""
    access_token: str
    token_type: str
    user_id: int
    role: str


class UserResponse(BaseModel):
    """Schema for user response"""
    id: int
    name: str
    email: str
    role: str
    created_at: datetime

    class Config:
        from_attributes = True


# ============ JOB DESCRIPTION SCHEMAS ============
class JobDescriptionCreate(BaseModel):
    """Schema for creating job description"""
    title: str
    company: str
    description: str
    required_skills: List[str]


class JobDescriptionResponse(BaseModel):
    """Schema for job description response"""
    id: int
    title: str
    company: str
    description: str
    required_skills: List[str]
    created_at: datetime

    class Config:
        from_attributes = True


# ============ RESUME SCHEMAS ============
class ResumeResponse(BaseModel):
    """Schema for resume response"""
    id: int
    file_path: str
    created_at: datetime

    class Config:
        from_attributes = True


# ============ SCREENING RESULT SCHEMAS ============
class ScreeningResultResponse(BaseModel):
    """Schema for screening result response"""
    id: int
    similarity_score: float
    matched_skills: List[str]
    missing_skills: List[str]
    report: str
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class ScreeningRequest(BaseModel):
    """Schema for screening request"""
    resume_id: int
    jd_id: int
