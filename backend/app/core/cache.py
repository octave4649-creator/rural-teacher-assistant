from typing import Any, Optional
import hashlib
import json
from app.core.config import settings

try:
    from aiocache import Cache
    from aiocache.backends.redis import RedisCache
    from aiocache.serializers import JsonSerializer
    REDIS_AVAILABLE = True
except ImportError:
    REDIS_AVAILABLE = False

_memory_cache = None
_redis_cache = None

def get_cache() -> Any:
    global _memory_cache
    
    if _memory_cache is None:
        if REDIS_AVAILABLE and hasattr(settings, 'REDIS_URL') and settings.REDIS_URL:
            try:
                _redis_cache = Cache(
                    backend=RedisCache,
                    endpoint=settings.REDIS_URL.get('host', 'localhost'),
                    port=settings.REDIS_URL.get('port', 6379),
                    password=settings.REDIS_URL.get('password'),
                    serializer=JsonSerializer(),
                )
                return _redis_cache
            except Exception:
                pass
        
        from aiocache import Cache
        from aiocache.backends.memory import MemoryCache
        _memory_cache = Cache(
            backend=MemoryCache,
            serializer=JsonSerializer(),
        )
    
    return _memory_cache

def generate_cache_key(prefix: str, **kwargs) -> str:
    key_data = json.dumps(kwargs, sort_keys=True, default=str)
    key_hash = hashlib.md5(key_data.encode()).hexdigest()[:10]
    return f"{prefix}:{key_hash}"

async def get_cached(key: str) -> Optional[Any]:
    try:
        cache = get_cache()
        return await cache.get(key)
    except Exception:
        return None

async def set_cached(key: str, value: Any, ttl: int = 300) -> bool:
    try:
        cache = get_cache()
        await cache.set(key, value, ttl=ttl)
        return True
    except Exception:
        return False

async def delete_cached(key: str) -> bool:
    try:
        cache = get_cache()
        await cache.delete(key)
        return True
    except Exception:
        return False

async def clear_cache(prefix: str = None) -> bool:
    try:
        cache = get_cache()
        if prefix:
            keys = await cache.keys(prefix + "*")
            for key in keys:
                await cache.delete(key)
        else:
            await cache.clear()
        return True
    except Exception:
        return False
