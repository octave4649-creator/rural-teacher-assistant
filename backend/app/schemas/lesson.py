from pydantic import BaseModel, Field, field_validator
from typing import Optional, Dict, List
from enum import Enum


class LessonTypeEnum(str, Enum):
    NEW = "new"
    REVIEW = "review"
    PRACTICE = "practice"


class SubjectEnum(str, Enum):
    CHINESE = "语文"
    MATH = "数学"
    ENGLISH = "英语"
    PHYSICS = "物理"
    CHEMISTRY = "化学"
    BIOLOGY = "生物"
    HISTORY = "历史"
    GEOGRAPHY = "地理"
    POLITICS = "政治"
    SCIENCE = "科学"


class LessonPlanRequest(BaseModel):
    subject: str = Field(..., description="学科", min_length=1, max_length=50)
    grade: str = Field(..., description="年级", min_length=1, max_length=50)
    textbook: str = Field(default="人教版", description="教材版本", max_length=50)
    chapter: str = Field(default="", description="章节", max_length=100)
    lesson_name: str = Field(..., description="课时名称", min_length=1, max_length=100)
    lesson_type: str = Field(default="new", description="课时类型: new/review/practice")
    
    @field_validator('subject', 'grade', 'lesson_name')
    @classmethod
    def validate_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError('Field cannot be empty')
        return v.strip()

    class Config:
        json_schema_extra = {
            "example": {
                "subject": "语文",
                "grade": "小学五年级",
                "textbook": "人教版",
                "chapter": "第一单元",
                "lesson_name": "荷花",
                "lesson_type": "new"
            }
        }


class TeachingObjective(BaseModel):
    knowledge: str = Field(..., description="知识与技能目标", min_length=1)
    process: str = Field(..., description="过程与方法目标", min_length=1)
    attitude: str = Field(..., description="情感态度与价值观目标", min_length=1)


class LessonPlanResponse(BaseModel):
    id: str
    subject: str
    grade: str
    textbook: str
    chapter: str
    lesson_name: str
    lesson_type: str
    objectives: Dict[str, str]
    key_points: List[str]
    difficult_points: List[str]
    process: Dict[str, str]
    blackboard: str
    created_at: str

    class Config:
        from_attributes = True


class LessonSearchParams(BaseModel):
    page: int = Field(default=1, ge=1, description="页码")
    size: int = Field(default=10, ge=1, le=100, description="每页数量")
    keyword: Optional[str] = Field(default=None, description="搜索关键词")
    subject: Optional[str] = Field(default=None, description="学科筛选")
    grade: Optional[str] = Field(default=None, description="年级筛选")
    start_date: Optional[str] = Field(default=None, description="开始日期")
    end_date: Optional[str] = Field(default=None, description="结束日期")
