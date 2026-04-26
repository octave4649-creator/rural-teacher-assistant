from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc, func
from app.models.homework import Homework, HomeworkStatus
from app.schemas.homework import HomeworkCreate, HomeworkGradeRequest
from app.services.ai_service import generate_with_ai
import base64
import os
import uuid


async def create_homework(db: AsyncSession, homework_data: HomeworkCreate, image_data: str = None):
    homework = Homework(
        id=str(uuid.uuid4()),
        student_name=homework_data.student_name,
        subject=homework_data.subject,
        grade=homework_data.grade,
        content=homework_data.content,
        status=HomeworkStatus.PENDING
    )
    
    if image_data:
        upload_dir = "data/uploads"
        os.makedirs(upload_dir, exist_ok=True)
        file_name = f"{homework.id}.jpg"
        file_path = os.path.join(upload_dir, file_name)
        
        image_bytes = base64.b64decode(image_data)
        with open(file_path, "wb") as f:
            f.write(image_bytes)
        homework.image_url = file_path
    
    db.add(homework)
    await db.commit()
    await db.refresh(homework)
    return homework


async def get_homework(db: AsyncSession, homework_id: str):
    result = await db.execute(select(Homework).where(Homework.id == homework_id))
    return result.scalar_one_or_none()


async def list_homeworks(
    db: AsyncSession, 
    skip: int = 0, 
    limit: int = 20,
    subject: str = None,
    status: HomeworkStatus = None
):
    query = select(Homework).order_by(desc(Homework.created_at))
    
    if subject:
        query = query.where(Homework.subject == subject)
    if status:
        query = query.where(Homework.status == status)
    
    count_query = select(func.count()).select_from(query.subquery())
    total_result = await db.execute(count_query)
    total = total_result.scalar()
    
    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    items = result.scalars().all()
    
    return total, items


async def grade_homework(db: AsyncSession, grade_request: HomeworkGradeRequest):
    homework = await get_homework(db, grade_request.homework_id)
    if not homework:
        return None
    
    homework.status = HomeworkStatus.GRADING
    await db.commit()
    
    system_prompt = """你是一位专业的学科教师，负责批改学生作业。请根据以下要求对作业进行批改：
1. 仔细阅读作业内容
2. 给出客观公正的评分
3. 提供详细的错误分析和改进建议
4. 用鼓励性的语言给出反馈

请以JSON格式返回批改结果：
{
    "score": 分数(0-100),
    "full_score": 满分,
    "corrections": "错误订正(如果有)",
    "feedback": "总体反馈",
    "strengths": "优点",
    "improvements": "需要改进的地方"
}"""

    prompt = f"""请批改以下作业：
学科: {homework.subject}
年级: {homework.grade or '未指定'}
作业内容: {homework.content or '无内容'}
满分: {grade_request.full_score}
评分标准: {grade_request.grading_criteria or '根据学科标准'}

请直接返回JSON，不要其他内容。"""

    try:
        result = await generate_with_ai(
            prompt=prompt,
            system_prompt=system_prompt
        )
        
        import json
        result_json = json.loads(result)
        
        homework.score = result_json.get("score", 0)
        homework.full_score = grade_request.full_score
        homework.corrections = result_json.get("corrections", "")
        homework.feedback = result_json.get("feedback", "")
        homework.status = HomeworkStatus.GRADED
        
        teacher_notes = f"""【优点】
{result_json.get('strengths', '')}

【需要改进的地方】
{result_json.get('improvements', '')}"""
        homework.teacher_notes = teacher_notes
        
    except Exception as e:
        homework.status = HomeworkStatus.FAILED
        homework.feedback = f"自动批改失败: {str(e)}"
    
    homework.updated_at = func.now()
    await db.commit()
    await db.refresh(homework)
    return homework


async def delete_homework(db: AsyncSession, homework_id: str):
    homework = await get_homework(db, homework_id)
    if homework:
        if homework.image_url and os.path.exists(homework.image_url):
            os.remove(homework.image_url)
        await db.delete(homework)
        await db.commit()
    return True
