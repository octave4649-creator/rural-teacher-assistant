import { ref, shallowRef } from 'vue'
import type { Ref } from 'vue'

interface AsyncState<T> {
  data: Ref<T | null>
  loading: Ref<boolean>
  error: Ref<Error | null>
}

export function useAsync<T>(
  asyncFn: (...args: any[]) => Promise<T>,
  options: {
    immediate?: boolean
    onSuccess?: (data: T) => void
    onError?: (error: Error) => void
  } = {}
): {
  data: Ref<T | null>
  loading: Ref<boolean>
  error: Ref<Error | null>
  execute: (...args: any[]) => Promise<T | null>
  reset: () => void
} {
  const { immediate = false, onSuccess, onError } = options

  const data = shallowRef<T | null>(null) as Ref<T | null>
  const loading = ref(immediate)
  const error = shallowRef<Error | null>(null)

  const execute = async (...args: any[]): Promise<T | null> => {
    loading.value = true
    error.value = null

    try {
      const result = await asyncFn(...args)
      data.value = result
      
      if (onSuccess) {
        onSuccess(result)
      }
      
      return result
    } catch (e) {
      const err = e instanceof Error ? e : new Error(String(e))
      error.value = err
      
      if (onError) {
        onError(err)
      }
      
      return null
    } finally {
      loading.value = false
    }
  }

  const reset = () => {
    data.value = null
    error.value = null
    loading.value = false
  }

  if (immediate) {
    execute()
  }

  return {
    data,
    loading,
    error,
    execute,
    reset
  }
}

export function useRequest<T>(
  url: string | (() => string),
  options: RequestInit & {
    immediate?: boolean
    refetch?: boolean
  } = {}
): AsyncState<T> & {
  execute: (url?: string) => Promise<T | null>
  refresh: () => Promise<T | null>
} {
  const { immediate = false, refetch = false, ...fetchOptions } = options

  const data = shallowRef<T | null>(null) as Ref<T | null>
  const loading = ref(immediate)
  const error = shallowRef<Error | null>(null)

  const execute = async (requestUrl?: string): Promise<T | null> => {
    const targetUrl = requestUrl || (typeof url === 'function' ? url() : url)
    
    loading.value = true
    error.value = null

    try {
      const response = await fetch(targetUrl, fetchOptions)
      
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`)
      }
      
      const result = await response.json()
      data.value = result
      
      return result
    } catch (e) {
      const err = e instanceof Error ? e : new Error(String(e))
      error.value = err
      return null
    } finally {
      loading.value = false
    }
  }

  const refresh = async () => {
    return execute()
  }

  if (immediate || refetch) {
    execute()
  }

  return {
    data,
    loading,
    error,
    execute,
    refresh
  }
}

export function usePagination<T>(
  fetchFn: (page: number, pageSize: number) => Promise<{ items: T[]; total: number }>,
  options: {
    pageSize?: number
    immediate?: boolean
  } = {}
) {
  const { pageSize = 20, immediate = false } = options

  const data = ref<T[]>([]) as Ref<T[]>
  const loading = ref(false)
  const error = shallowRef<Error | null>(null)
  const page = ref(1)
  const total = ref(0)
  const hasMore = ref(true)

  const loadMore = async (): Promise<boolean> => {
    if (loading.value || !hasMore.value) return false

    loading.value = true
    error.value = null

    try {
      const result = await fetchFn(page.value, pageSize)
      
      if (page.value === 1) {
        data.value = result.items
      } else {
        data.value = [...data.value, ...result.items]
      }
      
      total.value = result.total
      hasMore.value = data.value.length < result.total
      page.value += 1
      
      return true
    } catch (e) {
      const err = e instanceof Error ? e : new Error(String(e))
      error.value = err
      return false
    } finally {
      loading.value = false
    }
  }

  const reset = () => {
    page.value = 1
    data.value = []
    total.value = 0
    hasMore.value = true
    error.value = null
  }

  const refresh = async () => {
    reset()
    return loadMore()
  }

  if (immediate) {
    loadMore()
  }

  return {
    data,
    loading,
    error,
    page,
    total,
    hasMore,
    loadMore,
    reset,
    refresh
  }
}
