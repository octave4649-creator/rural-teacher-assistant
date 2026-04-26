from typing import List, Dict, Any, Optional
import json
import csv
from io import StringIO
from datetime import datetime


class DataImportExport:
    @staticmethod
    def export_to_json(data: List[Dict[str, Any]], filename: str = None) -> str:
        if not filename:
            filename = f"export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        return json.dumps(data, ensure_ascii=False, indent=2, default=str)
    
    @staticmethod
    def export_to_csv(data: List[Dict[str, Any]], filename: str = None) -> str:
        if not data:
            return ""
        
        if not filename:
            filename = f"export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        output = StringIO()
        fieldnames = list(data[0].keys())
        writer = csv.DictWriter(output, fieldnames=fieldnames)
        
        writer.writeheader()
        for row in data:
            sanitized_row = {k: str(v) if v is not None else '' for k, v in row.items()}
            writer.writerow(sanitized_row)
        
        return output.getvalue()
    
    @staticmethod
    def import_from_json(json_str: str) -> List[Dict[str, Any]]:
        try:
            data = json.loads(json_str)
            if isinstance(data, list):
                return data
            elif isinstance(data, dict):
                return [data]
            else:
                raise ValueError("Invalid JSON format: expected array or object")
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON: {str(e)}")
    
    @staticmethod
    def import_from_csv(csv_str: str) -> List[Dict[str, Any]]:
        try:
            input_stream = StringIO(csv_str)
            reader = csv.DictReader(input_stream)
            return list(reader)
        except Exception as e:
            raise ValueError(f"Invalid CSV: {str(e)}")
    
    @staticmethod
    def validate_import_data(data: List[Dict[str, Any]], required_fields: List[str]) -> Dict[str, Any]:
        if not data:
            return {"valid": False, "errors": ["数据不能为空"]}
        
        errors = []
        
        for idx, item in enumerate(data):
            missing_fields = [field for field in required_fields if field not in item or not item[field]]
            if missing_fields:
                errors.append(f"第{idx + 1}行缺少必填字段: {', '.join(missing_fields)}")
        
        return {
            "valid": len(errors) == 0,
            "errors": errors,
            "total_rows": len(data)
        }


class LessonPlanImporter:
    @staticmethod
    def validate(data: Dict[str, Any]) -> Dict[str, Any]:
        required_fields = ['title', 'subject', 'grade']
        return DataImportExport.validate_import_data([data], required_fields)
    
    @staticmethod
    def parse(data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "title": data.get("title", ""),
            "subject": data.get("subject", ""),
            "grade": data.get("grade", ""),
            "chapter": data.get("chapter", ""),
            "section": data.get("section", ""),
            "teaching_objectives": data.get("teaching_objectives", ""),
            "teaching重点": data.get("teaching重点", ""),
            "teaching难点": data.get("teaching难点", ""),
            "teaching_methods": data.get("teaching_methods", ""),
            "teaching过程": data.get("teaching过程", ""),
            "homework": data.get("homework", ""),
            "reflection": data.get("reflection", "")
        }


class ExerciseImporter:
    @staticmethod
    def validate(data: Dict[str, Any]) -> Dict[str, Any]:
        required_fields = ['question', 'answer', 'type']
        return DataImportExport.validate_import_data([data], required_fields)
    
    @staticmethod
    def parse(data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "question": data.get("question", ""),
            "answer": data.get("answer", ""),
            "type": data.get("type", "选择题"),
            "options": data.get("options", []),
            "explanation": data.get("explanation", ""),
            "difficulty": data.get("difficulty", "中等"),
            "知识点": data.get("知识点", ""),
            "subject": data.get("subject", ""),
            "grade": data.get("grade", "")
        }


class HomeworkImporter:
    @staticmethod
    def validate(data: Dict[str, Any]) -> Dict[str, Any]:
        required_fields = ['title', 'description']
        return DataImportExport.validate_import_data([data], required_fields)
    
    @staticmethod
    def parse(data: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "title": data.get("title", ""),
            "description": data.get("description", ""),
            "subject": data.get("subject", ""),
            "grade": data.get("grade", ""),
            "due_date": data.get("due_date", ""),
            "total_score": data.get("total_score", 100),
            "questions": data.get("questions", [])
        }
