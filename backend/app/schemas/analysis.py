from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class LearningRecordBase(BaseModel):
    student_id: Optional[str] = None
    student_name: Optional[str] = None
    subject: str
    grade: Optional[str] = None
    content_type: str
    content_id: Optional[str] = None
    content_title: Optional[str] = None
    score: Optional[float] = None
    full_score: float = 100
    time_spent: int = 0
    status: str = "completed"


class LearningRecordCreate(LearningRecordBase):
    pass


class LearningRecordResponse(LearningRecordBase):
    id: str
    extra_data: Optional[dict] = None
    created_at: datetime

    class Config:
        from_attributes = True


class StudentProfileBase(BaseModel):
    student_id: str
    student_name: str
    grade: Optional[str] = None
    subjects: Optional[List[str]] = None


class StudentProfileCreate(StudentProfileBase):
    pass


class StudentProfileResponse(StudentProfileBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class StudentAnalysis(BaseModel):
    student_id: str
    student_name: str
    total_records: int
    average_score: float
    subject_scores: dict
    recent_activities: List[dict]
    strengths: List[str]
    weaknesses: List[str]
    recommendations: List[str]


class ClassAnalysis(BaseModel):
    total_students: int
    total_records: int
    average_score: float
    subject_stats: List[dict]
    score_distribution: dict


class TrendAnalysis(BaseModel):
    date_range: str
    trend_data: List[dict]
    improvement_rate: float
    predictions: List[str]


class AnalysisStats(BaseModel):
    total_students: int
    total_homeworks: int
    total_lessons: int
    total_exercises: int
    average_score: float
    completion_rate: float
    recent_activities: List[dict]
    subject_distribution: List[dict]
    score_trend: List[dict]
