from fastapi import APIRouter, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional, List
import os
import uuid
from datetime import datetime

from app.services.export_service import ExportService
from app.services.import_export_service import (
    DataImportExport,
    LessonPlanImporter,
    ExerciseImporter,
    HomeworkImporter
)

router = APIRouter(prefix="/api/export", tags=["导出功能"])


class ExportLessonPlanRequest(BaseModel):
    lesson_data: dict
    format: str = "docx"
    watermark: Optional[str] = None
    encrypt: Optional[bool] = False
    password: Optional[str] = None


class ExportExercisesRequest(BaseModel):
    exercises: List[dict]
    subject: str
    grade: str
    format: str = "docx"


class ExportHomeworkRequest(BaseModel):
    homework_data: dict
    format: str = "docx"


def get_export_dir():
    export_dir = "data/exports"
    os.makedirs(export_dir, exist_ok=True)
    return export_dir


@router.post("/lesson")
async def export_lesson_plan(request: ExportLessonPlanRequest):
    try:
        export_dir = get_export_dir()
        
        if request.format == "pdf":
            file_name = f"lesson_plan_{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}.pdf"
            file_path = os.path.join(export_dir, file_name)
            
            ExportService.create_lesson_pdf(
                request.lesson_data, 
                file_path,
                watermark=request.watermark,
                password=request.password if request.encrypt else None
            )
        else:
            file_name = f"lesson_plan_{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}.docx"
            file_path = os.path.join(export_dir, file_name)
            
            ExportService.create_lesson_docx(request.lesson_data, file_path)
        
        return {
            "file_path": file_path,
            "file_name": file_name,
            "download_url": f"/exports/{file_name}",
            "format": request.format
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"导出失败: {str(e)}")


@router.post("/exercises")
async def export_exercises(request: ExportExercisesRequest):
    try:
        export_dir = get_export_dir()
        file_name = f"exercises_{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}.docx"
        file_path = os.path.join(export_dir, file_name)
        
        ExportService.create_exercise_docx(
            {"exercises": request.exercises, "subject": request.subject, "grade": request.grade}, 
            file_path
        )
        
        return {
            "file_path": file_path,
            "file_name": file_name,
            "download_url": f"/exports/{file_name}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"导出失败: {str(e)}")


@router.post("/homework")
async def export_homework(request: ExportHomeworkRequest):
    try:
        export_dir = get_export_dir()
        file_name = f"homework_report_{datetime.now().strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:6]}.docx"
        file_path = os.path.join(export_dir, file_name)
        
        ExportService.create_homework_report_docx(request.homework_data, file_path)
        
        return {
            "file_path": file_path,
            "file_name": file_name,
            "download_url": f"/exports/{file_name}"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"导出失败: {str(e)}")


@router.get("/download/{file_name}")
async def download_file(file_name: str):
    file_path = os.path.join(get_export_dir(), file_name)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="文件不存在")
    return FileResponse(file_path, filename=file_name)


class ExportSCORMRequest(BaseModel):
    lesson_data: dict
    title: str
    description: Optional[str] = ""


@router.post("/scorm")
async def export_scorm_package(request: ExportSCORMRequest):
    try:
        export_dir = get_export_dir()
        package_id = f"lesson_{uuid.uuid4().hex[:8]}"
        file_name = f"{package_id}.zip"
        file_path = os.path.join(export_dir, file_name)
        
        ExportService.create_scorm_package(
            request.lesson_data,
            package_id,
            request.title,
            request.description,
            export_dir
        )
        
        return {
            "file_path": file_path,
            "file_name": file_name,
            "download_url": f"/exports/{file_name}",
            "package_id": package_id
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"SCORM包生成失败: {str(e)}")


class ImportRequest(BaseModel):
    data: str
    format: str


@router.post("/import/lesson")
async def import_lesson_plans(request: ImportRequest):
    try:
        if request.format == "json":
            data = DataImportExport.import_from_json(request.data)
        elif request.format == "csv":
            data = DataImportExport.import_from_csv(request.data)
        else:
            raise HTTPException(status_code=400, detail="不支持的格式")
        
        validation = LessonPlanImporter.validate(data[0]) if data else {"valid": False, "errors": ["数据为空"]}
        
        if not validation["valid"]:
            return {"success": False, "errors": validation["errors"]}
        
        parsed_data = [LessonPlanImporter.parse(item) for item in data]
        
        return {
            "success": True,
            "message": f"成功导入 {len(parsed_data)} 条教案",
            "data": parsed_data[:10]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"导入失败: {str(e)}")


@router.post("/import/exercises")
async def import_exercises(request: ImportRequest):
    try:
        if request.format == "json":
            data = DataImportExport.import_from_json(request.data)
        elif request.format == "csv":
            data = DataImportExport.import_from_csv(request.data)
        else:
            raise HTTPException(status_code=400, detail="不支持的格式")
        
        validation = ExerciseImporter.validate(data[0]) if data else {"valid": False, "errors": ["数据为空"]}
        
        if not validation["valid"]:
            return {"success": False, "errors": validation["errors"]}
        
        parsed_data = [ExerciseImporter.parse(item) for item in data]
        
        return {
            "success": True,
            "message": f"成功导入 {len(parsed_data)} 条习题",
            "data": parsed_data[:10]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"导入失败: {str(e)}")


@router.post("/validate")
async def validate_import_data(request: ImportRequest):
    try:
        if request.format == "json":
            data = DataImportExport.import_from_json(request.data)
        elif request.format == "csv":
            data = DataImportExport.import_from_csv(request.data)
        else:
            raise HTTPException(status_code=400, detail="不支持的格式")
        
        return {
            "success": True,
            "total_rows": len(data),
            "sample": data[:3]
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"验证失败: {str(e)}")
