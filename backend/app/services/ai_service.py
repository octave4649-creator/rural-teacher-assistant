from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
import httpx
from app.core.config import settings


class BaseAIService(ABC):
    @abstractmethod
    async def chat(self, messages: list, **kwargs) -> str:
        pass
    
    @abstractmethod
    def get_model_name(self) -> str:
        pass


class DeepSeekService(BaseAIService):
    def __init__(self, api_key: str, base_url: str = "https://api.deepseek.com"):
        self.api_key = api_key
        self.base_url = base_url
        self.model = "deepseek-chat"
    
    async def chat(self, messages: list, **kwargs) -> str:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                f"{self.base_url}/v1/chat/completions",
                headers={"Authorization": f"Bearer {self.api_key}"},
                json={
                    "model": kwargs.get("model", self.model),
                    "messages": messages,
                    "temperature": kwargs.get("temperature", 0.7),
                    "max_tokens": kwargs.get("max_tokens", 1000)
                }
            )
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
    
    async def chat_stream(self, messages: list, **kwargs):
        async with httpx.AsyncClient(timeout=60.0) as client:
            async with client.stream(
                "POST",
                f"{self.base_url}/v1/chat/completions",
                headers={"Authorization": f"Bearer {self.api_key}"},
                json={
                    "model": kwargs.get("model", self.model),
                    "messages": messages,
                    "temperature": kwargs.get("temperature", 0.7),
                    "max_tokens": kwargs.get("max_tokens", 1000),
                    "stream": True
                }
            ) as response:
                async for line in response.aiter_lines():
                    if line.startswith("data: "):
                        data = line[6:]
                        if data == "[DONE]":
                            break
                        import json
                        try:
                            chunk = json.loads(data)
                            if "choices" in chunk and len(chunk["choices"]) > 0:
                                delta = chunk["choices"][0].get("delta", {})
                                if "content" in delta:
                                    yield delta["content"]
                        except:
                            pass
    
    def get_model_name(self) -> str:
        return "DeepSeek Chat"


class OpenAIService(BaseAIService):
    def __init__(self, api_key: str, base_url: str = "https://api.openai.com"):
        self.api_key = api_key
        self.base_url = base_url
        self.model = "gpt-3.5-turbo"
    
    async def chat(self, messages: list, **kwargs) -> str:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                f"{self.base_url}/v1/chat/completions",
                headers={"Authorization": f"Bearer {self.api_key}"},
                json={
                    "model": kwargs.get("model", self.model),
                    "messages": messages,
                    "temperature": kwargs.get("temperature", 0.7),
                    "max_tokens": kwargs.get("max_tokens", 2000)
                }
            )
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
    
    def get_model_name(self) -> str:
        return "OpenAI GPT"


class ClaudeService(BaseAIService):
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.model = "claude-3-haiku-20240307"
    
    async def chat(self, messages: list, **kwargs) -> str:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                "https://api.anthropic.com/v1/messages",
                headers={
                    "x-api-key": self.api_key,
                    "anthropic-version": "2023-06-01"
                },
                json={
                    "model": kwargs.get("model", self.model),
                    "max_tokens": kwargs.get("max_tokens", 2000),
                    "messages": messages
                }
            )
            response.raise_for_status()
            return response.json()["content"][0]["text"]
    
    def get_model_name(self) -> str:
        return "Claude"


class QianfanSearchService:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://qianfan.baidubce.com/v2/ai_search/chat/completions"
    
    async def search(self, query: str, **kwargs) -> Dict[str, Any]:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                self.base_url,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": kwargs.get("model", "deepseek-r1"),
                    "messages": [
                        {"role": "user", "content": query}
                    ],
                    "search_source": kwargs.get("search_source", "baidu_search_v2"),
                    "resource_type_filter": [
                        {"type": "web", "top_k": kwargs.get("top_k", 5)},
                        {"type": "video", "top_k": kwargs.get("video_top_k", 3)}
                    ]
                }
            )
            response.raise_for_status()
            return response.json()
    
    def get_model_name(self) -> str:
        return "百度千帆智能搜索"


class AIServiceFactory:
    _services: Dict[str, BaseAIService] = {}
    _default_model: str = "deepseek"
    
    @classmethod
    def register(cls, name: str, service: BaseAIService):
        cls._services[name] = service
    
    @classmethod
    def get_service(cls, name: Optional[str] = None) -> BaseAIService:
        name = name or cls._default_model
        if name not in cls._services:
            if name == "deepseek":
                cls.register(name, DeepSeekService(settings.DEEPSEEK_API_KEY))
            elif name == "openai":
                cls.register(name, OpenAIService(settings.OPENAI_API_KEY))
            elif name == "claude":
                cls.register(name, ClaudeService(settings.ANTHROPIC_API_KEY))
        return cls._services.get(name, cls._services["deepseek"])
    
    @classmethod
    def set_default(cls, name: str):
        cls._default_model = name
    
    @classmethod
    def list_models(cls) -> list:
        return [
            {"id": "deepseek", "name": "DeepSeek Chat", "provider": "DeepSeek"},
            {"id": "openai", "name": "GPT-3.5 Turbo", "provider": "OpenAI"},
            {"id": "claude", "name": "Claude 3 Haiku", "provider": "Anthropic"}
        ]


def get_ai_service(model: Optional[str] = None) -> BaseAIService:
    config = {}
    import os
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    config_file = os.path.join(base_dir, "data/app_config.json")
    try:
        import json
        if os.path.exists(config_file):
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
    except:
        pass
    
    ai_config = config.get("ai", {})
    saved_provider = ai_config.get("provider")
    saved_api_key = ai_config.get("api_key")
    saved_deepseek_key = ai_config.get("deepseek_key")
    saved_url = ai_config.get("custom_url")
    
    if saved_provider == "qianfan" and saved_deepseek_key and saved_deepseek_key.strip():
        base_url = saved_url if saved_url else "https://api.deepseek.com"
        base_url = base_url.rstrip('/').rstrip('/v1').rstrip('/v1')
        return DeepSeekService(saved_deepseek_key, base_url)
    
    if saved_api_key and saved_api_key.strip():
        if saved_provider == "deepseek":
            from app.core.config import settings
            if saved_url:
                base_url = saved_url.rstrip('/').rstrip('/v1').rstrip('/v1')
            else:
                base_url = settings.DEEPSEEK_BASE_URL.rstrip('/').rstrip('/v1') if settings.DEEPSEEK_BASE_URL else "https://api.deepseek.com"
            return DeepSeekService(saved_api_key, base_url)
        elif saved_provider == "openai":
            base_url = saved_url if saved_url else "https://api.openai.com"
            return OpenAIService(saved_api_key, base_url)
        elif saved_provider == "claude":
            base_url = saved_url if saved_url else "https://api.anthropic.com"
            return ClaudeService(saved_api_key, base_url)
    
    from app.core.config import settings
    api_key = settings.DEEPSEEK_API_KEY
    if not api_key or api_key == "your_api_key_here" or api_key == "":
        return MockAIService()


def get_qianfan_service() -> QianfanSearchService:
    config = {}
    import os
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    config_file = os.path.join(base_dir, "data/app_config.json")
    try:
        import json
        if os.path.exists(config_file):
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
    except:
        pass
    
    ai_config = config.get("ai", {})
    saved_provider = ai_config.get("provider")
    saved_api_key = ai_config.get("api_key")
    
    if saved_provider == "qianfan" and saved_api_key and saved_api_key.strip():
        return QianfanSearchService(saved_api_key)
    
    return None


class MockAIService(BaseAIService):
    def __init__(self):
        self.api_key = "mock"
    
    def get_model_name(self) -> str:
        return "mock"
    
    async def chat(self, messages: list, **kwargs) -> str:
        last_message = messages[-1]["content"] if messages else ""
        
        import json
        mock_response = {
            "objectives": {
                "knowledge": [
                    "掌握本课生字词的正确读音和书写",
                    "理解课文主要内容，把握文章脉络",
                    "学习作者运用的修辞手法和表达方式"
                ],
                "process": [
                    "通过朗读课文，感受语言的优美",
                    "通过小组讨论，理解文章深层含义",
                    "通过仿写练习，掌握表达技巧"
                ],
                "emotion": [
                    "体会作者对春天的热爱和赞美之情",
                    "培养观察自然、热爱生活的情感",
                    "激发学生探索自然奥秘的兴趣"
                ]
            },
            "key_points": [
                "正确读写本课生字词",
                "理解课文主要内容，体会作者情感",
                "学习比喻、拟人等修辞手法的运用"
            ],
            "difficult_points": [
                "理解文中重点句子的深刻含义",
                "体会作者运用的表达技巧",
                "将所学知识运用到写作实践中"
            ],
            "process": {
                "intro": "【导入】(3分钟) 播放春天相关的图片或视频，引导学生观察春天的特征，提问：同学们，你们眼中的春天是什么样子的？通过学生的回答，自然导入新课。",
                "newContent": "【讲授新知】(20分钟)\n1. 教师范读课文，学生认真倾听，注意生字词的读音\n2. 学生自由朗读课文，标记不认识的字词\n3. 学习生字词：读音、部首、笔顺、组词\n4. 思考问题：课文主要写了什么？\n5. 引导学生分析文章结构，把握文章脉络\n6. 讲解重点句子，分析修辞手法",
                "practice": "【课堂练习】(10分钟)\n1. 齐读课文，巩固生字词\n2. 回答问题：作者从哪些方面描写春天？\n3. 小组讨论：找出文中运用修辞手法的句子，说说好处\n4. 仿写练习：用比喻或拟人的手法描写春天的景物",
                "summary": "【课堂小结】(5分钟)\n1. 回顾本节课学习的主要内容\n2. 强调重点字词和修辞手法\n3. 布置课后作业"
            },
            "blackboard": "《春》\n\n一、生字词\n[书写重点生字]\n\n二、文章结构\n1. 盼春（1-2）\n2. 绘春（3-7）\n3. 赞春（8-10）\n\n三、修辞手法\n- 比喻：...\n- 拟人：...\n\n四、重点句子\n[分析讲解]"
        }
        return json.dumps(mock_response, ensure_ascii=False)
    
    async def embeddings(self, text: str, **kwargs) -> list:
        return [0.1] * 768


async def generate_with_ai(prompt: str, system_prompt: str = "", model: Optional[str] = None, **kwargs) -> str:
    service = get_ai_service(model)
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})
    return await service.chat(messages, **kwargs)


async def generate_with_ai_stream(prompt: str, system_prompt: str = "", model: Optional[str] = None, **kwargs):
    service = get_ai_service(model)
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})
    
    if hasattr(service, 'chat_stream'):
        async for chunk in service.chat_stream(messages, **kwargs):
            yield chunk
    else:
        result = await service.chat(messages, **kwargs)
        yield result
