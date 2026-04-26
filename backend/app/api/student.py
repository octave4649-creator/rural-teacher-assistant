from fastapi import APIRouter, HTTPException, Query, Depends
from typing import Optional, List
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, or_
from app.core.database import get_db
from app.models.analysis import StudentProfile
from app.schemas.response import success_response

router = APIRouter(prefix="/api/students", tags=["学生管理"])


class StudentCreate(BaseModel):
    student_name: str
    grade: Optional[str] = None
    subjects: Optional[List[str]] = None


class StudentResponse(BaseModel):
    id: str
    student_id: Optional[str] = None
    student_name: str
    grade: Optional[str] = None
    subjects: Optional[List[str]] = None
    created_at: str

    class Config:
        from_attributes = True


@router.get("/history")
async def get_students(
    page: int = Query(default=1, ge=1),
    size: int = Query(default=10, ge=1, le=100),
    keyword: Optional[str] = None,
    grade: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    query = select(StudentProfile)
    
    if keyword:
        query = query.where(StudentProfile.student_name.contains(keyword))
    if grade:
        query = query.where(StudentProfile.grade == grade)
    
    count_result = await db.execute(
        select(func.count()).select_from(query.subquery())
    )
    total = count_result.scalar()
    
    query = query.offset((page - 1) * size).limit(size).order_by(StudentProfile.created_at.desc())
    result = await db.execute(query)
    students = result.scalars().all()
    
    items = [
        {
            "id": s.id,
            "student_id": s.student_id,
            "student_name": s.student_name,
            "grade": s.grade,
            "subjects": s.subjects,
            "created_at": s.created_at.isoformat() if s.created_at else None
        }
        for s in students
    ]
    
    return {
        "code": 0,
        "message": "success",
        "data": {
            "items": items,
            "total": total,
            "page": page,
            "size": size
        }
    }


@router.post("")
async def create_student(
    student: StudentCreate,
    db: AsyncSession = Depends(get_db)
):
    import uuid
    new_student = StudentProfile(
        id=str(uuid.uuid4()),
        student_id=str(uuid.uuid4()),
        student_name=student.student_name,
        grade=student.grade,
        subjects=student.subjects
    )
    db.add(new_student)
    await db.commit()
    await db.refresh(new_student)
    
    return {
        "code": 0,
        "message": "添加成功",
        "data": {
            "id": new_student.id,
            "student_name": new_student.student_name
        }
    }


@router.get("/{student_id}")
async def get_student(
    student_id: str,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(StudentProfile).where(StudentProfile.id == student_id)
    )
    student = result.scalar_one_or_none()
    
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    return {
        "code": 0,
        "message": "success",
        "data": {
            "id": student.id,
            "student_id": student.student_id,
            "student_name": student.student_name,
            "grade": student.grade,
            "subjects": student.subjects,
            "created_at": student.created_at.isoformat() if student.created_at else None
        }
    }


@router.put("/{student_id}")
async def update_student(
    student_id: str,
    student: StudentCreate,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(StudentProfile).where(StudentProfile.id == student_id)
    )
    existing_student = result.scalar_one_or_none()
    
    if not existing_student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    existing_student.student_name = student.student_name
    existing_student.grade = student.grade
    existing_student.subjects = student.subjects
    
    await db.commit()
    await db.refresh(existing_student)
    
    return {
        "code": 0,
        "message": "更新成功",
        "data": None
    }


@router.delete("/{student_id}")
async def delete_student(
    student_id: str,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(StudentProfile).where(StudentProfile.id == student_id)
    )
    student = result.scalar_one_or_none()
    
    if not student:
        raise HTTPException(status_code=404, detail="学生不存在")
    
    await db.delete(student)
    await db.commit()
    
    return {
        "code": 0,
        "message": "删除成功",
        "data": None
    }
