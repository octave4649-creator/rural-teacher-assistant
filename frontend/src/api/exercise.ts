import request from './index'

export interface ExerciseRequest {
  subject: string
  grade: string
  knowledge: string
  count: number
  difficulty: 'easy' | 'medium' | 'hard'
  questionTypes: string[]
}

export interface ExerciseQuestion {
  question: string
  options?: string[]
  answer: string
  explanation?: string
}

export interface Exercise {
  id: string
  subject: string
  grade: string
  knowledge: string
  difficulty: string
  questions: ExerciseQuestion[]
  question_count: number
  createdAt: string
}

export interface ExerciseGenerateResponse {
  id: string
  subject: string
  grade: string
  knowledge: string
  difficulty: string
  questions: ExerciseQuestion[]
  question_count: number
  created_at: string
}

export const generateExercises = (data: ExerciseRequest) => {
  return request.post<any>('/exercise/generate', data)
}

export const getExerciseHistory = (params: { 
  page?: number; 
  size?: number; 
  keyword?: string;
  subject?: string; 
  grade?: string;
  start_date?: string;
  end_date?: string;
}) => {
  return request.get<any>('/exercise/history', { params })
}

export const getExerciseDetail = (id: string) => {
  return request.get<any>(`/exercise/${id}`)
}

export const deleteExercise = (id: string) => {
  return request.delete<any>(`/exercise/${id}`)
}

export const exportExercises = (id: string, format: 'word' | 'pdf' = 'word') => {
  return request.get(`/exercise/export/${id}`, {
    params: { format },
    responseType: 'blob'
  })
}
