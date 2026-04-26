<template>
  <div class="homework-page">
    <div class="page-header">
      <div class="header-content">
        <div class="header-icon-wrapper">
          <el-icon :size="28"><Tickets /></el-icon>
        </div>
        <div class="header-text">
          <h1 class="page-title">作业批改</h1>
          <p class="page-description">上传学生作业图片，AI智能识别并给出批改建议</p>
        </div>
      </div>
      <div class="header-decoration"></div>
    </div>

    <div class="content-grid">
      <el-card class="upload-card" shadow="never">
        <template #header>
          <div class="card-header">
            <div class="header-left">
              <el-icon class="header-icon"><Upload /></el-icon>
              <span>上传作业</span>
            </div>
            <el-tag type="info" effect="plain" size="small">AI 智能批改</el-tag>
          </div>
        </template>

        <div class="upload-section">
          <el-upload
            class="upload-area"
            drag
            :auto-upload="false"
            :on-change="handleFileChange"
            :show-file-list="false"
            accept="image/*"
          >
            <div class="upload-content">
              <el-icon :size="48" class="upload-icon"><UploadFilled /></el-icon>
              <div class="upload-text">
                <p class="upload-title">拖拽图片到此处上传</p>
                <p class="upload-hint">或点击选择文件，支持 JPG、PNG 格式</p>
              </div>
            </div>
          </el-upload>

          <div v-if="fileList.length" class="file-list">
            <div v-for="(file, index) in fileList" :key="index" class="file-item">
              <el-icon><Picture /></el-icon>
              <span class="file-name">{{ file.name }}</span>
              <el-icon class="delete-btn" @click="removeFile(index)"><Close /></el-icon>
            </div>
          </div>

          <el-form :model="form" label-position="top" class="upload-form">
            <el-row :gutter="20">
              <el-col :xs="24" :sm="12">
                <el-form-item label="学科">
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
                <el-form-item label="班级">
                  <el-select v-model="form.grade" placeholder="请选择班级" style="width: 100%" class="custom-select">
                    <el-option v-for="cls in classes" :key="cls" :label="cls" :value="cls" />
                  </el-select>
                </el-form-item>
              </el-col>
            </el-row>

            <el-form-item label="批改标准">
              <el-radio-group v-model="form.standard" class="standard-group">
                <el-radio-button label="strict">
                  <span>严格</span>
                </el-radio-button>
                <el-radio-button label="normal">
                  <span>标准</span>
                </el-radio-button>
                <el-radio-button label="lenient">
                  <span>宽松</span>
                </el-radio-button>
              </el-radio-group>
            </el-form-item>

            <el-form-item class="submit-item">
              <el-button
                type="primary"
                :loading="loading"
                :disabled="!fileList.length"
                @click="handleSubmit"
                class="submit-btn"
                size="large"
              >
                <el-icon v-if="!loading"><MagicStick /></el-icon>
                <span>{{ loading ? 'AI 正在批改中...' : '开始批改' }}</span>
              </el-button>
            </el-form-item>
          </el-form>
        </div>
      </el-card>

      <div class="result-section">
        <transition name="fade-slide" mode="out-in">
          <div v-if="loading" class="loading-container">
            <div class="loading-card">
              <div class="loading-animation">
                <div class="loading-ring"></div>
                <el-icon :size="40" class="loading-icon"><Tickets /></el-icon>
              </div>
              <h3 class="loading-title">AI 正在智能批改作业</h3>
              <el-progress 
                :percentage="loadingProgress" 
                :stroke-width="10"
                :format="() => loadingText"
                class="loading-progress"
              />
              <p class="loading-hint">{{ loadingHint }}</p>
            </div>
          </div>

          <el-empty v-else-if="!result" class="empty-state" :image-size="160">
            <template #description>
              <div class="empty-content">
                <p class="empty-title">准备好批改作业了吗？</p>
                <p class="empty-desc">上传学生作业图片，AI 将自动识别并给出批改建议</p>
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
                    <span class="title-main">批改完成</span>
                    <span class="title-sub">作业已智能批改完成</span>
                  </div>
                </div>
                <div class="result-actions">
                  <el-button type="primary" plain size="default" @click="handleExport" class="action-btn">
                    <el-icon><Download /></el-icon>
                    导出报告
                  </el-button>
                  <el-button size="default" @click="handleReset" class="action-btn">
                    <el-icon><RefreshRight /></el-icon>
                    重新批改
                  </el-button>
                </div>
              </div>
            </template>

            <div class="result-content">
              <div class="image-preview">
                <el-image 
                  v-if="result.imageUrl" 
                  :src="result.imageUrl" 
                  :zoom-rate="1.2"
                  :preview-src-list="[result.imageUrl]"
                  fit="cover"
                  class="preview-image"
                />
              </div>

              <div class="grading-result">
                <div class="score-card">
                  <div class="score-header">
                    <span class="score-label">作业得分</span>
                    <el-tag :type="getScoreType(result.score)" effect="dark" size="large">
                      {{ result.score }}分
                    </el-tag>
                  </div>
                  <div class="score-detail">
                    <div class="score-item">
                      <span class="item-label">正确率</span>
                      <el-progress :percentage="result.accuracy" :stroke-width="8" :show-text="false" />
                      <span class="item-value">{{ result.accuracy }}%</span>
                    </div>
                  </div>
                </div>

                <div class="feedback-section">
                  <div class="feedback-header">
                    <el-icon><ChatDotRound /></el-icon>
                    <span>总体评价</span>
                  </div>
                  <p class="feedback-content">{{ result.feedback }}</p>
                </div>

                <div class="issues-section" v-if="result.issues && result.issues.length">
                  <div class="issues-header">
                    <el-icon><WarningFilled /></el-icon>
                    <span>需要关注的错误</span>
                  </div>
                  <div class="issue-list">
                    <div v-for="(issue, index) in result.issues" :key="index" class="issue-item">
                      <span class="issue-number">{{ index + 1 }}</span>
                      <div class="issue-content">
                        <p class="issue-problem">{{ issue.problem }}</p>
                        <p class="issue-suggestion">
                          <el-icon><ArrowRight /></el-icon>
                          {{ issue.suggestion }}
                        </p>
                      </div>
                    </div>
                  </div>
                </div>

                <div class="suggestions-section">
                  <div class="suggestions-header">
                    <el-icon><Memo /></el-icon>
                    <span>改进建议</span>
                  </div>
                  <ul class="suggestions-list">
                    <li v-for="(suggestion, index) in result.suggestions" :key="index">
                      {{ suggestion }}
                    </li>
                  </ul>
                </div>
              </div>
            </div>
          </el-card>
        </transition>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed } from 'vue'
import { ElMessage } from 'element-plus'
import type { UploadFile } from 'element-plus'
import { 
  Tickets, Upload, UploadFilled, Picture, Close, MagicStick, 
  CircleCheckFilled, Download, RefreshRight, ChatDotRound, WarningFilled, 
  ArrowRight, Memo
} from '@element-plus/icons-vue'

interface Issue {
  problem: string
  suggestion: string
}

interface GradingResult {
  imageUrl: string
  score: number
  accuracy: number
  feedback: string
  issues: Issue[]
  suggestions: string[]
}

const subjects = [
  { label: '语文', value: '语文', icon: '📝' },
  { label: '数学', value: '数学', icon: '🔢' },
  { label: '英语', value: '英语', icon: '📖' }
]

const classes = ['一年级(1)班', '一年级(2)班', '二年级(1)班', '二年级(2)班', '三年级(1)班']

const form = reactive({
  subject: '',
  grade: '',
  standard: 'normal'
})

const fileList = ref<UploadFile[]>([])
const loading = ref(false)
const result = ref<GradingResult | null>(null)
const loadingProgress = ref(0)
const loadingText = ref('')

const loadingTexts = [
  '正在上传图片...',
  'AI 识别中...',
  '分析作业内容...',
  '生成批改建议...',
  '即将完成...'
]

const loadingHints = [
  'AI 正在仔细审阅作业',
  '正在识别学生答案',
  '正在分析解题思路',
  '请稍候，马上就好',
  '完成在即'
]

const loadingHint = computed(() => {
  const index = Math.floor((loadingProgress.value / 100) * loadingHints.length)
  return loadingHints[Math.min(index, loadingHints.length - 1)]
})

let progressTimer: ReturnType<typeof setInterval> | null = null

const handleFileChange = (file: UploadFile) => {
  fileList.value = [file]
}

const removeFile = (index: number) => {
  fileList.value.splice(index, 1)
}

const getScoreType = (score: number) => {
  if (score >= 90) return 'success'
  if (score >= 70) return 'primary'
  if (score >= 60) return 'warning'
  return 'danger'
}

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

const handleSubmit = async () => {
  if (!fileList.value.length) {
    ElMessage.warning('请先上传作业图片')
    return
  }
  if (!form.subject || !form.grade) {
    ElMessage.warning('请选择学科和班级')
    return
  }

  loading.value = true
  startLoadingAnimation()
  
  try {
    await new Promise(resolve => setTimeout(resolve, 2000))
    
    result.value = {
      imageUrl: '',
      score: 85,
      accuracy: 85,
      feedback: '本次作业整体完成情况良好，学生对基础知识点掌握较为扎实。在计算题部分表现出色，但需加强概念理解。',
      issues: [
        {
          problem: '第三题解答步骤不完整',
          suggestion: '建议补充完整的解题过程，展示思维推导步骤'
        },
        {
          problem: '第五题概念理解有偏差',
          suggestion: '需要加强基础概念的深入理解，建议复习教材相关章节'
        }
      ],
      suggestions: [
        '建议每天花10分钟复习当天所学内容',
        '多做同类题型加深理解',
        '建立错题本，定期回顾',
        '遇到难题时多角度思考'
      ]
    }
    
    ElMessage.success('作业批改完成')
  } catch (error) {
    ElMessage.error('批改失败，请重试')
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

const handleReset = () => {
  result.value = null
  fileList.value = []
  form.subject = ''
  form.grade = ''
}
</script>

<style scoped lang="scss">
.homework-page {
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

.upload-card {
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

.upload-area {
  :deep(.el-upload-dragger) {
    padding: var(--spacing-xl);
    border: 2px dashed var(--color-border);
    border-radius: var(--radius-lg);
    background: var(--color-bg-secondary);
    transition: all var(--transition-base);

    &:hover {
      border-color: var(--color-primary);
      background: var(--color-primary-subtle);
    }
  }
}

.upload-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: var(--spacing-md);

  .upload-icon {
    color: var(--color-primary);
  }

  .upload-text {
    text-align: center;

    .upload-title {
      font-size: var(--font-size-base);
      font-weight: 500;
      color: var(--color-text-primary);
      margin-bottom: var(--spacing-xs);
    }

    .upload-hint {
      font-size: var(--font-size-sm);
      color: var(--color-text-tertiary);
    }
  }
}

.file-list {
  margin-top: var(--spacing-md);
  display: flex;
  flex-direction: column;
  gap: var(--spacing-sm);

  .file-item {
    display: flex;
    align-items: center;
    gap: var(--spacing-sm);
    padding: var(--spacing-sm) var(--spacing-md);
    background: var(--color-bg-secondary);
    border-radius: var(--radius-md);

    .file-name {
      flex: 1;
      font-size: var(--font-size-sm);
      color: var(--color-text-secondary);
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }

    .delete-btn {
      cursor: pointer;
      color: var(--color-text-tertiary);
      transition: color var(--transition-fast);

      &:hover {
        color: var(--color-danger);
      }
    }
  }
}

.upload-form {
  margin-top: var(--spacing-lg);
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

.standard-group {
  width: 100%;
  display: flex;

  :deep(.el-radio-button) {
    flex: 1;
  }

  :deep(.el-radio-button__inner) {
    width: 100%;
    padding: 10px;
    border-radius: var(--radius-md);
  }

  :deep(.el-radio-button__original-radio:checked + .el-radio-button__inner) {
    background: var(--gradient-primary);
    border-color: var(--color-primary);
  }
}

.submit-item {
  margin-top: var(--spacing-xl);
  margin-bottom: 0;
}

.submit-btn {
  width: 100%;
  height: 52px;
  font-size: var(--font-size-base);
  font-weight: 600;
  border-radius: var(--radius-md);
  background: var(--gradient-primary);
  border: none;
  transition: all var(--transition-base);

  &:hover:not(:disabled) {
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

.result-content {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--spacing-xl);

  @media (max-width: 992px) {
    grid-template-columns: 1fr;
  }
}

.image-preview {
  border-radius: var(--radius-lg);
  overflow: hidden;
  background: var(--color-bg-secondary);

  .preview-image {
    width: 100%;
    height: 100%;
    object-fit: cover;
  }
}

.grading-result {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-lg);
}

.score-card {
  background: var(--color-bg-secondary);
  border-radius: var(--radius-lg);
  padding: var(--spacing-lg);

  .score-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: var(--spacing-md);

    .score-label {
      font-size: var(--font-size-base);
      font-weight: 600;
      color: var(--color-text-primary);
    }
  }

  .score-detail {
    .score-item {
      display: flex;
      align-items: center;
      gap: var(--spacing-md);

      .item-label {
        font-size: var(--font-size-sm);
        color: var(--color-text-tertiary);
        width: 60px;
      }

      .item-value {
        font-size: var(--font-size-sm);
        font-weight: 600;
        color: var(--color-primary);
        width: 40px;
        text-align: right;
      }

      :deep(.el-progress-bar) {
        flex: 1;
      }
    }
  }
}

.feedback-section, .issues-section, .suggestions-section {
  background: var(--color-bg-secondary);
  border-radius: var(--radius-lg);
  padding: var(--spacing-lg);

  .feedback-header, .issues-header, .suggestions-header {
    display: flex;
    align-items: center;
    gap: var(--spacing-sm);
    font-size: var(--font-size-base);
    font-weight: 600;
    color: var(--color-text-primary);
    margin-bottom: var(--spacing-md);
  }
}

.feedback-content {
  font-size: var(--font-size-sm);
  color: var(--color-text-secondary);
  line-height: 1.7;
}

.issue-list {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-md);
}

.issue-item {
  display: flex;
  gap: var(--spacing-md);
  padding: var(--spacing-md);
  background: var(--color-bg-card);
  border-radius: var(--radius-md);
  border-left: 3px solid var(--color-warning);

  .issue-number {
    flex-shrink: 0;
    width: 22px;
    height: 22px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: var(--color-warning);
    color: white;
    border-radius: 50%;
    font-size: var(--font-size-xs);
    font-weight: 600;
  }

  .issue-content {
    flex: 1;

    .issue-problem {
      font-size: var(--font-size-sm);
      font-weight: 500;
      color: var(--color-text-primary);
      margin-bottom: var(--spacing-xs);
    }

    .issue-suggestion {
      display: flex;
      align-items: flex-start;
      gap: var(--spacing-xs);
      font-size: var(--font-size-sm);
      color: var(--color-text-secondary);

      .el-icon {
        color: var(--color-success);
        margin-top: 2px;
      }
    }
  }
}

.suggestions-list {
  list-style: none;
  padding: 0;
  margin: 0;

  li {
    position: relative;
    padding-left: var(--spacing-lg);
    font-size: var(--font-size-sm);
    color: var(--color-text-secondary);
    line-height: 1.7;
    margin-bottom: var(--spacing-sm);

    &::before {
      content: '•';
      position: absolute;
      left: 0;
      color: var(--color-primary);
      font-weight: bold;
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
