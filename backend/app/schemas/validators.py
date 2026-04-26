from pydantic import BaseModel, Field, validator
from typing import Optional, List, Any
from datetime import datetime
from enum import Enum


class GradeLevel(str, Enum):
    GRADE_1 = "一年级"
    GRADE_2 = "二年级"
    GRADE_3 = "三年级"
    GRADE_4 = "四年级"
    GRADE_5 = "五年级"
    GRADE_6 = "六年级"
    GRADE_7 = "七年级"
    GRADE_8 = "八年级"
    GRADE_9 = "九年级"


class Subject(str, Enum):
    CHINESE = "语文"
    MATH = "数学"
    ENGLISH = "英语"
    PHYSICS = "物理"
    CHEMISTRY = "化学"
    BIOLOGY = "生物"
    HISTORY = "历史"
    GEOGRAPHY = "地理"
    POLITICS = "道德与法治"
    SCIENCE = "科学"


class LessonPlanCreateSchema(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, description="教案标题")
    subject: str = Field(..., min_length=1, max_length=50, description="学科")
    grade: str = Field(..., min_length=1, max_length=20, description="年级")
    chapter: Optional[str] = Field(None, max_length=100, description="章节")
    section: Optional[str] = Field(None, max_length=100, description="课时")
    
    @validator('title', 'subject', 'grade')
    def validate_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("字段不能为空")
        return v.strip()


class LessonPlanGenerateSchema(BaseModel):
    subject: str = Field(..., min_length=1, max_length=50, description="学科")
    grade: str = Field(..., min_length=1, max_length=20, description="年级")
    chapter: Optional[str] = Field(None, max_length=100, description="章节")
    teaching_duration: Optional[int] = Field(45, ge=10, le=180, description="教学时长(分钟)")
    student_level: Optional[str] = Field("一般", description="学生水平")
    include_video: Optional[bool] = Field(False, description="是否包含视频")
    
    @validator('subject', 'grade')
    def validate_required(cls, v):
        if not v or not v.strip():
            raise ValueError("学科和年级不能为空")
        return v.strip()


class ExerciseGenerateSchema(BaseModel):
    subject: str = Field(..., min_length=1, max_length=50, description="学科")
    grade: str = Field(..., min_length=1, max_length=20, description="年级")
    topic: str = Field(..., min_length=1, max_length=100, description="知识点")
    difficulty: str = Field(..., description="难度")
    count: int = Field(10, ge=1, le=50, description="题目数量")
    question_types: Optional[List[str]] = Field(None, description="题型")
    
    @validator('difficulty')
    def validate_difficulty(cls, v):
        allowed = ['简单', '中等', '困难']
        if v not in allowed:
            raise ValueError(f"难度必须是以下之一: {', '.join(allowed)}")
        return v
    
    @validator('question_types')
    def validate_question_types(cls, v):
        allowed = ['选择题', '填空题', '判断题', '简答题', '应用题']
        if v:
            for qt in v:
                if qt not in allowed:
                    raise ValueError(f"题型必须是以下之一: {', '.join(allowed)}")
        return v


class HomeworkCreateSchema(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, description="作业标题")
    subject: str = Field(..., min_length=1, max_length=50, description="学科")
    grade: str = Field(..., min_length=1, max_length=20, description="年级")
    description: Optional[str] = Field(None, max_length=1000, description="作业描述")
    due_date: Optional[datetime] = Field(None, description="截止日期")
    total_score: Optional[int] = Field(100, ge=0, le=200, description="总分")
    
    @validator('title')
    def validate_title(cls, v):
        if not v or not v.strip():
            raise ValueError("作业标题不能为空")
        return v.strip()


class HomeworkCorrectSchema(BaseModel):
    homework_id: str = Field(..., min_length=1, description="作业ID")
    student_id: Optional[str] = Field(None, description="学生ID")
    answers: Optional[dict] = Field(None, description="学生答案")
    
    @validator('homework_id')
    def validate_homework_id(cls, v):
        if not v or not v.strip():
            raise ValueError("作业ID不能为空")
        return v.strip()


class SearchFilterSchema(BaseModel):
    keyword: Optional[str] = Field(None, max_length=100, description="关键词")
    subject: Optional[str] = Field(None, max_length=50, description="学科")
    grade: Optional[str] = Field(None, max_length=20, description="年级")
    start_date: Optional[datetime] = Field(None, description="开始日期")
    end_date: Optional[datetime] = Field(None, description="结束日期")
    page: int = Field(1, ge=1, description="页码")
    page_size: int = Field(20, ge=1, le=100, description="每页数量")
    
    @validator('end_date')
    def validate_date_range(cls, end_date, values):
        start_date = values.get('start_date')
        if start_date and end_date and end_date < start_date:
            raise ValueError("结束日期不能早于开始日期")
        return end_date


class UserUpdateSchema(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    email: Optional[str] = Field(None)
    full_name: Optional[str] = Field(None, max_length=100)
    role: Optional[str] = Field(None)
    is_active: Optional[bool] = Field(None)
    
    @validator('username')
    def validate_username(cls, v):
        if v:
            if not v.replace('_', '').replace('-', '').isalnum():
                raise ValueError("用户名只能包含字母、数字、下划线和连字符")
        return v
    
    @validator('email')
    def validate_email(cls, v):
        if v:
            import re
            pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(pattern, v):
                raise ValueError("邮箱格式不正确")
        return v


class PaginationSchema(BaseModel):
    page: int = Field(1, ge=1, description="页码")
    page_size: int = Field(20, ge=1, le=100, description="每页数量")
    order_by: Optional[str] = Field(None, description="排序字段")
    order_desc: Optional[bool] = Field(False, description="是否降序")


class ExportSchema(BaseModel):
    format: str = Field(..., description="导出格式")
    ids: Optional[List[str]] = Field(None, description="要导出的记录ID")
    fields: Optional[List[str]] = Field(None, description="要导出的字段")
    
    @validator('format')
    def validate_format(cls, v):
        allowed = ['docx', 'pdf', 'json', 'csv', 'xlsx']
        if v.lower() not in allowed:
            raise ValueError(f"不支持的格式: {v}，支持的格式: {', '.join(allowed)}")
        return v.lower()
