from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter(prefix="/api/settings", tags=["系统设置"])

CONFIG_FILE = "data/app_config.json"

def load_config() -> Dict:
    if os.path.exists(CONFIG_FILE):
        import json
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

def save_config(config: Dict):
    import json
    os.makedirs("data", exist_ok=True)
    with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
        json.dump(config, f, ensure_ascii=False, indent=2)


class AIConfigRequest(BaseModel):
    provider: str
    api_key: Optional[str] = None
    custom_url: Optional[str] = None


@router.get("/ai")
async def get_ai_config():
    config = load_config()
    ai_config = config.get("ai", {})
    return {
        "code": 0,
        "data": {
            "provider": ai_config.get("provider", "deepseek"),
            "has_key": bool(ai_config.get("api_key")),
            "custom_url": ai_config.get("custom_url", "")
        }
    }


@router.post("/ai")
async def save_ai_config(request: AIConfigRequest):
    config = load_config()
    
    if not config.get("ai"):
        config["ai"] = {}
    
    config["ai"]["provider"] = request.provider
    if request.api_key:
        config["ai"]["api_key"] = request.api_key
    if request.custom_url:
        config["ai"]["custom_url"] = request.custom_url
    
    save_config(config)
    
    return {
        "code": 0,
        "message": "AI 配置保存成功"
    }


@router.get("/app")
async def get_app_config():
    config = load_config()
    return {
        "code": 0,
        "data": config.get("app", {})
    }


@router.post("/app")
async def save_app_config(settings: dict):
    config = load_config()
    config["app"] = settings
    save_config(config)
    
    return {
        "code": 0,
        "message": "应用配置保存成功"
    }
