import request from './index'

export interface LessonPlanRequest {
  subject: string
  grade: string
  textbook: string
  chapter: string
  lesson_name: string
  lesson_type: string
}

export interface LessonPlanResponse {
  id: string
  subject: string
  grade: string
  textbook: string
  chapter: string
  lesson_name: string
  lesson_type: string
  objectives: any
  key_points: any
  difficult_points: any
  process: any
  blackboard: string
  created_at: string
}

export interface LessonSearchParams {
  page?: number
  size?: number
  keyword?: string
  subject?: string
  grade?: string
  start_date?: string
  end_date?: string
}

export const generateLessonPlan = (data: LessonPlanRequest) => {
  const transformedData = {
    subject: data.subject,
    grade: data.grade,
    textbook: data.textbook,
    chapter: data.chapter,
    lesson_name: data.lessonName,
    lesson_type: data.lessonType
  }
  return request.post<any>('/lesson/generate', transformedData)
}

export const getLessonHistory = (params: LessonSearchParams) => {
  return request.get<any>('/lesson/history', { params })
}

export const getLessonDetail = (id: string) => {
  return request.get<any>(`/lesson/${id}`)
}

export const deleteLesson = (id: string) => {
  return request.delete<any>(`/lesson/${id}`)
}

export const exportLesson = (id: string, format: 'word' | 'pdf' = 'word') => {
  return request.get(`/lesson/export/${id}`, {
    params: { format },
    responseType: 'blob'
  })
}

export const exportLessonData = (lessonData: any, format: 'docx' | 'pdf' = 'docx', options?: { watermark?: string; encrypt?: boolean; password?: string }) => {
  return request.post<any>('/export/lesson', {
    lesson_data: lessonData,
    format,
    watermark: options?.watermark || null,
    encrypt: options?.encrypt || false,
    password: options?.password || null
  })
}

export const evaluateLessonQuality = (lessonData: any) => {
  return request.post<any>('/lesson/evaluate', {
    lesson_data: lessonData
  })
}
