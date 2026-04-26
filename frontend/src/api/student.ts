import request from './index'

export interface Student {
  id: string
  student_id?: string
  student_name: string
  grade?: string
  subjects?: string[]
  created_at: string
}

export const getStudents = (params?: {
  page?: number
  size?: number
  keyword?: string
  grade?: string
}) => {
  return request.get('/students/history', { params })
}

export const getStudent = (id: string) => {
  return request.get(`/students/${id}`)
}

export const createStudent = (data: {
  student_name: string
  grade?: string
  subjects?: string[]
}) => {
  return request.post('/students', data)
}

export const updateStudent = (id: string, data: {
  student_name: string
  grade?: string
  subjects?: string[]
}) => {
  return request.put(`/students/${id}`, data)
}

export const deleteStudent = (id: string) => {
  return request.delete(`/students/${id}`)
}
