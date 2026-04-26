from sqlalchemy import Column, String, Integer, DateTime, Text, JSON, Index
from datetime import datetime
import uuid

from app.core.database import Base


class LessonPlan(Base):
    __tablename__ = "lesson_plans"
    __table_args__ = (
        Index('idx_lesson_subject_grade', 'subject', 'grade'),
        Index('idx_lesson_created_at', 'created_at'),
    )

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    subject = Column(String(50), nullable=False, index=True)
    grade = Column(String(50), nullable=False, index=True)
    textbook = Column(String(50))
    chapter = Column(String(100))
    lesson_name = Column(String(100), nullable=False, index=True)
    lesson_type = Column(String(20), default="new")

    objectives = Column(JSON, nullable=False)
    key_points = Column(JSON, nullable=False)
    difficult_points = Column(JSON, nullable=False)
    process = Column(JSON, nullable=False)
    blackboard = Column(Text)

    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<LessonPlan(id={self.id}, lesson_name={self.lesson_name}, subject={self.subject})>"
