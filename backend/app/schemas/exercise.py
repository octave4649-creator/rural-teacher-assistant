from pydantic import BaseModel, Field, field_validator
from typing import List, Optional, Any
from datetime import datetime
from enum import Enum


class DifficultyEnum(str, Enum):
    EASY = "easy"
    MEDIUM = "medium"
    HARD = "hard"


class QuestionTypeEnum(str, Enum):
    SINGLE_CHOICE = "single_choice"
    MULTIPLE_CHOICE = "multiple_choice"
    TRUE_FALSE = "true_false"
    BLANK = "blank"
    ESSAY = "essay"


class ExerciseGenerateRequest(BaseModel):
    subject: str = Field(..., description="学科", min_length=1, max_length=50)
    grade: str = Field(..., description="年级", min_length=1, max_length=50)
    knowledge: str = Field(..., description="知识点", min_length=1, max_length=200)
    count: int = Field(default=5, ge=1, le=50, description="题目数量")
    difficulty: str = Field(default="medium", description="难度")
    question_types: Optional[List[str]] = Field(default=None, description="题目类型", alias="questionTypes")
    
    model_config = {
        "populate_by_name": True
    }
    
    @field_validator('difficulty')
    @classmethod
    def validate_difficulty(cls, v):
        valid = ['easy', 'medium', 'hard']
        if v not in valid:
            raise ValueError(f'difficulty must be one of {valid}')
        return v
    
    @field_validator('count')
    @classmethod
    def validate_count(cls, v):
        if v < 1 or v > 50:
            raise ValueError('count must be between 1 and 50')
        return v
    
    @field_validator('subject', 'grade', 'knowledge')
    @classmethod
    def validate_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError('Field cannot be empty')
        return v.strip()


class QuestionItem(BaseModel):
    question: str = Field(..., min_length=1)
    options: Optional[List[str]] = None
    answer: str = Field(..., min_length=1)
    explanation: Optional[str] = None


class ExerciseGenerateResponse(BaseModel):
    id: str
    subject: str
    grade: str
    knowledge: str
    difficulty: str
    questions: List[QuestionItem]
    question_count: int
    created_at: Optional[str] = None


class ExerciseItem(BaseModel):
    id: str
    subject: str
    grade: str
    knowledge: str
    difficulty: str
    question_count: int
    created_at: Optional[str] = None

    class Config:
        from_attributes = True


class ExerciseSearchParams(BaseModel):
    page: int = Field(default=1, ge=1, description="页码")
    size: int = Field(default=10, ge=1, le=100, description="每页数量")
    keyword: Optional[str] = Field(default=None, description="搜索关键词")
    subject: Optional[str] = Field(default=None, description="学科筛选")
    grade: Optional[str] = Field(default=None, description="年级筛选")
    start_date: Optional[str] = Field(default=None, description="开始日期")
    end_date: Optional[str] = Field(default=None, description="结束日期")
