from fastapi import APIRouter, UploadFile, File, Form, HTTPException, Depends
from fastapi.responses import JSONResponse
from typing import Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc

from app.core.database import get_db
from app.schemas.homework import (
    HomeworkCreate, HomeworkResponse, HomeworkGradeRequest,
    HomeworkListResponse
)
from app.schemas.response import success_response, paginated_response
from app.services import homework_service
from app.models.homework import Homework

router = APIRouter(prefix="/api/homework", tags=["作业管理"])


@router.post("/upload", response_model=HomeworkResponse)
async def upload_homework(
    subject: str = Form(...),
    grade: Optional[str] = Form(None),
    student_name: Optional[str] = Form(None),
    content: Optional[str] = Form(None),
    image: Optional[UploadFile] = File(None),
    db: AsyncSession = Depends(get_db)
):
    image_data = None
    if image:
        image_data = await image.read()
        import base64
        image_data = base64.b64encode(image_data).decode()
    
    homework_data = HomeworkCreate(
        subject=subject,
        grade=grade,
        student_name=student_name,
        content=content
    )
    
    homework = await homework_service.create_homework(db, homework_data, image_data)
    return homework


@router.get("/history")
async def get_homework_history(
    page: int = 1,
    size: int = 10,
    keyword: str = None,
    subject: str = None,
    start_date: str = None,
    end_date: str = None,
    db: AsyncSession = Depends(get_db)
):
    offset = (page - 1) * size
    
    from sqlalchemy import and_
    conditions = []
    
    if keyword:
        conditions.append(Homework.student_name.ilike(f"%{keyword}%"))
    if subject:
        conditions.append(Homework.subject == subject)
    if start_date:
        conditions.append(Homework.created_at >= start_date)
    if end_date:
        conditions.append(Homework.created_at <= end_date)
    
    query = select(Homework)
    if conditions:
        query = query.where(and_(*conditions))
    
    query = query.order_by(desc(Homework.created_at)).offset(offset).limit(size)
    result = await db.execute(query)
    homeworks = result.scalars().all()
    
    count_query = select(Homework)
    if conditions:
        count_query = count_query.where(and_(*conditions))
    total_result = await db.execute(count_query)
    total = len(total_result.scalars().all())
    
    items = []
    for hw in homeworks:
        items.append({
            "id": hw.id,
            "subject": hw.subject,
            "grade": hw.grade,
            "student_name": hw.student_name,
            "content": hw.content,
            "status": hw.status.value if hw.status else "pending",
            "score": hw.score,
            "feedback": hw.feedback,
            "created_at": hw.created_at.isoformat() if hw.created_at else None
        })
    
    return {
        "code": 0,
        "message": "获取成功",
        "data": {
            "items": items,
            "total": total,
            "page": page,
            "size": size
        }
    }


@router.get("/{homework_id}", response_model=HomeworkResponse)
async def get_homework(homework_id: str, db: AsyncSession = Depends(get_db)):
    homework = await homework_service.get_homework(db, homework_id)
    if not homework:
        raise HTTPException(status_code=404, detail="作业不存在")
    return homework


@router.get("/list", response_model=HomeworkListResponse)
async def list_homeworks(
    skip: int = 0,
    limit: int = 20,
    subject: Optional[str] = None,
    status: Optional[str] = None,
    db: AsyncSession = Depends(get_db)
):
    from app.models.homework import HomeworkStatus
    
    status_enum = None
    if status:
        try:
            status_enum = HomeworkStatus(status)
        except:
            pass
    
    total, items = await homework_service.list_homeworks(
        db, skip, limit, subject, status_enum
    )
    return {"total": total, "items": items}


@router.post("/grade", response_model=HomeworkResponse)
async def grade_homework(
    request: HomeworkGradeRequest,
    db: AsyncSession = Depends(get_db)
):
    homework = await homework_service.grade_homework(db, request)
    if not homework:
        raise HTTPException(status_code=404, detail="作业不存在")
    return homework


@router.delete("/{homework_id}")
async def delete_homework(homework_id: str, db: AsyncSession = Depends(get_db)):
    result = await homework_service.delete_homework(db, homework_id)
    return success_response(message="删除成功" if result else "删除失败")


@router.get("/export/{homework_id}")
async def export_homework(homework_id: str, db: AsyncSession = Depends(get_db)):
    try:
        homework = await homework_service.get_homework(db, homework_id)
        if not homework:
            raise HTTPException(status_code=404, detail="作业不存在")
        
        from docx import Document
        from docx.shared import Pt, Inches
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        import io
        
        doc = Document()
        title = doc.add_heading(f"{homework.subject} - 作业报告", 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        created_at_str = homework.created_at.strftime('%Y-%m-%d %H:%M:%S') if homework.created_at else '未知'
        
        doc.add_paragraph(f"班级：{homework.grade or '未指定'}  |  学生：{homework.student_name or '未知'}")
        doc.add_paragraph(f"上传时间：{created_at_str}")
        doc.add_paragraph(f"状态：{homework.status}")
        
        if homework.score:
            doc.add_paragraph(f"得分：{homework.score}/{homework.full_score or 100}")
        if homework.feedback:
            doc.add_paragraph(f"批改建议：{homework.feedback}")
        
        buffer = io.BytesIO()
        doc.save(buffer)
        buffer.seek(0)
        
        from fastapi.responses import StreamingResponse
        import urllib.parse
        
        filename = f"作业报告_{homework.student_name or '学生'}.docx"
        encoded_filename = urllib.parse.quote(filename)
        
        return StreamingResponse(
            iter([buffer.getvalue()]),
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            headers={"Content-Disposition": f"attachment; filename={encoded_filename}; filename*=UTF-8''{encoded_filename}"}
        )
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"导出失败: {str(e)}")
