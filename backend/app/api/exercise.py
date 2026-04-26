from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional
import uuid
import json
import re

from app.core.database import get_db
from app.models.exercise import Exercise
from app.schemas.exercise import (
    ExerciseGenerateRequest,
    ExerciseGenerateResponse,
    QuestionItem,
    ExerciseItem
)
from app.schemas.response import success_response, paginated_response

router = APIRouter(prefix="/api/exercise", tags=["习题管理"])


async def generate_exercises_ai(
    subject: str,
    grade: str,
    knowledge: str,
    count: int,
    difficulty: str,
    question_types: Optional[List[str]] = None
) -> dict:
    if question_types is None:
        question_types = ['choice']
    
    all_questions = []
    type_count = len(question_types)
    questions_per_type = max(1, count // type_count)
    
    type_configs = {
        'choice': {
            'name': '选择题',
            'format': '''每个题目包含：题目、4个选项(A/B/C/D)、正确答案、解析
返回格式示例：
{"question": "题目内容", "options": ["A. 选项1", "B. 选项2", "C. 选项3", "D. 选项4"], "answer": "A", "explanation": "解析内容"}'''
        },
        'fill': {
            'name': '填空题',
            'format': '''每个题目包含：题目、正确答案、解析
返回格式示例：
{"question": "题目内容", "answer": "正确答案", "explanation": "解析内容"}'''
        },
        'judge': {
            'name': '判断题',
            'format': '''每个题目包含：题目、正确答案(true/false)、解析
返回格式示例：
{"question": "题目内容", "answer": "true", "explanation": "解析内容"}'''
        },
        'subjective': {
            'name': '简答题',
            'format': '''每个题目包含：题目、参考答案、解析
返回格式示例：
{"question": "题目内容", "answer": "参考答案内容", "explanation": "解析内容"}'''
        }
    }
    
    for qtype in question_types:
        config = type_configs.get(qtype, type_configs['choice'])
        
        prompt = f"""你是一位专业的{subject}老师，请为{grade}学生生成{questions_per_type}道关于"{knowledge}"的{config['name']}。
要求：
1. 难度：{difficulty}
2. {config['format']}
3. 返回JSON格式的questions数组

返回格式：
{{
    "questions": [
        {{"question": "题目", "options": ["A. 选项1", ...], "answer": "答案", "explanation": "解析"}},
        ...
    ]
}}"""

        try:
            from app.services.ai_service import get_ai_service
            ai_service = get_ai_service()
            result = await ai_service.chat([
                {"role": "system", "content": f"你是一位专业的{subject}老师，擅长生成高质量练习题"},
                {"role": "user", "content": prompt}
            ])
            
            try:
                data = json.loads(result)
                if 'questions' in data and isinstance(data['questions'], list):
                    for q in data['questions']:
                        q['type'] = qtype
                    all_questions.extend(data['questions'])
            except json.JSONDecodeError:
                json_match = re.search(r'\{[\s\S]*\}', result)
                if json_match:
                    data = json.loads(json_match.group())
                    if 'questions' in data and isinstance(data['questions'], list):
                        for q in data['questions']:
                            q['type'] = qtype
                        all_questions.extend(data['questions'])
        except Exception as e:
            import traceback
            traceback.print_exc()
            print(f"生成{qtype}失败: {e}")
    
    if not all_questions:
        return {"questions": []}
    
    return {"questions": all_questions[:count]}


@router.post("/generate")
async def generate_exercises(
    request: ExerciseGenerateRequest,
    db: AsyncSession = Depends(get_db)
):
    ai_result = await generate_exercises_ai(
        subject=request.subject,
        grade=request.grade,
        knowledge=request.knowledge,
        count=request.count,
        difficulty=request.difficulty,
        question_types=request.question_types
    )

    exercise_id = str(uuid.uuid4())
    exercise = Exercise(
        id=exercise_id,
        subject=request.subject,
        grade=request.grade,
        knowledge=request.knowledge,
        difficulty=request.difficulty,
        question_type="multiple_choice",
        questions=ai_result.get("questions", []),
        question_count=len(ai_result.get("questions", []))
    )

    db.add(exercise)
    await db.commit()
    await db.refresh(exercise)

    result = {
        "id": exercise_id,
        "subject": request.subject,
        "grade": request.grade,
        "knowledge": request.knowledge,
        "difficulty": request.difficulty,
        "questions": ai_result.get("questions", []),
        "question_count": len(ai_result.get("questions", [])),
        "created_at": exercise.created_at.isoformat() if exercise.created_at else None
    }

    return success_response(result, "习题生成成功")


@router.get("/history")
async def get_exercise_history(
    page: int = 1,
    size: int = 10,
    keyword: str = None,
    subject: str = None,
    grade: str = None,
    start_date: str = None,
    end_date: str = None,
    db: AsyncSession = Depends(get_db)
):
    offset = (page - 1) * size

    from sqlalchemy import and_
    conditions = []
    
    if keyword:
        conditions.append(Exercise.knowledge.ilike(f"%{keyword}%"))
    if subject:
        conditions.append(Exercise.subject == subject)
    if grade:
        conditions.append(Exercise.grade == grade)
    if start_date:
        conditions.append(Exercise.created_at >= start_date)
    if end_date:
        conditions.append(Exercise.created_at <= end_date)
    
    where_clause = and_(*conditions) if conditions else True
    
    stmt = select(Exercise).where(where_clause).order_by(Exercise.created_at.desc()).offset(offset).limit(size)
    result = await db.execute(stmt)
    exercises = result.scalars().all()

    count_stmt = select(Exercise).where(where_clause)
    count_result = await db.execute(count_stmt)
    total = len(count_result.scalars().all())

    items = []
    for ex in exercises:
        items.append({
            "id": ex.id,
            "subject": ex.subject,
            "grade": ex.grade,
            "knowledge": ex.knowledge,
            "difficulty": ex.difficulty,
            "question_count": ex.question_count,
            "questions": ex.questions,
            "created_at": ex.created_at.isoformat() if ex.created_at else None
        })

    return paginated_response(items, total, page, size)


@router.get("/{exercise_id}")
async def get_exercise_detail(
    exercise_id: str,
    db: AsyncSession = Depends(get_db)
):
    stmt = select(Exercise).where(Exercise.id == exercise_id)
    result = await db.execute(stmt)
    exercise = result.scalar_one_or_none()

    if not exercise:
        raise HTTPException(status_code=404, detail="习题不存在")

    return success_response({
        "id": exercise.id,
        "subject": exercise.subject,
        "grade": exercise.grade,
        "knowledge": exercise.knowledge,
        "difficulty": exercise.difficulty,
        "questions": exercise.questions,
        "question_count": exercise.question_count,
        "created_at": exercise.created_at.isoformat() if exercise.created_at else None
    })


@router.delete("/{exercise_id}")
async def delete_exercise(
    exercise_id: str,
    db: AsyncSession = Depends(get_db)
):
    stmt = select(Exercise).where(Exercise.id == exercise_id)
    result = await db.execute(stmt)
    exercise = result.scalar_one_or_none()

    if not exercise:
        raise HTTPException(status_code=404, detail="习题不存在")

    await db.delete(exercise)
    await db.commit()

    return success_response(message="删除成功")


@router.get("/export/{exercise_id}")
async def export_exercise(
    exercise_id: str,
    format: str = "word",
    db: AsyncSession = Depends(get_db)
):
    stmt = select(Exercise).where(Exercise.id == exercise_id)
    result = await db.execute(stmt)
    exercise = result.scalar_one_or_none()

    if not exercise:
        raise HTTPException(status_code=404, detail="习题不存在")

    try:
        from docx import Document
        from docx.shared import Pt, Inches, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        import io

        doc = Document()
        
        title = doc.add_heading(f"{exercise.subject} - {exercise.knowledge}", 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER

        doc.add_paragraph(f"年级：{exercise.grade}  |  难度：{exercise.difficulty}  |  题数：{exercise.question_count}")

        questions = exercise.questions if isinstance(exercise.questions, list) else []
        
        for idx, q in enumerate(questions, 1):
            p = doc.add_paragraph()
            p.add_run(f"{idx}. ").bold = True
            p.add_run(q.get("question", ""))

            if q.get("options"):
                for opt in q.get("options", []):
                    doc.add_paragraph(f"   {opt}", style='List Bullet')

            if q.get("answer"):
                doc.add_paragraph(f"答案：{q.get('answer')}", style='Intense Quote')

            if q.get("explanation"):
                doc.add_paragraph(f"解析：{q.get('explanation')}")

            doc.add_paragraph()

        buffer = io.BytesIO()
        doc.save(buffer)
        buffer.seek(0)

        from fastapi.responses import StreamingResponse
        import urllib.parse
        
        filename = f"习题_{exercise.knowledge}.docx"
        encoded_filename = urllib.parse.quote(filename)
        
        return StreamingResponse(
            iter([buffer.getvalue()]),
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            headers={"Content-Disposition": f"attachment; filename={encoded_filename}; filename*=UTF-8''{encoded_filename}"}
        )
    except Exception as e:
        print(f"导出失败: {e}")
        raise HTTPException(status_code=500, detail=f"导出失败: {str(e)}")
