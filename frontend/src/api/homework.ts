import request from './index'

export interface HomeworkSubmitRequest {
  subject: string
  className: string
  gradingStandard: string
}

export interface HomeworkQuestion {
  question: string
  studentAnswer: string
  correctAnswer: string
  score: number
  maxScore: number
  isCorrect: boolean
  analysis?: string
}

export interface HomeworkCorrectionResult {
  id: string
  subject: string
  class_name: string
  total_score: number
  score: number
  correct_count: number
  incorrect_count: number
  partial_count: number
  questions: HomeworkQuestion[]
  suggestions: string
  created_at: string
}

export interface HomeworkListParams {
  page?: number
  size?: number
  keyword?: string
  subject?: string
  start_date?: string
  end_date?: string
}

export const submitHomework = (formData: FormData) => {
  return request.post<any>('/homework/upload', formData, {
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
}

export const getHomeworkHistory = (params: HomeworkListParams) => {
  return request.get<any>('/homework/history', { params })
}

export const getHomeworkDetail = (id: string) => {
  return request.get<any>(`/homework/${id}`)
}

export const deleteHomework = (id: string) => {
  return request.delete<any>(`/homework/${id}`)
}

export const gradeHomework = (data: { homework_id: string; score: number; feedback: string }) => {
  return request.post<any>('/homework/grade', data)
}

export const exportHomeworkReport = (id: string, format: 'word' | 'pdf' = 'word') => {
  return request.get(`/homework/export/${id}`, {
    params: { format },
    responseType: 'blob'
  })
}

export const batchCorrectHomework = (formData: FormData) => {
  return request.post<any>('/homework/batch', formData, {
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
}
