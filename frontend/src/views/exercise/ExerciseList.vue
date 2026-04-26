<template>
  <div class="exercise-page">
    <div class="page-header">
      <div class="header-content">
        <div class="header-icon-wrapper">
          <el-icon :size="28"><DocumentCopy /></el-icon>
        </div>
        <div class="header-text">
          <h1 class="page-title">练习题生成</h1>
          <p class="page-description">输入知识点信息，AI智能生成多样化练习题</p>
        </div>
      </div>
      <div class="header-decoration"></div>
    </div>

    <div class="content-grid">
      <el-card class="form-card" shadow="never">
        <template #header>
          <div class="card-header">
            <div class="header-left">
              <el-icon class="header-icon"><EditPen /></el-icon>
              <span>填写练习题信息</span>
            </div>
            <el-tag type="info" effect="plain" size="small">AI 智能生成</el-tag>
          </div>
        </template>

        <el-form :model="form" label-position="top" class="exercise-form">
          <el-row :gutter="20">
            <el-col :xs="24" :sm="12">
              <el-form-item label="学科" required>
                <el-select v-model="form.subject" placeholder="请选择学科" style="width: 100%" class="custom-select">
                  <el-option v-for="subject in subjects" :key="subject.value" :label="subject.label" :value="subject.value">
                    <div class="subject-option">
                      <span class="subject-icon">{{ subject.icon }}</span>
                      <span>{{ subject.label }}</span>
                    </div>
                  </el-option>
                </el-select>
              </el-form-item>
            </el-col>
            <el-col :xs="24" :sm="12">
              <el-form-item label="年级" required>
                <el-select v-model="form.grade" placeholder="请选择年级" style="width: 100%" class="custom-select">
                  <el-optgroup label="小学">
                    <el-option v-for="item in primaryGrades" :key="item" :label="item" :value="item" />
                  </el-optgroup>
                  <el-optgroup label="初中">
                    <el-option v-for="item in middleGrades" :key="item" :label="item" :value="item" />
                  </el-optgroup>
                  <el-optgroup label="高中">
                    <el-option v-for="item in highGrades" :key="item" :label="item" :value="item" />
                  </el-optgroup>
                </el-select>
              </el-form-item>
            </el-col>
          </el-row>

          <el-form-item label="知识点">
            <el-input 
              v-model="form.knowledge" 
              placeholder="请输入要练习的知识点，如：勾股定理、分数加减法" 
              maxlength="50"
              show-word-limit
              class="custom-input"
            />
          </el-form-item>

          <el-row :gutter="20">
            <el-col :xs="24" :sm="12">
              <el-form-item label="题目数量">
                <div class="count-display">
                  <span class="count-number">{{ form.count }}</span>
                  <span class="count-unit">道题</span>
                </div>
                <el-slider v-model="form.count" :min="3" :max="20" :show-tooltip="false" class="count-slider" />
                <div class="count-marks">
                  <span>3</span>
                  <span>10</span>
                  <span>20</span>
                </div>
              </el-form-item>
            </el-col>
            <el-col :xs="24" :sm="12">
              <el-form-item label="难度选择">
                <el-radio-group v-model="form.difficulty" class="difficulty-group">
                  <el-radio-button label="easy">
                    <el-icon><Sunny /></el-icon>
                    <span>基础</span>
                  </el-radio-button>
                  <el-radio-button label="medium">
                    <el-icon><Cloudy /></el-icon>
                    <span>中等</span>
                  </el-radio-button>
                  <el-radio-button label="hard">
                    <el-icon><Moon /></el-icon>
                    <span>困难</span>
                  </el-radio-button>
                </el-radio-group>
              </el-form-item>
            </el-col>
          </el-row>

          <el-form-item label="题目类型">
            <div class="type-grid">
              <div 
                v-for="type in exerciseTypes" 
                :key="type.value"
                class="type-card"
                :class="{ active: form.types.includes(type.value) }"
                @click="toggleType(type.value)"
              >
                <el-icon :size="24"><component :is="type.icon" /></el-icon>
                <span class="type-name">{{ type.label }}</span>
                <div class="type-check" v-if="form.types.includes(type.value)">
                  <el-icon><Check /></el-icon>
                </div>
              </div>
            </div>
          </el-form-item>

          <el-form-item class="submit-item">
            <el-button
              type="primary"
              :loading="loading"
              @click="handleGenerate"
              class="generate-btn"
              size="large"
            >
              <el-icon v-if="!loading"><MagicStick /></el-icon>
              <span>{{ loading ? 'AI 正在生成中...' : '开始生成练习题' }}</span>
            </el-button>
          </el-form-item>
        </el-form>
      </el-card>

      <div class="result-section">
        <transition name="fade-slide" mode="out-in">
          <div v-if="loading" class="loading-container">
            <div class="loading-card">
              <div class="loading-animation">
                <div class="loading-ring"></div>
                <el-icon :size="40" class="loading-icon"><DocumentCopy /></el-icon>
              </div>
              <h3 class="loading-title">AI 正在精心设计练习题</h3>
              <el-progress 
                :percentage="loadingProgress" 
                :stroke-width="10"
                :format="() => loadingText"
                class="loading-progress"
              />
              <p class="loading-hint">{{ loadingHint }}</p>
            </div>
          </div>

          <el-empty v-else-if="!exerciseList.length" class="empty-state" :image-size="160">
            <template #description>
              <div class="empty-content">
                <p class="empty-title">准备好练习了吗？</p>
                <p class="empty-desc">填写左侧表单，AI 将为您生成针对性的练习题</p>
              </div>
            </template>
          </el-empty>

          <el-card v-else class="result-card" shadow="never">
            <template #header>
              <div class="result-header">
                <div class="result-title">
                  <div class="success-badge">
                    <el-icon><CircleCheckFilled /></el-icon>
                  </div>
                  <div class="title-text">
                    <span class="title-main">练习题已生成</span>
                    <span class="title-sub">共 {{ exerciseList.length }} 道题</span>
                  </div>
                </div>
                <div class="result-actions">
                  <el-button type="primary" plain size="default" @click="handleExport" class="action-btn">
                    <el-icon><Download /></el-icon>
                    导出
                  </el-button>
                  <el-button size="default" @click="handlePreview" class="action-btn">
                    <el-icon><View /></el-icon>
                    预览
                  </el-button>
                </div>
              </div>
            </template>

            <div class="exercise-list">
              <div 
                v-for="(item, index) in exerciseList" 
                :key="index" 
                class="exercise-item"
              >
                <div class="exercise-header">
                  <el-tag size="small" :type="getTypeTag(item.type)" effect="dark">
                    {{ getTypeName(item.type) }}
                  </el-tag>
                  <span class="exercise-number">第 {{ index + 1 }} 题</span>
                </div>
                <div class="exercise-content">
                  <p class="exercise-question">{{ item.question }}</p>
                  
                  <!-- 选择题 -->
                  <div v-if="item.type === 'choice' && item.options" class="exercise-options">
                    <div 
                      v-for="(option, idx) in item.options" 
                      :key="idx"
                      class="option-item"
                      :class="{ correct: item.answer === String.fromCharCode(65 + idx) || item.answer === idx }"
                    >
                      <span class="option-label">{{ String.fromCharCode(65 + idx) }}</span>
                      <span class="option-text">{{ typeof option === 'string' ? option.replace(/^[A-D]\.\s*/, '') : option }}</span>
                      <el-icon v-if="item.answer === String.fromCharCode(65 + idx) || item.answer === idx" class="correct-icon"><CircleCheckFilled /></el-icon>
                    </div>
                  </div>
                  
                  <!-- 填空题 -->
                  <div v-if="item.type === 'fill'" class="fill-answer">
                    <span class="answer-label">正确答案：</span>
                    <span class="answer-content">{{ item.answer }}</span>
                  </div>
                  
                  <!-- 判断题 -->
                  <div v-if="item.type === 'judge'" class="judge-answer">
                    <el-tag :type="item.answer === 'true' || item.answer === true ? 'success' : 'danger'" size="large">
                      {{ item.answer === 'true' || item.answer === true ? '正确' : '错误' }}
                    </el-tag>
                  </div>
                  
                  <!-- 简答题 -->
                  <div v-if="item.type === 'subjective'" class="subjective-answer">
                    <span class="answer-label">参考答案：</span>
                    <div class="answer-content">{{ item.answer }}</div>
                  </div>
                </div>
                <el-collapse class="exercise-analysis" v-if="item.explanation || item.analysis">
                  <el-collapse-item name="analysis">
                    <template #title>
                      <div class="analysis-header">
                        <el-icon><InfoFilled /></el-icon>
                        <span>查看解析</span>
                      </div>
                    </template>
                    <p class="analysis-content">{{ item.explanation || item.analysis }}</p>
                  </el-collapse-item>
                </el-collapse>
              </div>
            </div>
          </el-card>
        </transition>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import {
  EditPen, DocumentCopy, MagicStick, CircleCheckFilled, Download, View, 
  InfoFilled, Check, Sunny, Cloudy, Moon, Select, Edit, CircleCheck, Document
} from '@element-plus/icons-vue'
import { generateExercises } from '@/api/exercise'

const subjects = [
  { label: '语文', value: '语文', icon: '📝' },
  { label: '数学', value: '数学', icon: '🔢' },
  { label: '英语', value: '英语', icon: '📖' },
  { label: '物理', value: '物理', icon: '⚡' },
  { label: '化学', value: '化学', icon: '🧪' },
  { label: '生物', value: '生物', icon: '🧬' },
  { label: '历史', value: '历史', icon: '📜' },
  { label: '地理', value: '地理', icon: '🌍' },
  { label: '政治', value: '政治', icon: '⚖️' }
]

const exerciseTypes = [
  { label: '选择题', value: 'choice', icon: Select },
  { label: '填空题', value: 'fill', icon: Edit },
  { label: '判断题', value: 'judge', icon: CircleCheck },
  { label: '简答题', value: 'subjective', icon: Document }
]

const primaryGrades = ['一年级', '二年级', '三年级', '四年级', '五年级', '六年级']
const middleGrades = ['初一', '初二', '初三']
const highGrades = ['高一', '高二', '高三']

const form = reactive({
  subject: '',
  grade: '',
  knowledge: '',
  count: 5,
  difficulty: 'medium',
  types: ['choice']
})

const loading = ref(false)
const exerciseList = ref<any[]>([])
const loadingProgress = ref(0)
const loadingText = ref('')

const loadingTexts = [
  '正在分析知识点...',
  '生成题目中...',
  '完善选项内容...',
  '添加答案解析...',
  '即将完成...'
]

const loadingHints = [
  'AI 正在深度理解知识要点',
  '正在设计题目梯度',
  '正在优化题目质量',
  '请稍候，马上就好',
  '完成在即'
]

const loadingHint = computed(() => {
  const index = Math.floor((loadingProgress.value / 100) * loadingHints.length)
  return loadingHints[Math.min(index, loadingHints.length - 1)]
})

const toggleType = (type: string) => {
  const index = form.types.indexOf(type)
  if (index > -1) {
    if (form.types.length > 1) {
      form.types.splice(index, 1)
    }
  } else {
    form.types.push(type)
  }
}

let progressTimer: ReturnType<typeof setInterval> | null = null

const route = useRoute()
const router = useRouter()

onMounted(() => {
  const query = route.query
  if (query.regenerate === 'true') {
    if (query.subject) form.subject = query.subject as string
    if (query.grade) form.grade = query.grade as string
    if (query.knowledge) form.knowledge = query.knowledge as string
    if (query.difficulty) form.difficulty = query.difficulty as string
    
    setTimeout(() => {
      handleGenerate()
      router.replace({ path: '/exercise' })
    }, 500)
  }
})

const startLoadingAnimation = () => {
  loadingProgress.value = 0
  let index = 0
  loadingText.value = loadingTexts[0]
  
  progressTimer = setInterval(() => {
    loadingProgress.value += Math.random() * 15
    if (loadingProgress.value > 90) {
      loadingProgress.value = 90
    }
    
    const textIndex = Math.floor((loadingProgress.value / 100) * loadingTexts.length)
    if (textIndex < loadingTexts.length && textIndex > index) {
      index = textIndex
      loadingText.value = loadingTexts[index]
    }
  }, 500)
}

const stopLoadingAnimation = () => {
  if (progressTimer) {
    clearInterval(progressTimer)
    progressTimer = null
  }
}

const getTypeTag = (type: string) => {
  const map: Record<string, string> = {
    choice: 'primary',
    fill: 'success',
    judge: 'warning',
    subjective: 'info'
  }
  return map[type] || 'info'
}

const getTypeName = (type: string) => {
  const map: Record<string, string> = {
    choice: '选择题',
    fill: '填空题',
    judge: '判断题',
    subjective: '简答题'
  }
  return map[type] || type
}

const handleGenerate = async () => {
  if (!form.subject || !form.grade) {
    ElMessage.warning('请选择学科和年级')
    return
  }

  loading.value = true
  startLoadingAnimation()
  
  try {
    const response = await generateExercises({
      subject: form.subject,
      grade: form.grade,
      knowledge: form.knowledge,
      count: form.count,
      difficulty: form.difficulty as 'easy' | 'medium' | 'hard',
      questionTypes: form.types
    })
    
    exerciseList.value = response.data?.questions || response.questions || []
    ElMessage.success(response.message || '练习题生成成功')
  } catch (error: any) {
    console.error('生成失败:', error)
    ElMessage.error(error.message || '生成失败，请重试')
  } finally {
    stopLoadingAnimation()
    loading.value = false
    loadingProgress.value = 100
    setTimeout(() => {
      loadingProgress.value = 0
    }, 500)
  }
}

const handleExport = () => {
  ElMessage.info('导出功能开发中')
}

const handlePreview = () => {
  ElMessage.info('预览功能开发中')
}
</script>

<style scoped lang="scss">
.exercise-page {
  max-width: 1400px;
  margin: 0 auto;
  padding: var(--spacing-lg);
}

.page-header {
  position: relative;
  margin-bottom: var(--spacing-xl);
  padding: var(--spacing-xl);
  background: var(--gradient-primary);
  border-radius: var(--radius-xl);
  overflow: hidden;

  .header-content {
    position: relative;
    z-index: 1;
    display: flex;
    align-items: center;
    gap: var(--spacing-lg);
  }

  .header-icon-wrapper {
    width: 64px;
    height: 64px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: rgba(255, 255, 255, 0.2);
    border-radius: var(--radius-lg);
    color: white;
  }

  .header-text {
    .page-title {
      font-size: var(--font-size-2xl);
      font-weight: 600;
      color: white;
      margin-bottom: var(--spacing-xs);
    }

    .page-description {
      font-size: var(--font-size-sm);
      color: rgba(255, 255, 255, 0.8);
    }
  }

  .header-decoration {
    position: absolute;
    right: -50px;
    top: -50px;
    width: 200px;
    height: 200px;
    background: rgba(255, 255, 255, 0.1);
    border-radius: 50%;
  }
}

.content-grid {
  display: grid;
  grid-template-columns: 420px 1fr;
  gap: var(--spacing-xl);
  align-items: start;

  @media (max-width: 1200px) {
    grid-template-columns: 1fr;
  }
}

.form-card {
  border: none;
  border-radius: var(--radius-lg);
  overflow: hidden;

  :deep(.el-card__header) {
    padding: var(--spacing-lg);
    background: var(--color-bg-secondary);
    border-bottom: 1px solid var(--color-border);
  }

  :deep(.el-card__body) {
    padding: var(--spacing-lg);
  }
}

.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;

  .header-left {
    display: flex;
    align-items: center;
    gap: var(--spacing-sm);
    font-size: var(--font-size-base);
    font-weight: 600;
    color: var(--color-text-primary);

    .header-icon {
      color: var(--color-primary);
    }
  }
}

.exercise-form {
  :deep(.el-form-item__label) {
    font-weight: 500;
    color: var(--color-text-secondary);
  }
}

.subject-option {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);

  .subject-icon {
    font-size: 16px;
  }
}

.custom-select {
  :deep(.el-select__wrapper) {
    border-radius: var(--radius-md);
    box-shadow: none;
    border: 1px solid var(--color-border);

    &:hover {
      border-color: var(--color-primary-light);
    }

    &.is-focused {
      border-color: var(--color-primary);
      box-shadow: 0 0 0 3px var(--color-primary-subtle);
    }
  }
}

.custom-input {
  :deep(.el-input__wrapper) {
    border-radius: var(--radius-md);
    box-shadow: none;
    border: 1px solid var(--color-border);

    &:hover {
      border-color: var(--color-primary-light);
    }

    &.is-focus {
      border-color: var(--color-primary);
      box-shadow: 0 0 0 3px var(--color-primary-subtle);
    }
  }
}

.count-display {
  display: flex;
  align-items: baseline;
  gap: var(--spacing-xs);
  margin-bottom: var(--spacing-sm);

  .count-number {
    font-size: 32px;
    font-weight: 700;
    color: var(--color-primary);
  }

  .count-unit {
    font-size: var(--font-size-sm);
    color: var(--color-text-tertiary);
  }
}

.count-slider {
  :deep(.el-slider__runway) {
    background: var(--color-bg-tertiary);
    height: 8px;
    border-radius: var(--radius-full);
  }

  :deep(.el-slider__bar) {
    background: var(--gradient-primary);
    height: 8px;
    border-radius: var(--radius-full);
  }

  :deep(.el-slider__button) {
    width: 20px;
    height: 20px;
    border: 3px solid var(--color-primary);
    background: white;
  }
}

.count-marks {
  display: flex;
  justify-content: space-between;
  font-size: var(--font-size-xs);
  color: var(--color-text-tertiary);
  margin-top: var(--spacing-xs);
}

.difficulty-group {
  width: 100%;
  display: flex;
  gap: var(--spacing-xs);

  :deep(.el-radio-button) {
    flex: 1;
  }

  :deep(.el-radio-button__inner) {
    width: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 4px;
    padding: 12px 4px;
    border-radius: var(--radius-md);
    font-weight: 500;
  }

  :deep(.el-radio-button__original-radio:checked + .el-radio-button__inner) {
    background: var(--gradient-primary);
    border-color: var(--color-primary);
  }
}

.type-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--spacing-md);

  @media (max-width: 768px) {
    grid-template-columns: repeat(2, 1fr);
  }
}

.type-card {
  position: relative;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--spacing-sm);
  padding: var(--spacing-lg) var(--spacing-md);
  background: var(--color-bg-secondary);
  border: 2px solid transparent;
  border-radius: var(--radius-lg);
  cursor: pointer;
  transition: all var(--transition-base);

  &:hover {
    background: var(--color-primary-subtle);
    border-color: var(--color-primary-light);
  }

  &.active {
    background: var(--color-primary-subtle);
    border-color: var(--color-primary);

    .type-name {
      color: var(--color-primary);
      font-weight: 600;
    }
  }

  .el-icon {
    color: var(--color-text-tertiary);
  }

  &.active .el-icon {
    color: var(--color-primary);
  }

  .type-name {
    font-size: var(--font-size-sm);
    color: var(--color-text-secondary);
  }

  .type-check {
    position: absolute;
    top: 8px;
    right: 8px;
    width: 20px;
    height: 20px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: var(--color-primary);
    border-radius: 50%;
    color: white;
    font-size: 12px;
  }
}

.submit-item {
  margin-top: var(--spacing-xl);
  margin-bottom: 0;
}

.generate-btn {
  width: 100%;
  height: 52px;
  font-size: var(--font-size-base);
  font-weight: 600;
  border-radius: var(--radius-md);
  background: var(--gradient-primary);
  border: none;
  transition: all var(--transition-base);

  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(37, 99, 235, 0.3);
  }

  .el-icon {
    margin-right: var(--spacing-sm);
  }
}

.result-section {
  min-height: 500px;
}

.loading-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 400px;
}

.loading-card {
  text-align: center;
  padding: var(--spacing-2xl);
  background: var(--color-bg-card);
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-lg);
  max-width: 400px;
}

.loading-animation {
  position: relative;
  width: 100px;
  height: 100px;
  margin: 0 auto var(--spacing-lg);

  .loading-ring {
    position: absolute;
    width: 100%;
    height: 100%;
    border: 4px solid var(--color-bg-tertiary);
    border-top-color: var(--color-primary);
    border-radius: 50%;
    animation: spin 1s linear infinite;
  }

  .loading-icon {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    color: var(--color-primary);
    animation: pulse 1.5s ease-in-out infinite;
  }
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

@keyframes pulse {
  0%, 100% { opacity: 1; transform: translate(-50%, -50%) scale(1); }
  50% { opacity: 0.7; transform: translate(-50%, -50%) scale(1.1); }
}

.loading-title {
  font-size: var(--font-size-lg);
  font-weight: 600;
  color: var(--color-text-primary);
  margin-bottom: var(--spacing-lg);
}

.loading-progress {
  margin-bottom: var(--spacing-md);

  :deep(.el-progress-bar__outer) {
    background: var(--color-bg-tertiary);
    border-radius: var(--radius-full);
  }

  :deep(.el-progress-bar__inner) {
    background: var(--gradient-primary);
    border-radius: var(--radius-full);
  }

  :deep(.el-progress-bar__outer) {
    height: 10px;
  }
}

.loading-hint {
  font-size: var(--font-size-sm);
  color: var(--color-text-tertiary);
}

.empty-state {
  padding: var(--spacing-2xl);

  .empty-content {
    .empty-title {
      font-size: var(--font-size-lg);
      font-weight: 600;
      color: var(--color-text-primary);
      margin-bottom: var(--spacing-sm);
    }

    .empty-desc {
      font-size: var(--font-size-sm);
      color: var(--color-text-tertiary);
    }
  }
}

.result-card {
  border: none;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-md);

  :deep(.el-card__header) {
    padding: var(--spacing-lg);
    background: linear-gradient(135deg, var(--color-success-subtle) 0%, #F0FDF4 100%);
    border-bottom: 1px solid var(--color-border);
  }

  :deep(.el-card__body) {
    padding: var(--spacing-lg);
  }
}

.result-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: var(--spacing-md);
}

.result-title {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);

  .success-badge {
    width: 44px;
    height: 44px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: var(--color-success);
    border-radius: var(--radius-md);
    color: white;
    font-size: 24px;
  }

  .title-text {
    display: flex;
    flex-direction: column;

    .title-main {
      font-size: var(--font-size-base);
      font-weight: 600;
      color: var(--color-text-primary);
    }

    .title-sub {
      font-size: var(--font-size-sm);
      color: var(--color-text-tertiary);
    }
  }
}

.result-actions {
  display: flex;
  gap: var(--spacing-sm);

  .action-btn {
    display: flex;
    align-items: center;
    gap: var(--spacing-xs);
    border-radius: var(--radius-md);
  }
}

.exercise-list {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-lg);
}

.exercise-item {
  background: var(--color-bg-secondary);
  border-radius: var(--radius-lg);
  padding: var(--spacing-lg);
  transition: all var(--transition-base);

  &:hover {
    box-shadow: var(--shadow-md);
  }

  .exercise-header {
    display: flex;
    align-items: center;
    gap: var(--spacing-md);
    margin-bottom: var(--spacing-md);

    .exercise-number {
      font-size: var(--font-size-sm);
      color: var(--color-text-tertiary);
    }
  }

  .exercise-content {
    .exercise-question {
      font-size: var(--font-size-base);
      color: var(--color-text-primary);
      line-height: 1.7;
      margin-bottom: var(--spacing-md);
    }
  }

  .exercise-options {
    display: flex;
    flex-direction: column;
    gap: var(--spacing-sm);
  }

  .option-item {
    display: flex;
    align-items: center;
    gap: var(--spacing-md);
    padding: var(--spacing-md);
    background: var(--color-bg-card);
    border: 1px solid var(--color-border);
    border-radius: var(--radius-md);
    transition: all var(--transition-fast);

    &.correct {
      background: var(--color-success-subtle);
      border-color: var(--color-success);

      .option-label {
        background: var(--color-success);
        color: white;
      }
    }

    .option-label {
      flex-shrink: 0;
      width: 28px;
      height: 28px;
      display: flex;
      align-items: center;
      justify-content: center;
      background: var(--color-bg-tertiary);
      border-radius: var(--radius-sm);
      font-weight: 600;
      font-size: var(--font-size-sm);
    }

    .option-text {
      flex: 1;
      color: var(--color-text-secondary);
    }

    .correct-icon {
      color: var(--color-success);
    }
  }

  .exercise-analysis {
    margin-top: var(--spacing-md);
    border: none;
    background: transparent;

    :deep(.el-collapse-item__header) {
      background: transparent;
      border: none;
      font-weight: 500;
      color: var(--color-primary);
    }

    :deep(.el-collapse-item__wrap) {
      background: transparent;
      border: none;
    }

    :deep(.el-collapse-item__content) {
      padding: var(--spacing-md) 0;
    }

    .analysis-header {
      display: flex;
      align-items: center;
      gap: var(--spacing-xs);
    }

    .analysis-content {
      font-size: var(--font-size-sm);
      color: var(--color-text-secondary);
      line-height: 1.7;
    }
  }

  .fill-answer,
  .judge-answer,
  .subjective-answer {
    margin-top: var(--spacing-md);
    padding: var(--spacing-md);
    background: var(--color-bg-secondary);
    border-radius: var(--radius-md);

    .answer-label {
      font-weight: 600;
      color: var(--color-text-primary);
      margin-right: var(--spacing-sm);
    }

    .answer-content {
      color: var(--color-text-secondary);
      line-height: 1.6;
    }
  }

  .judge-answer {
    .el-tag {
      font-size: var(--font-size-md);
      padding: var(--spacing-sm) var(--spacing-lg);
    }
  }

  .subjective-answer {
    .answer-content {
      margin-top: var(--spacing-sm);
      white-space: pre-wrap;
    }
  }
}

.fade-slide-enter-active,
.fade-slide-leave-active {
  transition: all 0.3s ease;
}

.fade-slide-enter-from {
  opacity: 0;
  transform: translateY(10px);
}

.fade-slide-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}
</style>
