from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class HomeworkStatus(str, Enum):
    PENDING = "pending"
    GRADING = "grading"
    GRADED = "graded"
    FAILED = "failed"


class HomeworkBase(BaseModel):
    student_name: Optional[str] = None
    subject: str
    grade: Optional[str] = None
    content: Optional[str] = None


class HomeworkCreate(HomeworkBase):
    image_data: Optional[str] = None


class HomeworkUpdate(BaseModel):
    student_name: Optional[str] = None
    subject: Optional[str] = None
    grade: Optional[str] = None
    content: Optional[str] = None
    status: Optional[HomeworkStatus] = None
    score: Optional[int] = None
    feedback: Optional[str] = None
    corrections: Optional[str] = None
    teacher_notes: Optional[str] = None


class HomeworkResponse(HomeworkBase):
    id: str
    image_url: Optional[str] = None
    status: HomeworkStatus
    score: Optional[int] = None
    full_score: int = 100
    feedback: Optional[str] = None
    corrections: Optional[str] = None
    teacher_notes: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class HomeworkGradeRequest(BaseModel):
    homework_id: str
    full_score: int = 100
    grading_criteria: Optional[str] = None


class HomeworkListResponse(BaseModel):
    total: int
    items: List[HomeworkResponse]
