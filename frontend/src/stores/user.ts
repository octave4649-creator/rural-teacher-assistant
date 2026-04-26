import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authApi, type UserInfo } from '@/api/auth'

const TOKEN_KEY = 'auth_token'
const USER_KEY = 'user_info'

export const useUserStore = defineStore('user', () => {
  const token = ref<string | null>(localStorage.getItem(TOKEN_KEY))
  const userInfo = ref<UserInfo | null>(null)

  const isAuthenticated = computed(() => !!token.value)

  const loadUserFromStorage = () => {
    const storedUser = localStorage.getItem(USER_KEY)
    if (storedUser) {
      try {
        userInfo.value = JSON.parse(storedUser)
      } catch (e) {
        console.error('Failed to parse user info:', e)
        localStorage.removeItem(USER_KEY)
      }
    }
  }

  const checkAuth = (): boolean => {
    if (token.value) {
      loadUserFromStorage()
      return true
    }
    return false
  }

  const setToken = (newToken: string) => {
    token.value = newToken
    localStorage.setItem(TOKEN_KEY, newToken)
  }

  const setUser = (user: UserInfo) => {
    userInfo.value = user
    localStorage.setItem(USER_KEY, JSON.stringify(user))
  }

  const login = async (username: string, password: string) => {
    try {
      const response = await authApi.login({ username, password })
      
      if (response.data) {
        setToken(response.data.access_token)
        setUser(response.data.user)
        return true
      }
      return false
    } catch (error) {
      console.error('Login error:', error)
      return false
    }
  }

  const logout = () => {
    token.value = null
    userInfo.value = null
    localStorage.removeItem(TOKEN_KEY)
    localStorage.removeItem(USER_KEY)
  }

  const register = async (params: { username: string; email: string; password: string; role: string }) => {
    try {
      const response = await authApi.register(params)
      return response.data ? true : false
    } catch (error) {
      console.error('Register error:', error)
      return false
    }
  }

  const hasPermission = (permission: string): boolean => {
    if (!userInfo.value) return false
    if (userInfo.value.role === 'admin') return true
    
    const permissionMap: Record<string, string[]> = {
      teacher: [
        'lesson:create', 'lesson:list',
        'exercise:create', 'exercise:list',
        'homework:correct', 'homework:list',
        'analysis:view'
      ],
      student: [
        'lesson:list',
        'exercise:list',
        'homework:list',
        'analysis:view'
      ],
      guest: []
    }
    
    return permissionMap[userInfo.value.role]?.includes(permission) || false
  }

  const hasRole = (role: string): boolean => {
    if (!userInfo.value) return false
    return userInfo.value.role === role
  }

  loadUserFromStorage()

  return {
    token,
    userInfo,
    isAuthenticated,
    checkAuth,
    setToken,
    setUser,
    login,
    register,
    logout,
    hasPermission,
    hasRole
  }
})
