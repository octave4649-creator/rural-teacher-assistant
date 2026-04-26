from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response
import time
import json
import uuid
from typing import Optional, Dict, Any
from datetime import datetime
import traceback

from app.core.logger import access_logger, api_logger


class RequestContext:
    def __init__(self):
        self.request_id: Optional[str] = None
        self.user_id: Optional[str] = None
        self.start_time: float = 0
        self.method: str = ""
        self.path: str = ""
        self.query_params: Dict[str, Any] = {}
        self.headers: Dict[str, str] = {}
        self.body: Optional[str] = None


class LoggingMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, log_request_body: bool = False, log_response_body: bool = False):
        super().__init__(app)
        self.log_request_body = log_request_body
        self.log_response_body = log_response_body

    async def dispatch(self, request: Request, call_next):
        context = RequestContext()
        context.request_id = str(uuid.uuid4())[:8]
        context.start_time = time.time()
        context.method = request.method
        context.path = str(request.url.path)
        context.query_params = dict(request.query_params)
        context.headers = {k: v for k, v in request.headers.items()}

        if self.log_request_body and request.method in ["POST", "PUT", "PATCH"]:
            try:
                body = await request.body()
                if body:
                    context.body = body.decode('utf-8')[:1000]
            except Exception:
                pass

        access_logger.info(
            f"[{context.request_id}] {request.method} {request.url.path} - Started"
        )

        try:
            response = await call_next(request)

            process_time = time.time() - context.start_time

            log_data = {
                "request_id": context.request_id,
                "method": context.method,
                "path": context.path,
                "status_code": response.status_code,
                "process_time": round(process_time * 1000, 2),
                "client_ip": request.client.host if request.client else "unknown",
                "user_agent": context.headers.get("user-agent", "unknown")
            }

            if context.user_id:
                log_data["user_id"] = context.user_id

            if process_time > 1000:
                access_logger.warning(
                    f"[{context.request_id}] Slow request: {context.method} {context.path} "
                    f"took {process_time:.2f}ms"
                )

            access_logger.info(
                f"[{context.request_id}] {context.method} {context.path} - "
                f"Status: {response.status_code} - Time: {process_time*1000:.1f}ms"
            )

            response.headers["X-Request-ID"] = context.request_id
            response.headers["X-Process-Time"] = f"{process_time*1000:.1f}ms"

            return response

        except Exception as e:
            process_time = time.time() - context.start_time

            error_trace = traceback.format_exc()

            api_logger.error(
                f"[{context.request_id}] {context.method} {context.path} - "
                f"Error: {str(e)} - Time: {process_time*1000:.1f}ms\n"
                f"Traceback: {error_trace}"
            )

            raise


def log_api_call(
    endpoint: str,
    params: dict = None,
    result: any = None,
    error: str = None,
    user_id: str = None,
    duration_ms: float = None
):
    log_data = {
        "endpoint": endpoint,
        "timestamp": datetime.now().isoformat()
    }

    if user_id:
        log_data["user_id"] = user_id

    if params:
        log_data["params"] = params

    if duration_ms is not None:
        log_data["duration_ms"] = round(duration_ms, 2)

    if error:
        log_data["error"] = error
        api_logger.error(f"API Error: {json.dumps(log_data, ensure_ascii=False)}")
    else:
        log_data["status"] = "success"
        if result and isinstance(result, (str, int, float, bool)):
            log_data["result"] = result
        api_logger.info(f"API Call: {json.dumps(log_data, ensure_ascii=False)}")


def log_user_action(user_id: str, action: str, details: dict = None):
    log_data = {
        "user_id": user_id,
        "action": action,
        "timestamp": datetime.now().isoformat(),
        "details": details or {}
    }
    api_logger.info(f"User Action: {json.dumps(log_data, ensure_ascii=False)}")


def log_ai_request(model: str, prompt_length: int, duration_ms: float, success: bool):
    log_data = {
        "model": model,
        "prompt_length": prompt_length,
        "duration_ms": round(duration_ms, 2),
        "success": success,
        "timestamp": datetime.now().isoformat()
    }
    api_logger.info(f"AI Request: {json.dumps(log_data, ensure_ascii=False)}")
