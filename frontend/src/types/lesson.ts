export interface LessonPlanRequest {
  subject: string
  grade: string
  textbook: string
  chapter: string
  lessonName: string
  lessonType: 'new' | 'review' | 'practice'
}

export interface TeachingObjective {
  knowledge: string
  process: string
  attitude: string
}

export interface TeachingProcess {
  intro: string
  newContent: string
  practice: string
  summary: string
  homework: string
}

export interface LessonPlan {
  id: string
  objectives: TeachingObjective
  keyPoints: string[]
  difficultPoints: string[]
  process: TeachingProcess
  blackboard: string
  createdAt: string
}

export interface LessonPlanResponse {
  id: string
  subject: string
  grade: string
  textbook: string
  chapter: string
  lesson_name: string
  lesson_type: string
  objectives: Record<string, string>
  key_points: string[]
  difficult_points: string[]
  process: Record<string, string>
  blackboard: string
  created_at: string
}

export interface ApiResponse<T> {
  code: number
  message: string
  data: T
}

export interface PaginationParams {
  page: number
  size: number
}

export interface PaginatedResponse<T> {
  data: T[]
  total: number
  page: number
  size: number
}
