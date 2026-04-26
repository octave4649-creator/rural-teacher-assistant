from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.utils import get_openapi
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from app.core.config import settings
from app.core.database import init_db, close_db
from app.core.api_version import api_version_middleware
from app.middleware.exception import register_exception_handlers
from app.middleware.rate_limit import limiter
from app.middleware.logging import LoggingMiddleware
from app.api.lesson import router as lesson_router
from app.api.exercise import router as exercise_router
from app.api.ai import router as ai_router
from app.api.homework import router as homework_router
from app.api.export import router as export_router
from app.api.analysis import router as analysis_router
from app.api.auth import router as auth_router
from app.api.users import router as users_router
from app.api.websocket import router as websocket_router
from app.api.admin import router as admin_router
from app.api.review import router as review_router
from app.api.settings import router as settings_router
from app.api.student import router as student_router
from app.api.dashboard import router as dashboard_router

app = FastAPI(
    title="乡村教师教学助手 API",
    description="""## 功能概览

这是一个为乡村教师打造的AI教学助手系统，提供以下核心功能：

### 教案管理
- AI智能生成教案
- 教案历史记录
- 教案导出功能

### 习题系统
- AI生成练习题
- 多种题型支持
- 题目难度调节

### 作业批改
- 图片上传批改
- AI智能评分
- 详细反馈建议

### 学习分析
- 学生数据分析
- 成绩趋势追踪
- 可视化报表

### 用户系统
- 用户认证
- 角色权限管理
- 个人中心

---
**注意**: 部分功能需要API密钥支持，请配置相应的环境变量。""",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    terms_of_service="https://example.com/terms/",
    contact={
        "name": "技术支持",
        "email": "support@example.com"
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT"
    }
)

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title="乡村教师教学助手 API",
        version="1.0.0",
        description=app.description,
        routes=app.routes,
    )
    
    openapi_schema["info"]["x-logo"] = {
        "url": "https://example.com/logo.png"
    }
    
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

register_exception_handlers(app)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.get_cors_origins(),
    allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
    allow_methods=settings.CORS_ALLOW_METHODS,
    allow_headers=settings.CORS_ALLOW_HEADERS,
    expose_headers=settings.CORS_EXPOSE_HEADERS,
    max_age=settings.CORS_MAX_AGE,
)

app.add_middleware(GZipMiddleware, minimum_size=500)

app.add_middleware(api_version_middleware)

app.add_middleware(LoggingMiddleware)

app.include_router(lesson_router)
app.include_router(exercise_router)
app.include_router(ai_router)
app.include_router(homework_router)
app.include_router(export_router)
app.include_router(analysis_router)
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(admin_router)
app.include_router(websocket_router)
app.include_router(review_router)
app.include_router(settings_router)
app.include_router(student_router)
app.include_router(dashboard_router)

import os
os.makedirs("data/uploads", exist_ok=True)
os.makedirs("data/exports", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="data/uploads"), name="uploads")
app.mount("/exports", StaticFiles(directory="data/exports"), name="exports")


@app.on_event("startup")
async def startup_event():
    await init_db()
    
    from app.services.auth_service import get_user_by_username
    from app.schemas.auth import UserCreate
    from app.services.auth_service import create_user
    from app.core.database import get_db
    
    async for db in get_db():
        existing_admin = await get_user_by_username(db, "admin")
        if not existing_admin:
            admin_data = UserCreate(
                username="admin",
                email="admin@example.com",
                password="123456",
                full_name="系统管理员",
                role="admin"
            )
            await create_user(db, admin_data)
            print("管理员账号已创建: admin / 123456")
        break


@app.on_event("shutdown")
async def shutdown_event():
    await close_db()


@app.get("/")
async def root():
    return {
        "message": "欢迎使用乡村教师教学助手API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "version": "1.0.0"
    }


@app.get("/stats")
async def get_stats():
    import psutil
    import os
    
    process = psutil.Process(os.getpid())
    
    return {
        "status": "healthy",
        "memory_usage_mb": round(process.memory_info().rss / 1024 / 1024, 2),
        "cpu_percent": process.cpu_percent(),
        "system_memory_percent": psutil.virtual_memory().percent,
        "disk_usage_percent": psutil.disk_usage('/').percent
    }
