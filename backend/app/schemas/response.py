from pydantic import BaseModel
from typing import Any, Optional, Generic, TypeVar
from enum import Enum

T = TypeVar('T')

class CodeEnum(int, Enum):
    SUCCESS = 0
    BAD_REQUEST = 400
    UNAUTHORIZED = 401
    FORBIDDEN = 403
    NOT_FOUND = 404
    SERVER_ERROR = 500

class ResponseModel(BaseModel, Generic[T]):
    code: int = CodeEnum.SUCCESS
    message: str = "操作成功"
    data: Optional[T] = None

    class Config:
        from_attributes = True

class PageResult(BaseModel, Generic[T]):
    items: list[T]
    total: int
    page: int
    size: int

    class Config:
        from_attributes = True

def success_response(data: Any = None, message: str = "操作成功") -> dict:
    return {
        "code": CodeEnum.SUCCESS,
        "message": message,
        "data": data
    }

def error_response(code: int = CodeEnum.SERVER_ERROR, message: str = "服务器错误") -> dict:
    return {
        "code": code,
        "message": message,
        "data": None
    }

def paginated_response(items: list, total: int, page: int, size: int) -> dict:
    return {
        "code": CodeEnum.SUCCESS,
        "message": "获取成功",
        "data": {
            "items": items,
            "total": total,
            "page": page,
            "size": size
        }
    }
