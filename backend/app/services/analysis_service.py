from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, desc
from app.models.analysis import LearningRecord, StudentProfile
from app.schemas.analysis import LearningRecordCreate, StudentAnalysis, ClassAnalysis, TrendAnalysis, AnalysisStats
from datetime import datetime, timedelta
from typing import Optional


async def create_learning_record(db: AsyncSession, record_data: LearningRecordCreate):
    record = LearningRecord(**record_data.model_dump())
    db.add(record)
    await db.commit()
    await db.refresh(record)
    return record


async def get_student_analysis(db: AsyncSession, student_id: str) -> Optional[StudentAnalysis]:
    result = await db.execute(
        select(LearningRecord)
        .where(LearningRecord.student_id == student_id)
        .order_by(desc(LearningRecord.created_at))
    )
    records = result.scalars().all()
    
    if not records:
        return None
    
    total_records = len(records)
    scores_with_value = [r.score for r in records if r.score is not None]
    average_score = sum(scores_with_value) / len(scores_with_value) if scores_with_value else 0
    
    subject_scores = {}
    for record in records:
        if record.subject not in subject_scores:
            subject_scores[record.subject] = []
        if record.score is not None:
            subject_scores[record.subject].append(record.score)
    
    subject_averages = {}
    for subject, scores in subject_scores.items():
        subject_averages[subject] = sum(scores) / len(scores) if scores else 0
    
    recent_activities = [
        {
            "content_type": r.content_type,
            "content_title": r.content_title,
            "score": r.score,
            "created_at": r.created_at.isoformat() if r.created_at else None
        }
        for r in records[:10]
    ]
    
    strengths = [s for s, avg in subject_averages.items() if avg >= 80]
    weaknesses = [s for s, avg in subject_averages.items() if avg < 60]
    
    recommendations = []
    if weaknesses:
        recommendations.append(f"加强{', '.join(weaknesses)}的学习，建议每天练习30分钟")
    if average_score < 70:
        recommendations.append("建议复习基础知识，建立错题本")
    if average_score >= 85:
        recommendations.append("表现优秀，可以挑战更高难度的题目")
    
    profile_result = await db.execute(
        select(StudentProfile).where(StudentProfile.student_id == student_id)
    )
    profile = profile_result.scalar_one_or_none()
    student_name = profile.student_name if profile else student_id
    
    return StudentAnalysis(
        student_id=student_id,
        student_name=student_name,
        total_records=total_records,
        average_score=round(average_score, 2),
        subject_scores=subject_averages,
        recent_activities=recent_activities,
        strengths=strengths,
        weaknesses=weaknesses,
        recommendations=recommendations
    )


async def get_class_analysis(db: AsyncSession, subject: Optional[str] = None, grade: Optional[str] = None) -> ClassAnalysis:
    query = select(LearningRecord)
    if subject:
        query = query.where(LearningRecord.subject == subject)
    if grade:
        query = query.where(LearningRecord.grade == grade)
    
    result = await db.execute(query)
    records = result.scalars().all()
    
    if not records:
        return ClassAnalysis(
            total_students=0,
            total_records=0,
            average_score=0,
            subject_stats=[],
            score_distribution={}
        )
    
    student_ids = set(r.student_id for r in records if r.student_id)
    total_students = len(student_ids)
    
    scores = [r.score for r in records if r.score is not None]
    average_score = sum(scores) / len(scores) if scores else 0
    
    subject_stats_query = await db.execute(
        select(LearningRecord.subject, func.avg(LearningRecord.score), func.count(LearningRecord.id))
        .group_by(LearningRecord.subject)
    )
    subject_stats = [
        {
            "subject": row[0],
            "average_score": round(row[1], 2) if row[1] else 0,
            "record_count": row[2]
        }
        for row in subject_stats_query.all()
    ]
    
    score_ranges = {
        "0-60": 0,
        "60-70": 0,
        "70-80": 0,
        "80-90": 0,
        "90-100": 0
    }
    for score in scores:
        if score < 60:
            score_ranges["0-60"] += 1
        elif score < 70:
            score_ranges["60-70"] += 1
        elif score < 80:
            score_ranges["70-80"] += 1
        elif score < 90:
            score_ranges["80-90"] += 1
        else:
            score_ranges["90-100"] += 1
    
    return ClassAnalysis(
        total_students=total_students,
        total_records=len(records),
        average_score=round(average_score, 2),
        subject_stats=subject_stats,
        score_distribution=score_ranges
    )


async def get_trend_analysis(
    db: AsyncSession, 
    student_id: Optional[str] = None,
    days: int = 30
) -> TrendAnalysis:
    start_date = datetime.now() - timedelta(days=days)
    
    query = select(LearningRecord).where(LearningRecord.created_at >= start_date)
    if student_id:
        query = query.where(LearningRecord.student_id == student_id)
    
    result = await db.execute(query.order_by(LearningRecord.created_at))
    records = result.scalars().all()
    
    daily_scores = {}
    for record in records:
        if record.score is not None:
            date_key = record.created_at.strftime('%Y-%m-%d') if record.created_at else "unknown"
            if date_key not in daily_scores:
                daily_scores[date_key] = []
            daily_scores[date_key].append(record.score)
    
    trend_data = [
        {
            "date": date,
            "average_score": round(sum(scores) / len(scores), 2),
            "count": len(scores)
        }
        for date, scores in sorted(daily_scores.items())
    ]
    
    if len(trend_data) >= 2:
        first_half = sum(d['average_score'] for d in trend_data[:len(trend_data)//2]) / (len(trend_data)//2)
        second_half = sum(d['average_score'] for d in trend_data[len(trend_data)//2:]) / (len(trend_data) - len(trend_data)//2)
        improvement_rate = ((second_half - first_half) / first_half * 100) if first_half > 0 else 0
    else:
        improvement_rate = 0
    
    predictions = []
    if improvement_rate > 10:
        predictions.append("学习状态良好，成绩呈上升趋势")
    elif improvement_rate < -10:
        predictions.append("需要关注学习成绩下滑，建议加强辅导")
    else:
        predictions.append("学习状态稳定，建议保持现有学习节奏")
    
    return TrendAnalysis(
        date_range=f"最近{days}天",
        trend_data=trend_data,
        improvement_rate=round(improvement_rate, 2),
        predictions=predictions
    )


async def get_analysis_stats(
    db: AsyncSession,
    subject: Optional[str] = None,
    grade: Optional[str] = None,
    days: int = 30
) -> AnalysisStats:
    from app.models.homework import Homework
    from app.models.lesson import LessonPlan
    from app.models.exercise import Exercise
    from app.models.analysis import LearningRecord
    
    start_date = datetime.now() - timedelta(days=days)
    
    homework_result = await db.execute(
        select(Homework).where(Homework.created_at >= start_date)
    )
    homeworks = homework_result.scalars().all()
    
    lesson_result = await db.execute(
        select(LessonPlan).where(LessonPlan.created_at >= start_date)
    )
    lessons = lesson_result.scalars().all()
    
    exercise_result = await db.execute(
        select(Exercise).where(Exercise.created_at >= start_date)
    )
    exercises = exercise_result.scalars().all()
    
    total_students = len(set([h.student_name for h in homeworks if h.student_name]))
    total_homeworks = len(homeworks)
    total_lessons = len(lessons)
    total_exercises = len(exercises)
    
    scores = [h.score for h in homeworks if h.score is not None]
    average_score = sum(scores) / len(scores) if scores else 0
    
    completed_homeworks = len([h for h in homeworks if h.status == 'graded'])
    completion_rate = (completed_homeworks / total_homeworks * 100) if total_homeworks > 0 else 0
    
    subject_counts = {}
    for h in homeworks:
        if h.subject:
            subject_counts[h.subject] = subject_counts.get(h.subject, 0) + 1
    subject_distribution = [
        {"name": subject, "value": count}
        for subject, count in sorted(subject_counts.items(), key=lambda x: x[1], reverse=True)
    ]
    
    daily_scores = {}
    for h in homeworks:
        if h.score is not None and h.created_at:
            date_key = h.created_at.strftime('%Y-%m-%d')
            if date_key not in daily_scores:
                daily_scores[date_key] = []
            daily_scores[date_key].append(h.score)
    
    score_trend = [
        {
            "date": date,
            "score": round(sum(scores) / len(scores), 2)
        }
        for date, scores in sorted(daily_scores.items())
    ]
    
    recent_activities = []
    for h in homeworks[:5]:
        recent_activities.append({
            "type": "homework",
            "title": f"{h.subject}作业",
            "student": h.student_name or "未知",
            "score": h.score,
            "created_at": h.created_at.isoformat() if h.created_at else None
        })
    for l in lessons[:3]:
        recent_activities.append({
            "type": "lesson",
            "title": l.title or "教案",
            "created_at": l.created_at.isoformat() if l.created_at else None
        })
    for e in exercises[:2]:
        recent_activities.append({
            "type": "exercise",
            "title": e.knowledge or "习题",
            "created_at": e.created_at.isoformat() if e.created_at else None
        })
    
    recent_activities.sort(key=lambda x: x.get('created_at', ''), reverse=True)
    recent_activities = recent_activities[:10]
    
    return AnalysisStats(
        total_students=total_students,
        total_homeworks=total_homeworks,
        total_lessons=total_lessons,
        total_exercises=total_exercises,
        average_score=round(average_score, 2),
        completion_rate=round(completion_rate, 2),
        recent_activities=recent_activities,
        subject_distribution=subject_distribution,
        score_trend=score_trend
    )
