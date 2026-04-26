import request from './index'

export interface AnalysisStats {
  total_students: number
  total_homeworks: number
  total_lessons: number
  total_exercises: number
  average_score: number
  completion_rate: number
  recent_activities: Array<{
    type: string
    title: string
    student?: string
    score?: number
    created_at: string
  }>
  subject_distribution: Array<{
    name: string
    value: number
  }>
  score_trend: Array<{
    date: string
    score: number
  }>
}

export const getAnalysisStats = (params?: {
  subject?: string
  grade?: string
  days?: number
}) => {
  return request.get<{ data: AnalysisStats }>('/analysis/stats', { params })
}

export const getTrendAnalysis = (params?: {
  student_id?: string
  days?: number
}) => {
  return request.get('/analysis/trend', { params })
}

export const getClassAnalysis = (params?: {
  subject?: string
  grade?: string
}) => {
  return request.get('/analysis/class', { params })
}

export const getStudentAnalysis = (studentId: string) => {
  return request.get(`/analysis/student/${studentId}`)
}

export const createLearningRecord = (data: {
  student_id?: string
  student_name?: string
  subject: string
  grade?: string
  content_type: string
  content_id?: string
  content_title?: string
  score?: number
  full_score?: number
  time_spent?: number
  status?: string
}) => {
  return request.post('/analysis/record', data)
}
