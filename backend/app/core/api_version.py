from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Dict, Any, Optional
from functools import wraps
import time

API_VERSION = "v1"
API_VERSION_PREFIX = f"/api/{API_VERSION}"

def create_versioned_router(prefix: str, tags: list = None) -> APIRouter:
    versioned_prefix = f"{API_VERSION_PREFIX}{prefix}"
    return APIRouter(prefix=versioned_prefix, tags=tags or [prefix.strip("/").capitalize()])


class APIVersionController:
    def __init__(self):
        self.deprecated_endpoints: Dict[str, list] = {}
        self.sunset_dates: Dict[str, str] = {}
    
    def deprecate_endpoint(self, endpoint: str, sunset_date: str, replacement: Optional[str] = None):
        if endpoint not in self.deprecated_endpoints:
            self.deprecated_endpoints[endpoint] = []
        self.deprecated_endpoints[endpoint].append({
            "sunset_date": sunset_date,
            "replacement": replacement
        })
        self.sunset_dates[endpoint] = sunset_date
    
    def is_deprecated(self, endpoint: str) -> bool:
        return endpoint in self.deprecated_endpoints
    
    def get_deprecation_info(self, endpoint: str) -> Optional[Dict]:
        return self.deprecated_endpoints.get(endpoint)
    
    def add_deprecation_headers(self, response: JSONResponse, endpoint: str) -> JSONResponse:
        if self.is_deprecated(endpoint):
            info = self.get_deprecation_info(endpoint)
            if info:
                response.headers["Deprecation"] = f'"{info[0]["sunset_date"]}"'
                if info[0].get("replacement"):
                    response.headers["Link"] = f'<{info[0]["replacement"]}>; rel="replacement"'
        return response


api_version_controller = APIVersionController()


def deprecated(replacement: Optional[str] = None, sunset_date: Optional[str] = None):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            return await func(*args, **kwargs)
        
        if sunset_date:
            endpoint = func.__name__
            api_version_controller.deprecate_endpoint(endpoint, sunset_date, replacement)
        
        return wrapper
    return decorator


class APIResponse:
    @staticmethod
    def success(data: Any = None, message: str = "操作成功", meta: Optional[Dict] = None):
        response = {
            "code": 0,
            "message": message,
            "data": data
        }
        if meta:
            response["meta"] = meta
        return response
    
    @staticmethod
    def error(message: str, code: int = -1, details: Optional[Dict] = None):
        response = {
            "code": code,
            "message": message,
            "data": None
        }
        if details:
            response["details"] = details
        return response
    
    @staticmethod
    def paginated(data: list, page: int, page_size: int, total: int):
        return {
            "code": 0,
            "message": "操作成功",
            "data": data,
            "meta": {
                "page": page,
                "page_size": page_size,
                "total": total,
                "total_pages": (total + page_size - 1) // page_size
            }
        }


class APIVersionMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        
        response = await call_next(request)
        
        process_time = time.time() - start_time
        response.headers["X-Process-Time"] = str(process_time)
        response.headers["X-API-Version"] = API_VERSION
        
        return response


api_version_middleware = APIVersionMiddleware
