import { ref } from 'vue'

interface CacheItem<T> {
  data: T
  timestamp: number
  expiresAt: number
}

interface UseDataCacheOptions {
  ttl?: number
  storageKey?: string
  enableStorage?: boolean
}

export function useDataCache<T>(
  options: UseDataCacheOptions = {}
) {
  const { ttl = 5 * 60 * 1000, storageKey, enableStorage = false } = options

  const cache = ref<Map<string, CacheItem<T>>>(new Map())

  const getCache = (key: string): T | null => {
    const now = Date.now()
    
    let item: CacheItem<T> | undefined = cache.value.get(key)
    
    if (!item && enableStorage && storageKey) {
      try {
        const stored = localStorage.getItem(storageKey)
        if (stored) {
          const storageData = JSON.parse(stored) as Record<string, CacheItem<T>>
          item = storageData[key]
          if (item) {
            cache.value.set(key, item)
          }
        }
      } catch (e) {
        console.error('Failed to read from cache:', e)
      }
    }

    if (item && item.expiresAt > now) {
      return item.data
    }

    if (item) {
      cache.value.delete(key)
      if (enableStorage && storageKey) {
        try {
          const stored = localStorage.getItem(storageKey)
          if (stored) {
            const storageData = JSON.parse(stored) as Record<string, CacheItem<T>>
            delete storageData[key]
            localStorage.setItem(storageKey, JSON.stringify(storageData))
          }
        } catch (e) {
          console.error('Failed to update cache:', e)
        }
      }
    }

    return null
  }

  const setCache = (key: string, data: T) => {
    const now = Date.now()
    const item: CacheItem<T> = {
      data,
      timestamp: now,
      expiresAt: now + ttl
    }

    cache.value.set(key, item)

    if (enableStorage && storageKey) {
      try {
        const stored = localStorage.getItem(storageKey)
        const storageData: Record<string, CacheItem<T>> = stored ? JSON.parse(stored) : {}
        storageData[key] = item
        localStorage.setItem(storageKey, JSON.stringify(storageData))
      } catch (e) {
        console.error('Failed to write to cache:', e)
      }
    }
  }

  const removeCache = (key: string) => {
    cache.value.delete(key)
    if (enableStorage && storageKey) {
      try {
        const stored = localStorage.getItem(storageKey)
        if (stored) {
          const storageData = JSON.parse(stored) as Record<string, CacheItem<T>>
          delete storageData[key]
          localStorage.setItem(storageKey, JSON.stringify(storageData))
        }
      } catch (e) {
        console.error('Failed to remove from cache:', e)
      }
    }
  }

  const clearCache = () => {
    cache.value.clear()
    if (enableStorage && storageKey) {
      localStorage.removeItem(storageKey)
    }
  }

  const invalidateByPrefix = (prefix: string) => {
    const keysToDelete: string[] = []
    cache.value.forEach((_, key) => {
      if (key.startsWith(prefix)) {
        keysToDelete.push(key)
      }
    })
    keysToDelete.forEach(key => removeCache(key))
  }

  return {
    getCache,
    setCache,
    removeCache,
    clearCache,
    invalidateByPrefix
  }
}

export function usePrefetch(router: any) {
  const prefetchedRoutes = ref<Set<string>>(new Set())

  const prefetchRoute = (path: string) => {
    if (prefetchedRoutes.value.has(path)) return

    const route = router.getRoutes().find((r: any) => r.path === path)
    if (route?.components?.default) {
      route.components.default()
      prefetchedRoutes.value.add(path)
    }
  }

  const prefetchOnHover = (event: MouseEvent, path: string) => {
    const target = event.target as HTMLElement
    if (target.tagName === 'A' || target.closest('a')) {
      prefetchRoute(path)
    }
  }

  return {
    prefetchRoute,
    prefetchOnHover,
    prefetchedRoutes
  }
}

export function usePaginationCache<T>(
  fetchFn: (params: any) => Promise<any>,
  options: UseDataCacheOptions = {}
) {
  const { ttl = 2 * 60 * 1000 } = options
  
  const cache = ref<Map<string, CacheItem<any>>>(new Map())
  const loading = ref(false)

  const getCacheKey = (params: any) => {
    return JSON.stringify(params)
  }

  const fetchData = async (params: any) => {
    const cacheKey = getCacheKey(params)
    const cached = cache.value.get(cacheKey)
    const now = Date.now()

    if (cached && cached.expiresAt > now) {
      return cached.data
    }

    loading.value = true
    try {
      const data = await fetchFn(params)
      const item: CacheItem<any> = {
        data,
        timestamp: now,
        expiresAt: now + ttl
      }
      cache.value.set(cacheKey, item)
      return data
    } finally {
      loading.value = false
    }
  }

  const invalidateCache = () => {
    cache.value.clear()
  }

  const invalidateByKey = (params: any) => {
    const cacheKey = getCacheKey(params)
    cache.value.delete(cacheKey)
  }

  return {
    fetchData,
    invalidateCache,
    invalidateByKey,
    loading
  }
}
