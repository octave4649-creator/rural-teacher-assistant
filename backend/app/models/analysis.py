from sqlalchemy import Column, String, Integer, Float, DateTime, Text, JSON
from sqlalchemy.sql import func
import uuid
import enum
from app.core.database import Base


class LearningRecord(Base):
    __tablename__ = "learning_records"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    student_id = Column(String(36), nullable=True)
    student_name = Column(String(100), nullable=True)
    subject = Column(String(50), nullable=False)
    grade = Column(String(50), nullable=True)
    content_type = Column(String(20))  # lesson, exercise, homework
    content_id = Column(String(36))
    content_title = Column(String(200))
    score = Column(Float, nullable=True)
    full_score = Column(Float, default=100)
    time_spent = Column(Integer, default=0)  # seconds
    status = Column(String(20), default="completed")  # completed, in_progress, not_started
    extra_data = Column(JSON, nullable=True)
    created_at = Column(DateTime, server_default=func.now())


class StudentProfile(Base):
    __tablename__ = "student_profiles"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    student_id = Column(String(36), unique=True)
    student_name = Column(String(100), nullable=False)
    grade = Column(String(50))
    subjects = Column(JSON, nullable=True)  # list of subjects
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
