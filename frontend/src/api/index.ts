import axios, { AxiosInstance, AxiosRequestConfig, AxiosResponse, AxiosError } from 'axios'
import { ElMessage } from 'element-plus'

const MAX_RETRIES = 3
const RETRY_DELAY = 1000

const defaultConfig: AxiosRequestConfig = {
  baseURL: import.meta.env.VITE_API_BASE_URL || '/api',
  timeout: 120000,
  headers: {
    'Content-Type': 'application/json'
  }
}

const sleep = (ms: number) => new Promise(resolve => setTimeout(resolve, ms))

const shouldRetry = (error: AxiosError): boolean => {
  if (!error.config) return false
  const method = error.config.method?.toUpperCase()
  if (method === 'GET' || method === 'HEAD') return false
  
  const status = error.response?.status
  return !status || status >= 500 || status === 408 || status === 429
}

const createAxiosInstance = (config: AxiosRequestConfig = {}): AxiosInstance => {
  const instance = axios.create({
    ...defaultConfig,
    ...config
  })

  instance.interceptors.request.use(
    (config) => {
      const token = localStorage.getItem('auth_token')
      if (token) {
        config.headers.Authorization = `Bearer ${token}`
      }
      return config
    },
    (error) => {
      return Promise.reject(error)
    }
  )

  instance.interceptors.response.use(
    (response: AxiosResponse) => {
      if (response.config.responseType === 'blob') {
        return response
      }
      
      const res = response.data
      
      if (res.code !== undefined && res.code !== 0) {
        const errorMsg = res.message || '操作失败'
        ElMessage.error(errorMsg)
        return Promise.reject(new Error(errorMsg))
      }
      
      return response.data
    },
    async (error: AxiosError) => {
      const originalRequest = error.config as AxiosRequestConfig & { _retryCount?: number }
      
      if (shouldRetry(error) && originalRequest) {
        originalRequest._retryCount = originalRequest._retryCount || 0
        
        if (originalRequest._retryCount < MAX_RETRIES) {
          originalRequest._retryCount++
          await sleep(RETRY_DELAY * originalRequest._retryCount)
          
          try {
            return await instance.request(originalRequest)
          } catch (retryError) {
            return Promise.reject(retryError)
          }
        }
      }

      let message = '请求失败'
      
      if (error.response) {
        const status = error.response.status
        switch (status) {
          case 400:
            message = error.response.data?.message || '请求参数错误'
            break
          case 401:
            message = error.response.data?.message || '用户名或密码错误'
            localStorage.removeItem('token')
            break
          case 403:
            message = '没有权限执行此操作'
            break
          case 404:
            message = '请求的资源不存在'
            break
          case 422:
            console.error('422 Error details:', error.response.data)
            const detail = error.response.data?.detail
            if (Array.isArray(detail)) {
              message = detail.map((d: any) => d.msg || d.message || JSON.stringify(d)).join(', ')
            } else {
              message = detail || error.response.data?.message || '请求参数验证失败'
            }
            break
          case 500:
            message = '服务器内部错误'
            break
          case 502:
            message = '网关错误'
            break
          case 503:
            message = '服务暂时不可用'
            break
          default:
            message = error.response.data?.message || `请求失败 (${status})`
        }
      } else if (error.request) {
        message = '网络连接失败，请检查网络'
      } else if (error.code === 'ECONNABORTED') {
        message = '请求超时，请稍后重试'
      }
      
      ElMessage.error(message)
      return Promise.reject(error)
    }
  )

  return instance
}

export const request = createAxiosInstance()
export default request
