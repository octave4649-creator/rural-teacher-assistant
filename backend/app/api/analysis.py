from fastapi import APIRouter, HTTPException, Query, Depends
from typing import Optional

from app.core.database import get_db
from app.schemas.analysis import (
    LearningRecordCreate, LearningRecordResponse,
    StudentProfileCreate, StudentProfileResponse,
    StudentAnalysis, ClassAnalysis, TrendAnalysis,
    AnalysisStats
)
from app.services import analysis_service

router = APIRouter(prefix="/api/analysis", tags=["学情分析"])


@router.post("/record", response_model=LearningRecordResponse)
async def create_learning_record(record: LearningRecordCreate, db=Depends(get_db)):
    return await analysis_service.create_learning_record(db, record)


@router.get("/student/{student_id}", response_model=StudentAnalysis)
async def get_student_analysis(student_id: str, db=Depends(get_db)):
    analysis = await analysis_service.get_student_analysis(db, student_id)
    if not analysis:
        raise HTTPException(status_code=404, detail="未找到该学生的学习记录")
    return analysis


@router.get("/class", response_model=ClassAnalysis)
async def get_class_analysis(
    subject: Optional[str] = None,
    grade: Optional[str] = None,
    db=Depends(get_db)
):
    return await analysis_service.get_class_analysis(db, subject, grade)


@router.get("/trend", response_model=TrendAnalysis)
async def get_trend_analysis(
    student_id: Optional[str] = None,
    days: int = Query(default=30, ge=7, le=90),
    db=Depends(get_db)
):
    return await analysis_service.get_trend_analysis(db, student_id, days)


@router.get("/stats", response_model=AnalysisStats)
async def get_analysis_stats(
    subject: Optional[str] = None,
    grade: Optional[str] = None,
    days: int = Query(default=30, ge=7, le=90),
    db=Depends(get_db)
):
    return await analysis_service.get_analysis_stats(db, subject, grade, days)
