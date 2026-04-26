import request from './index'

export interface LoginParams {
  username: string
  password: string
}

export interface TokenResponse {
  access_token: string
  token_type: string
  expires_in: number
  user: UserInfo
}

export interface UserInfo {
  id: string
  username: string
  email: string
  full_name?: string
  role: string
  is_active: boolean
  is_superuser: boolean
  last_login?: string
  created_at: string
}

export const authApi = {
  login: (params: LoginParams) => {
    const formData = new URLSearchParams()
    formData.append('username', params.username)
    formData.append('password', params.password)
    return request.post<TokenResponse>('/auth/login', formData, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    })
  },

  register: (data: {
    username: string
    email: string
    password: string
    full_name?: string
  }) => {
    return request.post<UserInfo>('/auth/register', data)
  },

  getCurrentUser: () => {
    return request.get<UserInfo>('/auth/me')
  },

  changePassword: (data: { old_password: string; new_password: string }) => {
    return request.put('/auth/password', data)
  },

  refreshToken: () => {
    return request.post<TokenResponse>('/auth/refresh')
  }
}

export default authApi
