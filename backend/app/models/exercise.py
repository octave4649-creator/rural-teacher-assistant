from sqlalchemy import Column, String, Integer, DateTime, Text, JSON, Index
from sqlalchemy.sql import func
import uuid
from app.core.database import Base


class Exercise(Base):
    __tablename__ = "exercises"
    __table_args__ = (
        Index('idx_exercise_subject_grade', 'subject', 'grade'),
        Index('idx_exercise_created_at', 'created_at'),
    )
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    subject = Column(String(50), nullable=False, index=True)
    grade = Column(String(50), nullable=False, index=True)
    knowledge = Column(String(200), nullable=False, index=True)
    difficulty = Column(String(20), default="medium")
    question_type = Column(String(50), default="multiple_choice")
    questions = Column(JSON, nullable=True)
    question_count = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now(), index=True)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
