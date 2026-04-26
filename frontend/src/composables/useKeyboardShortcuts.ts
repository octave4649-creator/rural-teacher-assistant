import { onMounted, onUnmounted, ref, type Ref } from 'vue'
import { useRouter } from 'vue-router'

export interface KeyboardShortcut {
  key: string
  ctrl?: boolean
  shift?: boolean
  alt?: boolean
  meta?: boolean
  handler: () => void
  description?: string
}

export function useKeyboardShortcuts(shortcuts: KeyboardShortcut[]) {
  const router = useRouter()
  const enabled = ref(true)

  const parseKey = (event: KeyboardEvent, shortcut: KeyboardShortcut): boolean => {
    const keyMatch = event.key.toLowerCase() === shortcut.key.toLowerCase()
    const ctrlMatch = shortcut.ctrl ? (event.ctrlKey || event.metaKey) : true
    const shiftMatch = shortcut.shift ? event.shiftKey : !event.shiftKey
    const altMatch = shortcut.alt ? event.altKey : !event.altKey

    return keyMatch && ctrlMatch && shiftMatch && altMatch
  }

  const handleKeyDown = (event: KeyboardEvent) => {
    if (!enabled.value) return

    if (['INPUT', 'TEXTAREA', 'SELECT'].includes((event.target as HTMLElement).tagName)) {
      return
    }

    for (const shortcut of shortcuts) {
      if (parseKey(event, shortcut)) {
        event.preventDefault()
        shortcut.handler()
        break
      }
    }
  }

  onMounted(() => {
    window.addEventListener('keydown', handleKeyDown)
  })

  onUnmounted(() => {
    window.removeEventListener('keydown', handleKeyDown)
  })

  const toggle = () => {
    enabled.value = !enabled.value
  }

  const enable = () => {
    enabled.value = true
  }

  const disable = () => {
    enabled.value = false
  }

  return {
    enabled,
    toggle,
    enable,
    disable
  }
}

export function createNavigationShortcuts(router: ReturnType<typeof useRouter>): KeyboardShortcut[] {
  return [
    {
      key: 'h',
      handler: () => router.push('/home'),
      description: '返回首页'
    },
    {
      key: 'l',
      handler: () => router.push('/lesson'),
      description: '教案生成'
    },
    {
      key: 'e',
      handler: () => router.push('/exercise'),
      description: '习题练习'
    },
    {
      key: 'w',
      handler: () => router.push('/homework'),
      description: '作业批改'
    },
    {
      key: 'a',
      handler: () => router.push('/analysis'),
      description: '学情分析'
    },
    {
      key: 'n',
      handler: () => router.push('/notifications'),
      description: '通知中心'
    },
    {
      key: 'u',
      handler: () => router.push('/user'),
      description: '个人中心'
    },
    {
      key: 'b',
      ctrl: true,
      handler: () => window.history.back(),
      description: '后退'
    },
    {
      key: 'f',
      ctrl: true,
      handler: () => {
        const searchInput = document.querySelector('.el-input__inner') as HTMLInputElement
        searchInput?.focus()
      },
      description: '聚焦搜索'
    }
  ]
}

export function useGlobalShortcuts() {
  const router = useRouter()
  const navigationShortcuts = createNavigationShortcuts(router)

  return useKeyboardShortcuts(navigationShortcuts)
}
