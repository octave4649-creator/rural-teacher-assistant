import { ref, onMounted, onUnmounted } from 'vue'

export interface WindowSize {
  width: number
  height: number
  isMobile: boolean
  isTablet: boolean
  isDesktop: boolean
}

export function useWindowSize() {
  const windowSize = ref<WindowSize>({
    width: window.innerWidth,
    height: window.innerHeight,
    isMobile: false,
    isTablet: false,
    isDesktop: true
  })

  const updateSize = () => {
    const width = window.innerWidth
    windowSize.value = {
      width,
      height: window.innerHeight,
      isMobile: width < 768,
      isTablet: width >= 768 && width < 1024,
      isDesktop: width >= 1024
    }
  }

  onMounted(() => {
    updateSize()
    window.addEventListener('resize', updateSize)
  })

  onUnmounted(() => {
    window.removeEventListener('resize', updateSize)
  })

  return windowSize
}

export function useDebounce<T extends (...args: any[]) => any>(
  fn: T,
  delay: number = 300
) {
  let timeoutId: ReturnType<typeof setTimeout> | null = null

  return (...args: Parameters<T>) => {
    if (timeoutId) {
      clearTimeout(timeoutId)
    }
    timeoutId = setTimeout(() => {
      fn(...args)
    }, delay)
  }
}

export function useThrottle<T extends (...args: any[]) => any>(
  fn: T,
  delay: number = 300
) {
  let lastRun = 0

  return (...args: Parameters<T>) => {
    const now = Date.now()
    if (now - lastRun >= delay) {
      lastRun = now
      fn(...args)
    }
  }
}

export function useLocalStorage<T>(key: string, defaultValue: T) {
  const getValue = (): T => {
    const item = localStorage.getItem(key)
    return item ? JSON.parse(item) : defaultValue
  }

  const setValue = (value: T) => {
    localStorage.setItem(key, JSON.stringify(value))
  }

  const removeValue = () => {
    localStorage.removeItem(key)
  }

  return { getValue, setValue, removeValue }
}

export function usePagination(total: number, pageSize: number = 10) {
  const currentPage = ref(1)
  const pageSizeValue = ref(pageSize)

  const totalPages = () => Math.ceil(total / pageSizeValue.value)

  const setPage = (page: number) => {
    currentPage.value = page
  }

  const nextPage = () => {
    if (currentPage.value < totalPages()) {
      currentPage.value++
    }
  }

  const prevPage = () => {
    if (currentPage.value > 1) {
      currentPage.value--
    }
  }

  const setPageSize = (size: number) => {
    pageSizeValue.value = size
    currentPage.value = 1
  }

  return {
    currentPage,
    pageSize: pageSizeValue,
    totalPages,
    setPage,
    nextPage,
    prevPage,
    setPageSize
  }
}
