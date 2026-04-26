from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from datetime import datetime, timedelta
from typing import Optional

from app.core.database import get_db
from app.api.auth import get_current_user
from app.models.auth import User

router = APIRouter(prefix="/api/dashboard", tags=["仪表盘"])


@router.get("/stats")
async def get_dashboard_stats(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    from app.models.lesson import LessonPlan
    from app.models.exercise import Exercise
    from app.models.homework import Homework

    today = datetime.now().date()
    week_ago = today - timedelta(days=7)
    month_ago = today - timedelta(days=30)

    total_lessons_result = await db.execute(
        select(func.count(LessonPlan.id)).where(LessonPlan.user_id == current_user.id)
    )
    total_lessons = total_lessons_result.scalar() or 0

    lessons_this_week_result = await db.execute(
        select(func.count(LessonPlan.id)).where(
            LessonPlan.user_id == current_user.id,
            LessonPlan.created_at >= week_ago
        )
    )
    lessons_this_week = lessons_this_week_result.scalar() or 0

    total_exercises_result = await db.execute(
        select(func.count(Exercise.id)).where(Exercise.user_id == current_user.id)
    )
    total_exercises = total_exercises_result.scalar() or 0

    exercises_this_week_result = await db.execute(
        select(func.count(Exercise.id)).where(
            Exercise.user_id == current_user.id,
            Exercise.created_at >= week_ago
        )
    )
    exercises_this_week = exercises_this_week_result.scalar() or 0

    total_homework_result = await db.execute(
        select(func.count(Homework.id)).where(Homework.user_id == current_user.id)
    )
    total_homework = total_homework_result.scalar() or 0

    homework_this_week_result = await db.execute(
        select(func.count(Homework.id)).where(
            Homework.user_id == current_user.id,
            Homework.created_at >= week_ago
        )
    )
    homework_this_week = homework_this_week_result.scalar() or 0

    lessons_last_week_result = await db.execute(
        select(func.count(LessonPlan.id)).where(
            LessonPlan.user_id == current_user.id,
            LessonPlan.created_at >= week_ago + timedelta(days=7),
            LessonPlan.created_at < week_ago
        )
    )
    lessons_last_week = lessons_last_week_result.scalar() or 0

    lessons_trend = 0
    if lessons_last_week > 0:
        lessons_trend = round(((lessons_this_week - lessons_last_week) / lessons_last_week) * 100)

    exercises_last_week_result = await db.execute(
        select(func.count(Exercise.id)).where(
            Exercise.user_id == current_user.id,
            Exercise.created_at >= week_ago + timedelta(days=7),
            Exercise.created_at < week_ago
        )
    )
    exercises_last_week = exercises_last_week_result.scalar() or 0

    exercises_trend = 0
    if exercises_last_week > 0:
        exercises_trend = round(((exercises_this_week - exercises_last_week) / exercises_last_week) * 100)

    homework_last_week_result = await db.execute(
        select(func.count(Homework.id)).where(
            Homework.user_id == current_user.id,
            Homework.created_at >= week_ago + timedelta(days=7),
            Homework.created_at < week_ago
        )
    )
    homework_last_week = homework_last_week_result.scalar() or 0

    homework_trend = 0
    if homework_last_week > 0:
        homework_trend = round(((homework_this_week - homework_last_week) / homework_last_week) * 100)

    return {
        "code": 0,
        "message": "success",
        "data": {
            "stats": {
                "lessons": {
                    "total": total_lessons,
                    "this_week": lessons_this_week,
                    "trend": lessons_trend
                },
                "exercises": {
                    "total": total_exercises,
                    "this_week": exercises_this_week,
                    "trend": exercises_trend
                },
                "homework": {
                    "total": total_homework,
                    "this_week": homework_this_week,
                    "trend": homework_trend
                },
                "users": {
                    "active": 1,
                    "trend": 0
                }
            }
        }
    }


@router.get("/activities")
async def get_recent_activities(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
    limit: int = 10
):
    from app.models.lesson import LessonPlan
    from app.models.exercise import Exercise
    from app.models.homework import Homework

    lessons_query = (
        select(LessonPlan.id, LessonPlan.title, LessonPlan.created_at)
        .where(LessonPlan.user_id == current_user.id)
        .order_by(LessonPlan.created_at.desc())
        .limit(limit)
    )
    lessons_result = await db.execute(lessons_query)
    lessons = lessons_result.all()

    exercises_query = (
        select(Exercise.id, Exercise.title, Exercise.created_at)
        .where(Exercise.user_id == current_user.id)
        .order_by(Exercise.created_at.desc())
        .limit(limit)
    )
    exercises_result = await db.execute(exercises_query)
    exercises = exercises_result.all()

    homework_query = (
        select(Homework.id, Homework.title, Homework.created_at)
        .where(Homework.user_id == current_user.id)
        .order_by(Homework.created_at.desc())
        .limit(limit)
    )
    homework_result = await db.execute(homework_query)
    homeworks = homework_result.all()

    activities = []

    for lesson in lessons:
        activities.append({
            "id": lesson[0],
            "type": "lesson",
            "title": f"创建教案《{lesson[1]}》" if lesson[1] else "创建教案",
            "time": lesson[2],
            "timestamp": lesson[2].timestamp() if lesson[2] else 0
        })

    for exercise in exercises:
        activities.append({
            "id": exercise[0],
            "type": "exercise",
            "title": f"生成练习题《{exercise[1]}》" if exercise[1] else "生成练习题",
            "time": exercise[2],
            "timestamp": exercise[2].timestamp() if exercise[2] else 0
        })

    for hw in homeworks:
        activities.append({
            "id": hw[0],
            "type": "homework",
            "title": f"批改作业《{hw[1]}》" if hw[1] else "批改作业",
            "time": hw[2],
            "timestamp": hw[2].timestamp() if hw[2] else 0
        })

    activities.sort(key=lambda x: x["timestamp"], reverse=True)
    activities = activities[:limit]

    for activity in activities:
        if activity["time"]:
            diff = datetime.now() - activity["time"]
            if diff.days > 0:
                activity["time_str"] = f"{diff.days}天前"
            elif diff.seconds >= 3600:
                activity["time_str"] = f"{diff.seconds // 3600}小时前"
            elif diff.seconds >= 60:
                activity["time_str"] = f"{diff.seconds // 60}分钟前"
            else:
                activity["time_str"] = "刚刚"
        else:
            activity["time_str"] = "未知"
        del activity["timestamp"]

    return {
        "code": 0,
        "message": "success",
        "data": {
            "activities": activities
        }
    }
