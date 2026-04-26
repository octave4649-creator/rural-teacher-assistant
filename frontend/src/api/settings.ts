import request from './index'

export const getAIConfig = () => {
  return request({
    url: '/settings/ai',
    method: 'get'
  })
}

export const saveAIConfig = (data: {
  provider: string
  api_key?: string
  custom_url?: string
}) => {
  return request({
    url: '/settings/ai',
    method: 'post',
    data
  })
}

export const getAppConfig = () => {
  return request({
    url: '/settings/app',
    method: 'get'
  })
}

export const saveAppConfig = (data: Record<string, any>) => {
  return request({
    url: '/settings/app',
    method: 'post',
    data
  })
}
