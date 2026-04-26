# 乡村教师教学助手 - 项目开发规则文档

## 目录

1. [概述](#1-概述)
2. [技术栈规范](#2-技术栈规范)
3. [编码规范](#3-编码规范)
   - 3.1 通用编码原则
   - 3.2 TypeScript 编码规范
   - 3.3 Python 编码规范
4. [前端开发规范](#4-前端开发规范)
   - 4.1 目录结构规范
   - 4.2 组件规范
   - 4.3 样式规范
   - 4.4 API 请求规范
5. [后端开发规范](#5-后端开发规范)
   - 5.1 目录结构规范
   - 5.2 API 设计规范
   - 5.3 数据库操作规范
6. [UI 实现标准](#6-ui-实现标准)
   - 6.1 色彩使用规范
   - 6.2 排版规范
   - 6.3 组件使用规范
   - 6.4 响应式规范
7. [文件与命名规范](#7-文件与命名规范)
8. [注释与文档规范](#8-注释与文档规范)
9. [版本控制规范](#9-版本控制规范)
10. [安全规范](#10-安全规范)
11. [性能规范](#11-性能规范)

***

## 1. 概述

### 1.1 文档目的

本文档为乡村教师教学助手项目制定统一的开发规范，确保团队成员遵循一致的编码标准和开发流程，提高代码质量，减少协作成本。

### 1.2 适用范围

- 前端开发（Vue 3 + TypeScript）
- 后端开发（Python + FastAPI）
- UI/UX 实现
- 数据库设计与操作
- API 接口开发

### 1.3 核心原则

| 原则       | 描述             |
| -------- | -------------- |
| **清晰优先** | 代码可读性大于简洁性     |
| **一致性**  | 统一风格贯穿整个项目     |
| **可维护**  | 代码结构清晰，易于维护和扩展 |
| **可测试**  | 便于编写单元测试和集成测试  |
| **安全可靠** | 遵循安全最佳实践       |

***

## 2. 技术栈规范

### 2.1 前端技术栈

| 技术           | 版本要求 | 用途      |
| ------------ | ---- | ------- |
| Vue          | 3.4+ | 核心框架    |
| TypeScript   | 5.0+ | 类型系统    |
| Vite         | 5.0+ | 构建工具    |
| Pinia        | 2.1+ | 状态管理    |
| Element Plus | 2.5+ | UI组件库   |
| Axios        | 1.6+ | HTTP客户端 |
| Vue Router   | 4.0+ | 路由管理    |

### 2.2 后端技术栈

| 技术         | 版本要求   | 用途     |
| ---------- | ------ | ------ |
| Python     | 3.10+  | 核心语言   |
| FastAPI    | 0.109+ | Web框架  |
| SQLAlchemy | 2.0+   | ORM    |
| Pydantic   | 2.5+   | 数据验证   |
| httpx      | 0.26+  | 异步HTTP |

### 2.3 开发工具

| 工具       | 用途    | 备注      |
| -------- | ----- | ------- |
| VS Code  | 代码编辑器 | 推荐配置见附录 |
| ESLint   | 代码检查  | 前端      |
| Prettier | 代码格式化 | 前端      |
| Ruff     | 代码检查  | 后端      |
| Black    | 代码格式化 | 后端      |

***

## 3. 编码规范

### 3.1 通用编码原则

#### 3.1.1 命名规范

**通用规则**

- 命名应具有描述性，见名知意
- 禁止使用中文拼音命名
- 禁止使用缩写（除非是公认的行业术语）
- 变量名和函数名使用小驼峰（camelCase）
- 类名使用大驼峰（PascalCase）
- 常量使用全大写加下划线（UPPER\_SNAKE\_CASE）
- 文件名使用小写字母加连字符（kebab-case）

**命名示例**

```typescript
// 变量命名
const lessonPlan = ref<LessonPlan | null>(null)
const isLoading = ref(false)
const lessonList = ref<Lesson[]>([])

// 函数命名
function generateLessonPlan() { }
function getLessonHistory() { }
function exportToWord() { }

// 类命名
class LessonPlanService { }
class UserManager { }

// 常量命名
const API_BASE_URL = 'http://localhost:8000'
const MAX_PAGE_SIZE = 100
const DEFAULT_TIMEOUT = 30000

// 文件命名
// 正确
lesson-plan.vue
user-profile.ts
api-client.ts

// 错误
 lessonPlan.vue   // 空格
 userProfile.ts   // 大驼峰
 ApiClient.ts     // 大驼峰
```

#### 3.1.2 缩进与格式

- 使用空格（Space）缩进，禁止使用 Tab
- 缩进级别：2 个空格
- 单行最大长度：100 个字符
- 文件结尾保留一个空行
- 运算符前后保留空格

**正确示例**

```typescript
const sum = a + b
const isValid = value !== null && value !== undefined
function multiply(a: number, b: number): number {
  return a * b
}
```

**错误示例**

```typescript
const sum=a+b
const isValid = value!==null&&value!==undefined
function multiply(a,b){
return a*b
}
```

#### 3.1.3 引号与括号

- 字符串使用单引号
- 对象属性不加引号（除非必需）
- 花括号位置：左花括号不换行

```typescript
// 正确
const name = '乡村教师'
const config = {
  timeout: 3000,
  retries: 3
}

// 错误
const name = "乡村教师"
const config = {
  "timeout": 3000,
  'retries': 3
}
```

### 3.2 TypeScript 编码规范

#### 3.2.1 类型定义

**接口定义**

```typescript
// 正确：使用 interface 定义对象类型
interface LessonPlan {
  id: string
  subject: string
  grade: string
  objectives: TeachingObjective
  keyPoints: string[]
  difficultPoints: string[]
  process: TeachingProcess
  blackboard: string
  createdAt: string
}

// 正确：使用 type 定义联合类型或别名
type LessonType = 'new' | 'review' | 'practice'

type ApiResponse<T> = {
  code: number
  message: string
  data: T
}
```

**类型推断**

```typescript
// 优先使用类型推断
const lessonList = ref<Lesson[]>([])  // 明确类型
const count = ref(0)                   // 自动推断为 number
const name = ref('张三')               // 自动推断为 string

// 避免使用 any
// 错误
const data: any = response.data

// 正确
const data: ApiResponse<LessonPlan> = response.data
```

#### 3.2.2 函数定义

```typescript
// 使用箭头函数
const generateLessonPlan = async (params: LessonPlanRequest): Promise<LessonPlan> => {
  const response = await api.generateLessonPlan(params)
  return response.data
}

// 使用函数声明定义方法
function calculatePageTotal(total: number, pageSize: number): number {
  return Math.ceil(total / pageSize)
}

// 使用可选参数和默认参数
function fetchLessons(page: number = 1, pageSize: number = 10): Promise<Lesson[]> {
  return api.getLessons({ page, pageSize })
}
```

#### 3.2.3 导入导出

```typescript
// 正确：按需导入
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import type { LessonPlan, LessonPlanRequest } from '@/types/lesson'

// 正确：命名导入
import { generateLessonPlan as generateApi } from '@/api/lesson'

// 正确：默认导入
import axios from 'axios'

// 正确：导入类型（仅类型）
import type { AxiosInstance } from 'axios'

// 正确：导出
export interface LessonPlan { }
export const generateLessonPlan = async () => { }
export default App
```

#### 3.2.4 禁止使用的模式

```typescript
// 禁止使用 var
// 错误
var count = 0

// 正确
let count = 0  // 可变
const MAX_COUNT = 100  // 不可变

// 禁止使用 any
// 错误
function processData(data: any): any { }

// 正确
function processData(data: LessonPlan): LessonPlan { }

// 禁止使用 ==（使用 ===）
// 错误
if (value == null) { }

// 正确
if (value === null || value === undefined) { }

// 禁止使用 @ts-ignore
// 错误
// @ts-ignore

// 正确：使用 @ts-expect-error 或类型断言
// @ts-expect-error: 已知类型不兼容但不影响功能
```

### 3.3 Python 编码规范

#### 3.3.1 导入规范

```python
# 标准库导入
import os
import sys
from datetime import datetime
from typing import Optional, List, Dict, Any

# 第三方库导入
import httpx
from fastapi import FastAPI, HTTPException
from sqlalchemy import Column, String

# 本地应用导入
from app.core.config import settings
from app.schemas.lesson import LessonPlanRequest
from app.services.lesson_service import lesson_service
```

#### 3.3.2 函数定义

```python
# 使用类型注解
async def generate_lesson_plan(
    subject: str,
    grade: str,
    textbook: str,
    lesson_name: str,
    lesson_type: str = "new"
) -> Dict[str, Any]:
    """生成教案

    Args:
        subject: 学科
        grade: 年级
        textbook: 教材版本
        lesson_name: 课时名称
        lesson_type: 课时类型，默认为 "new"

    Returns:
        包含教案内容的字典

    Raises:
        HTTPException: API调用失败时抛出
    """
    # 函数实现
    pass
```

#### 3.3.3 类定义

```python
class LessonPlanService:
    """教案生成服务类"""

    def __init__(self):
        self.api_key = settings.DEEPSEEK_API_KEY
        self.api_base = settings.DEEPSEEK_BASE_URL

    async def generate_lesson_plan(
        self,
        subject: str,
        grade: str,
        textbook: str,
        lesson_name: str,
        lesson_type: str
    ) -> Dict[str, Any]:
        """调用大模型生成教案"""
        pass
```

#### 3.3.4 命名规范

```python
# 变量命名（蛇形命名）
lesson_plan = {}
lesson_list = []
max_retry_count = 3

# 常量命名（全大写蛇形）
API_BASE_URL = "https://api.deepseek.com/v1"
MAX_PAGE_SIZE = 100
DEFAULT_TIMEOUT = 30

# 类命名（大驼峰）
class LessonPlanService:
    pass

class UserManager:
    pass

# 函数命名（蛇形）
def generate_lesson_plan():
    pass

def get_lesson_history():
    pass
```

***

## 4. 前端开发规范

### 4.1 目录结构规范

```
frontend/
├── src/
│   ├── api/                    # API 接口层
│   │   ├── index.ts           # axios 实例
│   │   ├── lesson.ts          # 教案相关接口
│   │   ├── exercise.ts        # 习题相关接口
│   │   └── types.ts           # API 响应类型
│   │
│   ├── assets/                 # 静态资源
│   │   ├── styles/            # 全局样式
│   │   │   ├── variables.scss
│   │   │   └── index.scss
│   │   └── images/            # 图片资源
│   │
│   ├── components/            # 公共组件
│   │   ├── common/            # 通用组件
│   │   │   ├── Loading.vue
│   │   │   └── Empty.vue
│   │   └── business/          # 业务组件
│   │       └── LessonCard.vue
│   │
│   ├── composables/           # 组合式函数
│   │   ├── useLesson.ts
│   │   └── usePagination.ts
│   │
│   ├── router/                # 路由配置
│   │   └── index.ts
│   │
│   ├── stores/                # Pinia 状态管理
│   │   ├── index.ts
│   │   ├── lesson.ts
│   │   └── user.ts
│   │
│   ├── types/                 # TypeScript 类型定义
│   │   ├── lesson.ts
│   │   ├── user.ts
│   │   └── index.ts
│   │
│   ├── utils/                 # 工具函数
│   │   ├── format.ts          # 格式化函数
│   │   └── validation.ts      # 验证函数
│   │
│   ├── views/                 # 页面组件
│   │   ├── HomeView.vue
│   │   ├── lesson/
│   │   │   ├── LessonPlan.vue
│   │   │   └── LessonHistory.vue
│   │   └── exercise/
│   │       └── ExerciseList.vue
│   │
│   ├── App.vue
│   └── main.ts
│
├── index.html
├── vite.config.ts
├── tsconfig.json
└── package.json
```

### 4.2 组件规范

#### 4.2.1 组件文件命名

- 使用大驼峰（PascalCase）
- 组件名称应包含功能描述
- 基础组件以 Common 或 Base 开头

```typescript
// 正确
LessonPlan.vue
LessonHistory.vue
CommonButton.vue
BaseCard.vue

// 错误
lesson-plan.vue     // 蛇形
lessonPlan.vue      // 小驼峰
btn.vue             // 缩写
```

#### 4.2.2 组件结构规范

```vue
<template>
  <!-- 模板内容 -->
  <div class="lesson-plan-page">
    <el-card class="form-card">
      <template #header>
        <h2>教案生成</h2>
      </template>
      <!-- 表单内容 -->
    </el-card>
  </div>
</template>

<script setup lang="ts">
// 1. 导入
import { ref, reactive, computed } from 'vue'
import { ElMessage } from 'element-plus'
import type { LessonPlan, LessonPlanRequest } from '@/types/lesson'
import { generateLessonPlan as generateApi } from '@/api/lesson'

// 2. 类型定义（组件特有类型放这里）
interface Props {
  id?: string
  title?: string
}

interface Emits {
  (e: 'success'): void
  (e: 'cancel'): void
}

// 3. Props 和 Emits
const props = withDefaults(defineProps<Props>(), {
  id: '',
  title: '默认标题'
})

const emit = defineEmits<Emits>()

// 4. 响应式状态
const form = reactive<LessonPlanRequest>({
  subject: '',
  grade: '',
  lessonName: ''
})

const loading = ref(false)

// 5. 计算属性
const isValid = computed(() => {
  return form.subject && form.grade && form.lessonName
})

// 6. 方法
const handleSubmit = async () => {
  if (!isValid.value) {
    ElMessage.warning('请填写完整信息')
    return
  }
  loading.value = true
  try {
    const response = await generateApi(form)
    emit('success', response.data)
  } catch (error) {
    ElMessage.error('操作失败')
  } finally {
    loading.value = false
  }
}

// 7. 生命周期
import { onMounted, onUnmounted } from 'vue'

onMounted(() => {
  console.log('组件挂载')
})

onUnmounted(() => {
  console.log('组件卸载')
})
</script>

<style scoped>
/* 组件样式 */
.lesson-plan-page {
  padding: 20px;
}

.form-card {
  margin-bottom: 20px;
}
</style>
```

#### 4.2.3 Props 定义规范

```typescript
// 使用 withDefaults 定义默认值
const props = withDefaults(defineProps<{
  title: string
  type?: 'primary' | 'success' | 'warning' | 'danger'
  disabled?: boolean
}>(), {
  title: '',
  type: 'primary',
  disabled: false
})

// 使用类型定义
interface ButtonProps {
  title: string
  type?: 'primary' | 'success' | 'warning' | 'danger'
  disabled?: boolean
}

const props = withDefaults(defineProps<ButtonProps>(), {
  title: '',
  type: 'primary',
  disabled: false
})
```

### 4.3 样式规范

#### 4.3.1 CSS 命名规范

- 使用小写字母加连字符（kebab-case）
- 使用 BEM 命名规范或简化的 BEM
- 组件内样式使用 `scoped`

```vue
<template>
  <div class="lesson-plan-page">
    <el-card class="lesson-plan-page__form-card">
      <h2 class="lesson-plan-page__title">教案生成</h2>
      <el-button class="lesson-plan-page__submit-btn">
        提交
      </el-button>
    </el-card>
  </div>
</template>

<style scoped>
.lesson-plan-page {
  padding: 20px;

  &__form-card {
    margin-bottom: 20px;
  }

  &__title {
    font-size: 22px;
    color: #303133;
    margin-bottom: 16px;
  }

  &__submit-btn {
    width: 100%;
  }
}
</style>
```

#### 4.3.2 样式顺序

```css
/* 按以下顺序书写 */
.element {
  /* 1. 定位 */
  position: absolute;
  top: 0;
  left: 0;

  /* 2. 盒模型 */
  width: 100%;
  height: 100%;
  padding: 20px;
  margin: 10px;
  box-sizing: border-box;

  /* 3. 边框与背景 */
  border: 1px solid #E4E7ED;
  background-color: #FFFFFF;

  /* 4. 文字样式 */
  font-family: 'Source Han Sans CN', 'Microsoft YaHei', sans-serif;
  font-size: 14px;
  line-height: 1.6;
  color: #606266;

  /* 5. 其他属性 */
  opacity: 1;
  transition: all 0.3s ease;

  /* 6. 状态 */
  &:hover {
    background-color: #F5F7FA;
  }

  &:active {
    background-color: #E4E7ED;
  }
}
```

### 4.4 API 请求规范

#### 4.4.1 axios 实例配置

```typescript
// src/api/index.ts
import axios, { AxiosInstance, AxiosRequestConfig, AxiosResponse } from 'axios'
import { ElMessage } from 'element-plus'

const defaultConfig: AxiosRequestConfig = {
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json'
  }
}

const createAxiosInstance = (config: AxiosRequestConfig = {}): AxiosInstance => {
  const instance = axios.create({
    ...defaultConfig,
    ...config
  })

  // 请求拦截器
  instance.interceptors.request.use(
    (config) => {
      // 添加认证 Token
      const token = localStorage.getItem('token')
      if (token) {
        config.headers.Authorization = `Bearer ${token}`
      }
      return config
    },
    (error) => {
      return Promise.reject(error)
    }
  )

  // 响应拦截器
  instance.interceptors.response.use(
    (response: AxiosResponse) => {
      // 处理文件下载（blob 类型响应）
      if (response.config.responseType === 'blob') {
        return response
      }
      return response.data
    },
    (error) => {
      // 统一错误处理
      const message = error.response?.data?.message || error.message || '请求失败'
      ElMessage.error(message)
      return Promise.reject(error)
    }
  )

  return instance
}

export const request = createAxiosInstance()
export default request
```

#### 4.4.2 blob 类型响应处理

```typescript
// 导出文件等 blob 类型响应需要在拦截器中特殊处理
// 否则会尝试将 blob 解析为 JSON 导致报错

// 前端 API 定义
export const exportLessonPlan = (id: string) => {
  return request.get(`/api/lesson/export/${id}`, {
    responseType: 'blob'
  })
}

// 前端调用处
const handleExport = async (row: any) => {
  const res = await exportLessonPlan(row.id)
  const blob = new Blob([res.data], { 
    type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' 
  })
  const url = window.URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = `教案_${row.title}.docx`
  link.click()
  window.URL.revokeObjectURL(url)
}

```typescript
// src/api/lesson.ts
import request from './request'
import type { LessonPlan, LessonPlanRequest } from '@/types/lesson'

export const generateLessonPlan = (data: LessonPlanRequest) => {
  return request.post<{ data: LessonPlan }>('/api/lesson/generate', data)
}

export const getLessonHistory = (params: { page: number; size: number }) => {
  return request.get<{ data: LessonPlan[]; total: number }>('/api/lesson/history', {
    params
  })
}

export const getLessonDetail = (id: string) => {
  return request.get<{ data: LessonPlan }>(`/api/lesson/${id}`)
}

export const deleteLesson = (id: string) => {
  return request.delete<{ message: string }>(`/api/lesson/${id}`)
}

export const exportLessonPlan = (id: string, format: 'word' | 'pdf') => {
  return request.get(`/api/lesson/export/${id}`, {
    params: { format },
    responseType: 'blob'
  })
}
```

***

## 5. 后端开发规范

### 5.1 目录结构规范

```
backend/
├── app/
│   ├── api/                    # API 路由
│   │   ├── __init__.py
│   │   ├── lesson.py           # 教案相关路由
│   │   ├── exercise.py         # 习题相关路由
│   │   └── health.py          # 健康检查路由
│   │
│   ├── core/                   # 核心配置
│   │   ├── __init__.py
│   │   ├── config.py          # 配置管理
│   │   └── security.py        # 安全相关
│   │
│   ├── models/                 # 数据模型
│   │   ├── __init__.py
│   │   ├── lesson.py         # 教案模型
│   │   └── exercise.py       # 习题模型
│   │
│   ├── schemas/               # Pydantic 模型
│   │   ├── __init__.py
│   │   ├── lesson.py         # 教案请求/响应模型
│   │   └── common.py         # 通用模型
│   │
│   ├── services/              # 业务逻辑
│   │   ├── __init__.py
│   │   ├── lesson_service.py
│   │   └── llm_service.py    # 大模型服务
│   │
│   ├── utils/                 # 工具函数
│   │   ├── __init__.py
│   │   └── helpers.py
│   │
│   └── __init__.py
│
├── data/                      # 数据存储
│   └── lessons.db
│
├── main.py                    # 应用入口
├── requirements.txt
└── .env.example
```

### 5.2 API 设计规范

#### 5.2.1 RESTful 规范

| 方法     | 用途   | 示例                        |
| ------ | ---- | ------------------------- |
| GET    | 获取资源 | GET /api/lesson/history   |
| POST   | 创建资源 | POST /api/lesson/generate |
| PUT    | 更新资源 | PUT /api/lesson/:id       |
| DELETE | 删除资源 | DELETE /api/lesson/:id    |

#### 5.2.2 文件下载 API

```python
# 文件下载 API 需要注意中文文件名编码问题
from fastapi.responses import StreamingResponse
import urllib.parse

@router.get("/export/{exercise_id}")
async def export_exercise(exercise_id: str, db: AsyncSession = Depends(get_db)):
    try:
        # 必须先从数据库获取实体对象
        homework = await homework_service.get_homework(db, homework_id)
        if not homework:
            raise HTTPException(status_code=404, detail="作业不存在")
        
        from docx import Document
        import io
        
        doc = Document()
        
        # 使用正确的属性名（从数据库模型获取）
        # 错误：homework.total_score
        # 正确：homework.score
        if homework.score:
            doc.add_paragraph(f"得分：{homework.score}/{homework.full_score or 100}")
        
        # 处理可能为 None 的属性
        student_name = homework.student_name or '未知'
        created_at_str = homework.created_at.strftime('%Y-%m-%d %H:%M:%S') if homework.created_at else '未知'
        
        doc.add_paragraph(f"学生：{student_name}")
        doc.add_paragraph(f"时间：{created_at_str}")
        
        buffer = io.BytesIO()
        doc.save(buffer)
        buffer.seek(0)
        
        filename = f"作业报告_{student_name}.docx"
        encoded_filename = urllib.parse.quote(filename)
        
        return StreamingResponse(
            iter([buffer.getvalue()]),
            media_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            headers={
                "Content-Disposition": f"attachment; filename={encoded_filename}; filename*=UTF-8''{encoded_filename}"
            }
        )
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"导出失败: {str(e)}")
```

**注意事项：**
- 中文文件名必须使用 URL 编码，否则可能导致 500 错误
- 使用 `filename*=UTF-8''` 语法提供 UTF-8 文件名
- `media_type` 需要根据文件类型正确设置
- 必须先从数据库获取实体对象，才能访问其属性（如 `homework.score` 而非 `homework.total_score`）
- 对可能为 None 的属性使用 `or` 运算符提供默认值，如 `homework.student_name or '未知'`
- 添加 try-except 包装整个函数体，以便捕获并记录详细错误信息

#### 5.2.3 API 路由定义

```python
# app/api/lesson.py
from fastapi import APIRouter, HTTPException, Depends, Query
from typing import Optional
from app.schemas.lesson import LessonPlanRequest, LessonPlanResponse
from app.services.lesson_service import lesson_service

router = APIRouter()

@router.post("/generate", response_model=LessonPlanResponse)
async def generate_lesson_plan(request: LessonPlanRequest):
    """生成教案

    Args:
        request: 教案生成请求参数

    Returns:
        生成的教案内容

    Raises:
        HTTPException: 生成失败时抛出
    """
    try:
        result = await lesson_service.generate_lesson_plan(
            subject=request.subject,
            grade=request.grade,
            textbook=request.textbook,
            lesson_name=request.lesson_name,
            lesson_type=request.lesson_type
        )

        lesson_id = f"lesson_{int(datetime.now().timestamp())}"

        return LessonPlanResponse(
            id=lesson_id,
            objectives=result.get("objectives", {}),
            key_points=result.get("keyPoints", []),
            difficult_points=result.get("difficultPoints", []),
            process=result.get("process", {}),
            blackboard=result.get("blackboard", ""),
            created_at=datetime.now().isoformat()
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history")
async def get_lesson_history(
    page: int = Query(1, ge=1, description="页码"),
    size: int = Query(10, ge=1, le=100, description="每页数量")
):
    """获取教案历史列表"""
    # 实现逻辑
    return {
        "data": [],
        "total": 0,
        "page": page,
        "size": size
    }

@router.get("/{lesson_id}")
async def get_lesson_detail(lesson_id: str):
    """获取教案详情"""
    # 实现逻辑
    pass

@router.delete("/{lesson_id}")
async def delete_lesson(lesson_id: str):
    """删除教案"""
    # 实现逻辑
    return {"message": "删除成功"}
```

#### 5.2.4 请求/响应模型

```python
# app/schemas/lesson.py
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

class LessonPlanRequest(BaseModel):
    """教案生成请求模型"""
    subject: str = Field(..., description="学科", examples=["语文"])
    grade: str = Field(..., description="年级", examples=["三年级"])
    textbook: str = Field(default="人教版", description="教材版本")
    chapter: Optional[str] = Field(default="", description="章节")
    lesson_name: str = Field(..., description="课时名称")
    lesson_type: str = Field(default="new", description="课时类型")

    class Config:
        json_schema_extra = {
            "example": {
                "subject": "语文",
                "grade": "三年级",
                "textbook": "人教版",
                "lesson_name": "荷花",
                "lesson_type": "new"
            }
        }

class TeachingObjective(BaseModel):
    """教学目标"""
    knowledge: str = Field(..., description="知识与技能")
    process: str = Field(..., description="过程与方法")
    attitude: str = Field(..., description="情感态度与价值观")

class LessonPlanResponse(BaseModel):
    """教案响应模型"""
    id: str = Field(..., description="教案ID")
    objectives: dict = Field(..., description="教学目标")
    key_points: List[str] = Field(default_factory=list, description="教学重点")
    difficult_points: List[str] = Field(default_factory=list, description="教学难点")
    process: dict = Field(default_factory=dict, description="教学过程")
    blackboard: str = Field(default="", description="板书设计")
    created_at: str = Field(..., description="创建时间")
```

### 5.3 数据库操作规范

#### 5.3.1 模型定义

```python
# app/models/lesson.py
from sqlalchemy import Column, String, Text, DateTime, Integer, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class LessonPlan(Base):
    """教案数据模型"""
    __tablename__ = "lesson_plans"

    id = Column(String, primary_key=True)
    subject = Column(String(50), nullable=False, index=True)
    grade = Column(String(50), nullable=False, index=True)
    textbook = Column(String(50))
    chapter = Column(String(100))
    lesson_name = Column(String(200), nullable=False)
    lesson_type = Column(String(20))

    objectives = Column(JSON)
    key_points = Column(JSON)
    difficult_points = Column(JSON)
    process = Column(JSON)
    blackboard = Column(Text)

    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)

    def __repr__(self):
        return f"<LessonPlan {self.lesson_name}>"

    def to_dict(self):
        """转换为字典"""
        return {
            "id": self.id,
            "subject": self.subject,
            "grade": self.grade,
            "textbook": self.textbook,
            "lesson_name": self.lesson_name,
            "objectives": self.objectives,
            "key_points": self.key_points,
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
```

#### 5.3.2 数据库操作

```python
# 正确：使用异步操作
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker

engine = create_async_engine(settings.DATABASE_URL, echo=True)
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def get_lessons(skip: int = 0, limit: int = 10):
    async with async_session() as session:
        result = await session.execute(
            select(LessonPlan).offset(skip).limit(limit)
        )
        lessons = result.scalars().all()
        return [lesson.to_dict() for lesson in lessons]

# 正确：使用依赖注入
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

async def get_db():
    async with async_session() as session:
        yield session

@router.get("/history")
async def get_lesson_history(
    db: AsyncSession = Depends(get_db),
    page: int = 1,
    size: int = 10
):
    # 使用 db 进行查询
    pass
```

***

## 6. UI 实现标准

### 6.1 色彩使用规范

#### 6.1.1 主色调使用

主色调 `#409EFF`（晴空蓝）应用于以下场景：

- 主要操作按钮（提交、生成、确认）
- 链接文字
- 选中状态高亮
- 重要图标

```vue
<template>
  <!-- 主要按钮 -->
  <el-button type="primary">确认</el-button>

  <!-- 链接 -->
  <el-link type="primary">查看详情</el-link>

  <!-- 选中状态 -->
  <el-menu :default-active="activeIndex" background-color="#409EFF">
  </el-menu>
</template>
```

#### 6.1.2 功能色使用规范

| 场景   | 颜色      | CSS变量           |
| ---- | ------- | --------------- |
| 成功状态 | #67C23A | --color-success |
| 警告状态 | #E6A23C | --color-warning |
| 错误状态 | #F56C6C | --color-danger  |
| 信息提示 | #909399 | --color-info    |

```vue
<template>
  <!-- 成功提示 -->
  <el-alert type="success" title="操作成功" show-icon />

  <!-- 警告提示 -->
  <el-alert type="warning" title="请填写完整信息" show-icon />

  <!-- 错误提示 -->
  <el-alert type="error" title="操作失败" show-icon />
</template>
```

#### 6.1.3 背景色使用规范

| 用途   | 颜色      | CSS变量                |
| ---- | ------- | -------------------- |
| 页面背景 | #FAFBFC | --color-bg-page      |
| 卡片背景 | #FFFFFF | --color-bg-card      |
| 次级背景 | #F5F7FA | --color-bg-secondary |
| 边框   | #E4E7ED | --color-border       |

```vue
<template>
  <div class="page-container">
    <el-card class="content-card">
      <!-- 卡片内容 -->
    </el-card>
  </div>
</template>

<style scoped>
.page-container {
  background-color: #FAFBFC;
  min-height: 100vh;
  padding: 20px;
}

.content-card {
  background-color: #FFFFFF;
  border-radius: 8px;
}
</style>
```

### 6.2 排版规范

#### 6.2.1 字体层级

```css
:root {
  /* 标题层级 */
  --font-size-h1: 28px;
  --font-size-h2: 22px;
  --font-size-h3: 18px;
  --font-size-h4: 16px;

  /* 正文字体 */
  --font-size-body: 14px;
  --font-size-small: 13px;
  --font-size-tiny: 12px;

  /* 行高 */
  --line-height-tight: 1.4;
  --line-height-normal: 1.6;
  --line-height-relaxed: 1.8;
}

/* 标题样式 */
h1, .h1 {
  font-size: var(--font-size-h1);
  font-weight: 600;
  line-height: var(--line-height-tight);
  color: #303133;
}

h2, .h2 {
  font-size: var(--font-size-h2);
  font-weight: 600;
  line-height: var(--line-height-tight);
  color: #303133;
}

/* 正文样式 */
body, .body-text {
  font-size: var(--font-size-body);
  line-height: var(--line-height-normal);
  color: #606266;
}
```

#### 6.2.2 间距系统

```css
:root {
  /* 基础间距（8的倍数） */
  --spacing-xs: 4px;
  --spacing-sm: 8px;
  --spacing-md: 16px;
  --spacing-lg: 24px;
  --spacing-xl: 32px;
  --spacing-xxl: 48px;
}

/* 使用示例 */
.card {
  padding: var(--spacing-lg);
  margin-bottom: var(--spacing-md);
}

.form-item {
  margin-bottom: var(--spacing-lg);
}

.button-group {
  gap: var(--spacing-sm);
}
```

### 6.3 组件使用规范

#### 6.3.1 按钮使用规范

```vue
<template>
  <!-- 主要操作：使用主要按钮 -->
  <el-button type="primary" @click="handleSubmit">
    生成教案
  </el-button>

  <!-- 次要操作：使用次要按钮 -->
  <el-button @click="handleCancel">
    取消
  </el-button>

  <!-- 危险操作：使用警告按钮 -->
  <el-button type="danger" @click="handleDelete">
    删除
  </el-button>

  <!-- 文字按钮：用于辅助操作 -->
  <el-button type="text" @click="handleEdit">
    编辑
  </el-button>
</template>
```

#### 6.3.2 表单组件规范

```vue
<template>
  <el-form
    ref="formRef"
    :model="form"
    :rules="rules"
    label-width="100px"
    label-position="left"
  >
    <!-- 必填项标注 -->
    <el-form-item label="学科" prop="subject">
      <el-select v-model="form.subject" placeholder="请选择学科">
        <el-option label="语文" value="语文" />
      </el-select>
    </el-form-item>

    <!-- 选填项标注 -->
    <el-form-item label="章节" prop="chapter">
      <el-input v-model="form.chapter" placeholder="请输入章节（选填）" />
    </el-form-item>

    <!-- 验证规则 -->
    <el-form-item label="课时名称" prop="lessonName">
      <el-input
        v-model="form.lessonName"
        placeholder="请输入课时名称"
        maxlength="100"
        show-word-limit
      />
    </el-form-item>
  </el-form>
</template>

<script setup lang="ts">
import { reactive, ref } from 'vue'
import type { FormInstance, FormRules } from 'element-plus'

const formRef = ref<FormInstance>()
const form = reactive({
  subject: '',
  chapter: '',
  lessonName: ''
})

const rules: FormRules = {
  subject: [
    { required: true, message: '请选择学科', trigger: 'change' }
  ],
  lessonName: [
    { required: true, message: '请输入课时名称', trigger: 'blur' },
    { min: 2, max: 100, message: '长度在 2 到 100 个字符', trigger: 'blur' }
  ]
}
</script>
```

#### 6.3.3 卡片组件规范

```vue
<template>
  <!-- 基础卡片 -->
  <el-card>
    <template #header>
      <div class="card-header">
        <span>卡片标题</span>
        <el-button type="primary" size="small">操作</el-button>
      </div>
    </template>
    卡片内容
  </el-card>

  <!-- 带阴影的卡片 -->
  <el-card shadow="hover">
    悬停时显示阴影
  </el-card>
</template>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
```

### 6.4 响应式规范

#### 6.4.1 断点设置

```css
:root {
  /* 移动端断点 */
  --breakpoint-sm: 768px;
  /* 平板端断点 */
  --breakpoint-md: 1024px;
  /* 桌面端断点 */
  --breakpoint-lg: 1280px;
}

/* 移动端样式 */
@media (max-width: 767px) {
  .container {
    padding: 12px;
  }

  .form-row {
    flex-direction: column;
  }
}

/* 平板端样式 */
@media (min-width: 768px) and (max-width: 1023px) {
  .container {
    padding: 16px;
  }
}

/* 桌面端样式 */
@media (min-width: 1024px) {
  .container {
    padding: 20px;
    max-width: 1200px;
    margin: 0 auto;
  }
}
```

#### 6.4.2 响应式布局示例

```vue
<template>
  <div class="lesson-form">
    <!-- 响应式网格 -->
    <el-row :gutter="20">
      <el-col :xs="24" :sm="12" :md="12" :lg="8">
        <el-form-item label="学科">
          <el-select v-model="form.subject">
            <!-- 选项 -->
          </el-select>
        </el-form-item>
      </el-col>

      <el-col :xs="24" :sm="12" :md="12" :lg="8">
        <el-form-item label="年级">
          <el-select v-model="form.grade">
            <!-- 选项 -->
          </el-select>
        </el-form-item>
      </el-col>

      <el-col :xs="24" :sm="24" :md="24" :lg="8">
        <el-form-item label="课时名称">
          <el-input v-model="form.lessonName" />
        </el-form-item>
      </el-col>
    </el-row>
  </div>
</template>
```

***

## 7. 文件与命名规范

### 7.1 文件命名规范

| 文件类型          | 命名规范   | 示例              |
| ------------- | ------ | --------------- |
| Vue 组件        | 大驼峰    | LessonPlan.vue  |
| TypeScript 类型 | 小写加下划线 | lesson\_type.ts |
| 样式文件          | 小写加连字符 | variables.scss  |
| 配置文件          | 小写     | vite.config.ts  |
| API 文件        | 小写加下划线 | lesson\_api.ts  |
| 工具函数          | 小写加下划线 | format\_date.ts |

### 7.2 目录命名规范

```
// 正确
src/
├── api/
├── components/
├── views/
├── router/
└── stores/

// 错误
src/
├── API/          // 大写
├── Components/   // 大写
├── Views/        // 大写
├── Router/       // 大写
└── Store/        // 大写
```

### 7.3 Git 提交信息规范

```
// 格式
<类型>(<范围>): <描述>

// 示例
feat(lesson): 添加教案生成功能
fix(api): 修复超时问题
docs(readme): 更新文档
style(form): 调整表单样式
refactor(lesson): 重构教案服务
test(lesson): 添加单元测试
chore(deps): 更新依赖
```

***

## 8. 注释与文档规范

### 8.1 代码注释规范

#### 8.1.1 函数注释

```typescript
/**
 * 生成教案
 * @param params - 教案请求参数
 * @returns 生成的教学内容
 * @throws Error 生成失败时抛出异常
 */
const generateLessonPlan = async (params: LessonPlanRequest) => {
  // 实现
}
```

```python
def generate_lesson_plan(
    subject: str,
    grade: str,
    lesson_name: str
) -> Dict[str, Any]:
    """生成教案

    Args:
        subject: 学科
        grade: 年级
        lesson_name: 课时名称

    Returns:
        包含教案内容的字典

    Raises:
        HTTPException: 生成失败时抛出
    """
    pass
```

#### 8.1.2 复杂逻辑注释

```typescript
// 处理分页逻辑
// 1. 计算偏移量：(page - 1) * pageSize
// 2. 获取数据
// 3. 计算总页数：Math.ceil(total / pageSize)
const offset = (page - 1) * pageSize
const data = await fetchData(offset, pageSize)
const totalPages = Math.ceil(total / pageSize)
```

#### 8.1.3 TODO 注释

```typescript
// TODO: 添加缓存机制
// TODO: 支持离线模式
// FIXME: 处理大文件上传时的内存溢出问题
```

### 8.2 禁止的注释

```typescript
// 禁止：无意义的注释
// 这是变量
const count = 0

// 禁止：注释掉的代码
// const data = await fetch()

// 禁止：解释明显的事情
// 遍历数组
for (const item of list) { }
```

***

## 9. 版本控制规范

### 9.1 分支管理

| 分支      | 用途    | 命名规范        |
| ------- | ----- | ----------- |
| main    | 生产环境  | main        |
| develop | 开发环境  | develop     |
| feature | 新功能   | feature/功能名 |
| bugfix  | Bug修复 | bugfix/问题描述 |
| hotfix  | 紧急修复  | hotfix/问题描述 |

### 9.2 工作流程

```
1. 从 develop 创建功能分支
   git checkout -b feature/lesson生成

2. 开发并提交
   git add .
   git commit -m "feat(lesson): 添加教案生成功能"

3. 推送分支
   git push origin feature/lesson生成

4. 创建 Pull Request
   - 描述功能或修复内容
   - 关联相关 issues
   - 申请代码审查

5. 合并后删除分支
   git branch -d feature/lesson生成
```

***

## 10. 安全规范

### 10.1 前后端安全

```typescript
// 前端：敏感信息存储
// 错误：存储在 localStorage
localStorage.setItem('token', response.token)

// 正确：使用 cookie 或内存存储
// 或使用加密的存储方案
```

```python
# 后端：防止 SQL 注入
# 错误：使用字符串拼接
query = f"SELECT * FROM users WHERE id = {user_id}"

# 正确：使用参数化查询
result = await session.execute(
    select(User).where(User.id == user_id)
)
```

### 10.2 敏感信息处理

```typescript
// 禁止在代码中硬编码密钥
// 错误
const API_KEY = 'sk-xxxxxx'

// 正确：从环境变量读取
const API_KEY = import.meta.env.VITE_API_KEY

// 错误：控制台输出敏感信息
console.log('Token:', token)

// 正确：日志脱敏
console.log('User logged in')
```

```python
# 禁止在代码中硬编码密钥
# 错误
API_KEY = "sk-xxxxxx"

# 正确：从环境变量读取
API_KEY = settings.DEEPSEEK_API_KEY

# 禁止日志输出敏感信息
# 错误
logger.info(f"Password: {password}")

# 正确
logger.info("Password reset requested")
```

***

## 11. 性能规范

### 11.1 前端性能

```typescript
// 1. 组件懒加载
const LessonPlan = defineAsyncComponent(() =>
  import('@/views/lesson/LessonPlan.vue')
)

// 2. 图片懒加载
<img v-lazy="imageUrl" />

// 3. 列表虚拟滚动
<el-virtual-list :data="largeList" />

// 4. 防抖/节流
import { debounce, throttle } from '@/utils/performance'

const handleSearch = debounce((query: string) => {
  // 搜索逻辑
}, 300)
```

### 11.2 后端性能

```python
# 1. 使用异步处理
from fastapi import FastAPI
import asyncio

@app.get("/generate")
async def generate_content():
    # 使用 async/await
    result = await generate()
    return result

# 2. 添加缓存
from functools import lru_cache

@lru_cache(maxsize=100)
def get_curriculum(subject: str, grade: str):
    """缓存课程标准数据"""
    pass

# 3. 数据库索引
class LessonPlan(Base):
    subject = Column(String, index=True)  # 添加索引
    grade = Column(String, index=True)
```

***

## 附录

### 附录 A：VS Code 推荐配置

```json
{
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "editor.codeActionsOnSave": {
    "source.fixAll.eslint": "explicit"
  },
  "editor.tabSize": 2,
  "editor.insertSpaces": true,
  "files.associations": {
    "*.vue": "vue"
  },
  "[typescript]": {
    "editor.defaultFormatter": "esbenp.prettier-vscode"
  },
  "[python]": {
    "editor.defaultFormatter": "ms-python.black-formatter"
  }
}
```

### 附录 B：ESLint 配置

```javascript
// .eslintrc.cjs
module.exports = {
  extends: [
    'plugin:vue/vue3-recommended',
    '@vue/typescript/recommended',
    'prettier'
  ],
  rules: {
    'vue/multi-word-component-names': 'off',
    '@typescript-eslint/no-explicit-any': 'warn',
    '@typescript-eslint/no-unused-vars': ['error', { argsIgnorePattern: '^_' }]
  }
}
```

### 附录 C：Prettier 配置

```javascript
// .prettierrc
{
  "semi": false,
  "singleQuote": true,
  "printWidth": 100,
  "tabWidth": 2,
  "useTabs": false,
  "trailingComma": "none",
  "bracketSpacing": true,
  "arrowParens": "avoid"
}
```

### 附录 D：Git Hooks 配置

```json
// package.json
{
  "husky": {
    "hooks": {
      "pre-commit": "lint-staged",
      "commit-msg": "commitlint -E HUSKY_GIT_PARAMS"
    }
  },
  "lint-staged": {
    "*.{ts,vue}": ["eslint --fix", "prettier --write"],
    "*.{css,scss}": ["stylelint --fix"]
  }
}
```

***

## 修订历史

| 版本    | 日期         | 描述   |
| ----- | ---------- | ---- |
| 1.0.0 | 2026-04-25 | 初始版本 |

