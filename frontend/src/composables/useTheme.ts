import { ref, watch, computed } from 'vue'

type ThemeMode = 'light' | 'dark' | 'auto'
type ThemeStrategy = 'light' | 'dark'

const THEME_KEY = 'app_theme'

const themeVariables = {
  light: {
    '--color-bg-page': '#f5f7fa',
    '--color-bg-card': '#ffffff',
    '--color-bg-secondary': '#f0f2f5',
    '--color-text-primary': '#303133',
    '--color-text-secondary': '#606266',
    '--color-text-tertiary': '#909399',
    '--color-border': '#dcdfe6',
    '--color-border-light': '#e4e7ed',
    '--color-primary': '#409eff',
    '--color-primary-light': '#79bbff',
    '--color-primary-lighter': '#cce6ff',
    '--color-success': '#67c23a',
    '--color-warning': '#e6a23c',
    '--color-danger': '#f56c6c',
    '--color-info': '#909399',
    '--color-sidebar-bg': '#1e3a5f',
    '--color-sidebar-text': '#ffffff',
    '--shadow-sm': '0 2px 8px rgba(0, 0, 0, 0.05)',
    '--shadow-md': '0 4px 16px rgba(0, 0, 0, 0.08)',
    '--shadow-lg': '0 8px 32px rgba(0, 0, 0, 0.12)'
  },
  dark: {
    '--color-bg-page': '#141414',
    '--color-bg-card': '#1d1d1d',
    '--color-bg-secondary': '#262626',
    '--color-text-primary': '#e5e5e5',
    '--color-text-secondary': '#a3a3a3',
    '--color-text-tertiary': '#737373',
    '--color-border': '#424242',
    '--color-border-light': '#333333',
    '--color-primary': '#409eff',
    '--color-primary-light': '#337ecc',
    '--color-primary-lighter': '#1a4d80',
    '--color-success': '#67c23a',
    '--color-warning': '#e6a23c',
    '--color-danger': '#f56c6c',
    '--color-info': '#909399',
    '--color-sidebar-bg': '#0d1321',
    '--color-sidebar-text': '#ffffff',
    '--shadow-sm': '0 2px 8px rgba(0, 0, 0, 0.3)',
    '--shadow-md': '0 4px 16px rgba(0, 0, 0, 0.4)',
    '--shadow-lg': '0 8px 32px rgba(0, 0, 0, 0.5)'
  }
}

export function useTheme() {
  const mode = ref<ThemeMode>((localStorage.getItem(THEME_KEY) as ThemeMode) || 'auto')
  const isDark = ref(false)

  const applyTheme = (theme: ThemeStrategy) => {
    const root = document.documentElement
    const variables = themeVariables[theme]
    
    Object.entries(variables).forEach(([key, value]) => {
      root.style.setProperty(key, value)
    })
    
    if (theme === 'dark') {
      root.classList.add('dark')
      isDark.value = true
    } else {
      root.classList.remove('dark')
      isDark.value = false
    }
  }

  const getSystemTheme = (): ThemeStrategy => {
    if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
      return 'dark'
    }
    return 'light'
  }

  const updateTheme = () => {
    if (mode.value === 'auto') {
      applyTheme(getSystemTheme())
    } else {
      applyTheme(mode.value)
    }
  }

  const setMode = (newMode: ThemeMode) => {
    mode.value = newMode
    localStorage.setItem(THEME_KEY, newMode)
    updateTheme()
  }

  const toggleTheme = () => {
    if (mode.value === 'light') {
      setMode('dark')
    } else if (mode.value === 'dark') {
      setMode('auto')
    } else {
      setMode('light')
    }
  }

  const initTheme = () => {
    updateTheme()
    
    if (mode.value === 'auto') {
      const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)')
      mediaQuery.addEventListener('change', updateTheme)
    }
  }

  const themeClass = computed(() => {
    if (mode.value === 'auto') {
      return isDark.value ? 'theme-dark' : 'theme-light'
    }
    return `theme-${mode.value}`
  })

  return {
    mode,
    isDark,
    themeClass,
    setMode,
    toggleTheme,
    initTheme
  }
}
