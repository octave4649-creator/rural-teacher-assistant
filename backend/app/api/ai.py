from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from app.services.ai_service import AIServiceFactory, get_ai_service, generate_with_ai

router = APIRouter(prefix="/api/ai", tags=["AI模型管理"])


class ChatRequest(BaseModel):
    message: str
    model: Optional[str] = None
    system_prompt: Optional[str] = ""
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = 2000


class ChatResponse(BaseModel):
    message: str
    model: str


class SetDefaultModelRequest(BaseModel):
    model: str


@router.get("/models")
async def list_models():
    return {
        "models": AIServiceFactory.list_models(),
        "default": AIServiceFactory._default_model
    }


@router.put("/models/default")
async def set_default_model(request: SetDefaultModelRequest):
    available_models = [m["id"] for m in AIServiceFactory.list_models()]
    if request.model not in available_models:
        raise HTTPException(status_code=400, detail="不支持的模型")
    AIServiceFactory.set_default(request.model)
    return {"message": f"默认模型已设置为 {request.model}"}


@router.post("/chat")
async def chat(request: ChatRequest):
    try:
        service = get_ai_service(request.model)
        response = await generate_with_ai(
            prompt=request.message,
            system_prompt=request.system_prompt,
            model=request.model,
            temperature=request.temperature,
            max_tokens=request.max_tokens
        )
        return {
            "message": response,
            "model": service.get_model_name()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI服务调用失败: {str(e)}")


@router.get("/health")
async def ai_health_check():
    return {"status": "ok", "available_models": AIServiceFactory.list_models()}
