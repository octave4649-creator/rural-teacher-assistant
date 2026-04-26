from sqlalchemy import Column, String, Integer, Float, DateTime, Text, Enum as SQLEnum, Index
from sqlalchemy.sql import func
import uuid
import enum
from app.core.database import Base


class HomeworkStatus(str, enum.Enum):
    PENDING = "pending"
    GRADING = "grading"
    GRADED = "graded"
    FAILED = "failed"


class Homework(Base):
    __tablename__ = "homeworks"
    __table_args__ = (
        Index('idx_homework_subject_grade', 'subject', 'grade'),
        Index('idx_homework_status', 'status'),
        Index('idx_homework_created_at', 'created_at'),
    )
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    student_name = Column(String(100), nullable=True, index=True)
    subject = Column(String(50), nullable=False, index=True)
    grade = Column(String(50), nullable=True, index=True)
    image_url = Column(String(500), nullable=True)
    content = Column(Text, nullable=True)
    status = Column(SQLEnum(HomeworkStatus), default=HomeworkStatus.PENDING, index=True)
    score = Column(Integer, nullable=True)
    full_score = Column(Integer, default=100)
    feedback = Column(Text, nullable=True)
    corrections = Column(Text, nullable=True)
    teacher_notes = Column(Text, nullable=True)
    created_at = Column(DateTime, server_default=func.now(), index=True)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
