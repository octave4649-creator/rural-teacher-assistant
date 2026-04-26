import { ref, onMounted, onUnmounted } from 'vue'

export type DeviceType = 'mobile' | 'tablet' | 'desktop'

export interface BreakpointConfig {
  mobile: number
  tablet: number
  desktop: number
}

const defaultBreakpoints: BreakpointConfig = {
  mobile: 768,
  tablet: 1024,
  desktop: 1440
}

export function useResponsive(config: BreakpointConfig = defaultBreakpoints) {
  const windowWidth: Ref<number> = ref(typeof window !== 'undefined' ? window.innerWidth : 1024)
  const deviceType: Ref<DeviceType> = ref('desktop')
  const isMobile: Ref<boolean> = ref(false)
  const isTablet: Ref<boolean> = ref(false)
  const isDesktop: Ref<boolean> = ref(true)

  const updateDeviceType = () => {
    const width = window.innerWidth
    windowWidth.value = width

    if (width < config.mobile) {
      deviceType.value = 'mobile'
      isMobile.value = true
      isTablet.value = false
      isDesktop.value = false
    } else if (width < config.tablet) {
      deviceType.value = 'tablet'
      isMobile.value = false
      isTablet.value = true
      isDesktop.value = false
    } else {
      deviceType.value = 'desktop'
      isMobile.value = false
      isTablet.value = false
      isDesktop.value = true
    }
  }

  const handleResize = () => {
    updateDeviceType()
  }

  const isBelow = (breakpoint: number): boolean => {
    return windowWidth.value < breakpoint
  }

  const isAbove = (breakpoint: number): boolean => {
    return windowWidth.value >= breakpoint
  }

  const isBetween = (min: number, max: number): boolean => {
    return windowWidth.value >= min && windowWidth.value < max
  }

  onMounted(() => {
    updateDeviceType()
    window.addEventListener('resize', handleResize)
  })

  onUnmounted(() => {
    window.removeEventListener('resize', handleResize)
  })

  return {
    windowWidth,
    deviceType,
    isMobile,
    isTablet,
    isDesktop,
    isBelow,
    isAbove,
    isBetween
  }
}

export function useMobileMenu() {
  const isMenuOpen = ref(false)
  const isMobile = ref(false)

  const checkMobile = () => {
    isMobile.value = window.innerWidth < 768
    if (!isMobile.value) {
      isMenuOpen.value = false
    }
  }

  const toggleMenu = () => {
    isMenuOpen.value = !isMenuOpen.value
  }

  const closeMenu = () => {
    isMenuOpen.value = false
  }

  const openMenu = () => {
    isMenuOpen.value = true
  }

  onMounted(() => {
    checkMobile()
    window.addEventListener('resize', checkMobile)
  })

  onUnmounted(() => {
    window.removeEventListener('resize', checkMobile)
  })

  return {
    isMenuOpen,
    isMobile,
    toggleMenu,
    closeMenu,
    openMenu
  }
}

export function useTouch() {
  const touchStartX = ref(0)
  const touchStartY = ref(0)
  const touchEndX = ref(0)
  const touchEndY = ref(0)
  const swipeDirection = ref<'left' | 'right' | 'up' | 'down' | null>(null)

  const handleTouchStart = (e: TouchEvent) => {
    touchStartX.value = e.changedTouches[0].screenX
    touchStartY.value = e.changedTouches[0].screenY
  }

  const handleTouchEnd = (e: TouchEvent) => {
    touchEndX.value = e.changedTouches[0].screenX
    touchEndY.value = e.changedTouches[0].screenY

    const diffX = touchEndX.value - touchStartX.value
    const diffY = touchEndY.value - touchStartY.value

    if (Math.abs(diffX) > Math.abs(diffY)) {
      swipeDirection.value = diffX > 0 ? 'right' : 'left'
    } else {
      swipeDirection.value = diffY > 0 ? 'down' : 'up'
    }
  }

  const isSwipeLeft = () => swipeDirection.value === 'left'
  const isSwipeRight = () => swipeDirection.value === 'right'
  const isSwipeUp = () => swipeDirection.value === 'up'
  const isSwipeDown = () => swipeDirection.value === 'down'

  return {
    touchStartX,
    touchStartY,
    touchEndX,
    touchEndY,
    swipeDirection,
    handleTouchStart,
    handleTouchEnd,
    isSwipeLeft,
    isSwipeRight,
    isSwipeUp,
    isSwipeDown
  }
}
