import request from './index'

export interface DashboardStats {
  lessons: {
    total: number
    this_week: number
    trend: number
  }
  exercises: {
    total: number
    this_week: number
    trend: number
  }
  homework: {
    total: number
    this_week: number
    trend: number
  }
  users: {
    active: number
    trend: number
  }
}

export interface Activity {
  id: string
  type: 'lesson' | 'exercise' | 'homework' | 'analysis'
  title: string
  time_str: string
}

export const getDashboardStats = () => {
  return request.get<{ code: number; data: { stats: DashboardStats } }>('/dashboard/stats')
}

export const getRecentActivities = (limit: number = 10) => {
  return request.get<{ code: number; data: { activities: Activity[] } }>('/dashboard/activities', { params: { limit } })
}
