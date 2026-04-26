from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_
from typing import Optional, List
from datetime import datetime, timedelta

from app.core.database import get_db
from app.api.auth import get_current_user
from app.models.auth import User
from app.schemas.auth import UserResponse, UserUpdate, UserCreate

router = APIRouter(prefix="/api/admin", tags=["系统管理"])


async def get_admin_user(current_user: User = Depends(get_current_user)):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="需要管理员权限"
        )
    return current_user


@router.get("/users")
async def list_users(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    username: Optional[str] = None,
    email: Optional[str] = None,
    role: Optional[str] = None,
    is_active: Optional[bool] = None,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    query = select(User)
    
    filters = []
    if username:
        filters.append(User.username.like(f"%{username}%"))
    if email:
        filters.append(User.email.like(f"%{email}%"))
    if role:
        filters.append(User.role == role)
    if is_active is not None:
        filters.append(User.is_active == is_active)
    
    if filters:
        query = query.where(and_(*filters))
    
    count_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(count_query)
    total = total_result.scalar()
    
    query = query.offset((page - 1) * page_size).limit(page_size).order_by(User.created_at.desc())
    result = await db.execute(query)
    users = result.scalars().all()
    
    return {
        "code": 0,
        "message": "获取成功",
        "data": {
            "items": [UserResponse.model_validate(u) for u in users],
            "total": total,
            "page": page,
            "size": page_size
        }
    }


@router.get("/users/{user_id}")
async def get_user(
    user_id: str,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    return UserResponse.model_validate(user)


@router.post("/users")
async def create_user(
    user_data: UserCreate,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    from app.services import auth_service
    
    existing = await auth_service.get_user_by_username(db, user_data.username)
    if existing:
        raise HTTPException(status_code=400, detail="用户名已存在")
    
    user = await auth_service.create_user(db, user_data)
    return UserResponse.model_validate(user)


@router.put("/users/{user_id}")
async def update_user(
    user_id: str,
    user_data: UserUpdate,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    update_data = user_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(user, field, value)
    
    await db.commit()
    await db.refresh(user)
    
    return UserResponse.model_validate(user)


@router.delete("/users/{user_id}")
async def delete_user(
    user_id: str,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    if user_id == admin.id:
        raise HTTPException(status_code=400, detail="不能删除自己的账号")
    
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    await db.delete(user)
    await db.commit()
    
    return {"message": "用户删除成功"}


@router.post("/users/{user_id}/toggle-active")
async def toggle_user_active(
    user_id: str,
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()
    
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    if user_id == admin.id:
        raise HTTPException(status_code=400, detail="不能修改自己的状态")
    
    user.is_active = not user.is_active
    await db.commit()
    
    return {"message": f"用户已{'启用' if user.is_active else '禁用'}"}


@router.get("/stats")
async def get_system_stats(
    db: AsyncSession = Depends(get_db),
    admin: User = Depends(get_admin_user)
):
    total_users_result = await db.execute(select(func.count(User.id)))
    total_users = total_users_result.scalar()
    
    active_users_result = await db.execute(
        select(func.count(User.id)).where(User.is_active == True)
    )
    active_users = active_users_result.scalar()
    
    today = datetime.now().date()
    week_ago = today - timedelta(days=7)
    
    new_users_week_result = await db.execute(
        select(func.count(User.id)).where(User.created_at >= week_ago)
    )
    new_users_week = new_users_week_result.scalar()
    
    from app.models.lesson import LessonPlan
    from app.models.exercise import Exercise
    from app.models.homework import Homework
    
    total_lessons_result = await db.execute(select(func.count(LessonPlan.id)))
    total_lessons = total_lessons_result.scalar()
    
    total_exercises_result = await db.execute(select(func.count(Exercise.id)))
    total_exercises = total_exercises_result.scalar()
    
    total_homework_result = await db.execute(select(func.count(Homework.id)))
    total_homework = total_homework_result.scalar()
    
    return {
        "users": {
            "total": total_users or 0,
            "active": active_users or 0,
            "new_this_week": new_users_week or 0
        },
        "content": {
            "total_lessons": total_lessons or 0,
            "total_exercises": total_exercises or 0,
            "total_homework": total_homework or 0
        }
    }


@router.get("/roles")
async def list_roles(
    admin: User = Depends(get_admin_user)
):
    return {
        "roles": [
            {"value": "admin", "label": "管理员", "description": "系统管理员，拥有所有权限"},
            {"value": "teacher", "label": "教师", "description": "教师用户，可以创建教案和批改作业"},
            {"value": "student", "label": "学生", "description": "学生用户，可以查看和学习"},
            {"value": "guest", "label": "访客", "description": "访客，仅有查看权限"}
        ]
    }
