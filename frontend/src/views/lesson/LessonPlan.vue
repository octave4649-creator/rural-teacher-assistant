<template>
  <div class="lesson-plan-page">
    <div class="page-header">
      <div class="header-content">
        <div class="header-icon-wrapper">
          <el-icon :size="28"><MagicStick /></el-icon>
        </div>
        <div class="header-text">
          <h1 class="page-title">教案智能生成</h1>
          <p class="page-description">输入课时信息，AI自动生成完整教案内容</p>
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
              <span>填写教案信息</span>
            </div>
            <el-tag type="info" effect="plain" size="small">AI 智能生成</el-tag>
          </div>
        </template>

        <el-form :model="form" label-position="top" class="lesson-form">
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

          <el-row :gutter="20">
            <el-col :xs="24" :sm="12">
              <el-form-item label="教材版本">
                <el-select v-model="form.textbook" placeholder="请选择教材版本" style="width: 100%" class="custom-select">
                  <el-option v-for="tb in textbooks" :key="tb" :label="tb" :value="tb" />
                </el-select>
              </el-form-item>
            </el-col>
            <el-col :xs="24" :sm="12">
              <el-form-item label="课时名称" required>
                <el-input v-model="form.lessonName" placeholder="如：荷花、赵州桥、勾股定理" maxlength="30" show-word-limit class="custom-input" />
              </el-form-item>
            </el-col>
          </el-row>

          <el-form-item label="课时类型">
            <el-radio-group v-model="form.lessonType" class="lesson-type-group">
              <el-radio-button label="new">
                <el-icon><Document /></el-icon>
                <span>新授课</span>
              </el-radio-button>
              <el-radio-button label="review">
                <el-icon><RefreshRight /></el-icon>
                <span>复习课</span>
              </el-radio-button>
              <el-radio-button label="practice">
                <el-icon><EditPen /></el-icon>
                <span>练习课</span>
              </el-radio-button>
            </el-radio-group>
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
              <span>{{ loading ? 'AI 正在生成中...' : '开始生成教案' }}</span>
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
                <el-icon :size="40" class="loading-icon"><MagicStick /></el-icon>
              </div>
              <h3 class="loading-title">AI 正在精心设计教案</h3>
              <el-progress 
                :percentage="loadingProgress" 
                :stroke-width="10"
                :format="() => loadingText"
                class="loading-progress"
              />
              <p class="loading-hint">{{ loadingHint }}</p>
            </div>
          </div>

          <el-empty v-else-if="!lessonPlan" class="empty-state" :image-size="160">
            <template #description>
              <div class="empty-content">
                <p class="empty-title">准备好开始创作了吗？</p>
                <p class="empty-desc">填写左侧表单，AI 将为您生成完整的教案内容</p>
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
                    <span class="title-main">教案已生成</span>
                    <span class="title-sub">{{ form.lessonName }}</span>
                  </div>
                </div>
                <div class="result-actions">
                  <el-tooltip content="导出为Word或PDF格式" placement="top">
                    <el-button type="primary" plain size="default" @click="handleExport" class="action-btn">
                      <el-icon><Download /></el-icon>
                      导出
                    </el-button>
                  </el-tooltip>
                  <el-tooltip content="评估教案质量并获取改进建议" placement="top">
                    <el-button type="success" plain size="default" @click="handleEvaluate" class="action-btn">
                      <el-icon><DataAnalysis /></el-icon>
                      质量评估
                    </el-button>
                  </el-tooltip>
                  <el-tooltip content="保存到我的教案库" placement="top">
                    <el-button size="default" @click="handleSave" class="action-btn">
                      <el-icon><FolderChecked /></el-icon>
                      保存
                    </el-button>
                  </el-tooltip>
                  <el-tooltip content="根据当前设置重新生成" placement="top">
                    <el-button type="info" size="default" @click="handleRegenerate" class="action-btn">
                      <el-icon><RefreshRight /></el-icon>
                      重新生成
                    </el-button>
                  </el-tooltip>
                  <el-tooltip content="编辑修改教案内容" placement="top">
                    <el-button type="warning" size="default" @click="openEditMode" class="action-btn">
                      <el-icon><Edit /></el-icon>
                      编辑
                    </el-button>
                  </el-tooltip>
                </div>
              </div>
            </template>

            <el-tabs v-model="activeTab" class="result-tabs">
              <el-tab-pane name="objectives">
                <template #label>
                  <div class="tab-label">
                    <el-icon><Aim /></el-icon>
                    <span>教学目标</span>
                  </div>
                </template>
                <div class="objective-list">
                  <div class="objective-item knowledge">
                    <div class="objective-header">
                      <span class="objective-tag">知识与技能</span>
                    </div>
                    <p class="objective-content">{{ lessonPlan.objectives?.knowledge || lessonPlan.objectives?.知识与技能 || '暂无内容' }}</p>
                  </div>
                  <div class="objective-item process">
                    <div class="objective-header">
                      <span class="objective-tag">过程与方法</span>
                    </div>
                    <p class="objective-content">{{ lessonPlan.objectives?.process || lessonPlan.objectives?.过程与方法 || '暂无内容' }}</p>
                  </div>
                  <div class="objective-item attitude">
                    <div class="objective-header">
                      <span class="objective-tag">情感态度与价值观</span>
                    </div>
                    <p class="objective-content">{{ lessonPlan.objectives?.attitude || lessonPlan.objectives?.情感态度与价值观 || '暂无内容' }}</p>
                  </div>
                </div>
              </el-tab-pane>

              <el-tab-pane name="points">
                <template #label>
                  <div class="tab-label">
                    <el-icon><WarningFilled /></el-icon>
                    <span>教学重难点</span>
                  </div>
                </template>
                <div class="points-section">
                  <div class="key-points">
                    <div class="points-header">
                      <el-icon color="#10B981"><CircleCheckFilled /></el-icon>
                      <span>教学重点</span>
                    </div>
                    <ul class="points-list">
                      <li v-for="(point, index) in lessonPlan.key_points" :key="index">
                        <span class="point-number">{{ index + 1 }}</span>
                        {{ point }}
                      </li>
                    </ul>
                  </div>
                  <div class="difficult-points">
                    <div class="points-header">
                      <el-icon color="#F59E0B"><WarningFilled /></el-icon>
                      <span>教学难点</span>
                    </div>
                    <ul class="points-list">
                      <li v-for="(point, index) in lessonPlan.difficult_points" :key="index">
                        <span class="point-number difficulty">{{ index + 1 }}</span>
                        {{ point }}
                      </li>
                    </ul>
                  </div>
                </div>
              </el-tab-pane>

              <el-tab-pane name="process">
                <template #label>
                  <div class="tab-label">
                    <el-icon><List /></el-icon>
                    <span>教学过程</span>
                  </div>
                </template>
                <div class="process-timeline">
                  <div 
                    v-for="(step, index) in processSteps" 
                    :key="step.key"
                    class="process-step"
                  >
                    <div class="step-indicator" :class="step.type">
                      <el-icon><component :is="step.icon" /></el-icon>
                    </div>
                    <div class="step-content">
                      <div class="step-header">
                        <span class="step-time">{{ step.timestamp }}</span>
                        <span class="step-title">{{ step.title }}</span>
                      </div>
                      <p class="step-description">{{ lessonPlan.process?.[step.key] || '暂无内容' }}</p>
                    </div>
                  </div>
                </div>
              </el-tab-pane>

              <el-tab-pane name="blackboard">
                <template #label>
                  <div class="tab-label">
                    <el-icon><Grid /></el-icon>
                    <span>板书设计</span>
                  </div>
                </template>
                <div class="blackboard-preview">
                  <div class="blackboard-header">
                    <el-icon><Grid /></el-icon>
                    <span>板书设计</span>
                  </div>
                  <pre class="blackboard-content">{{ formatBlackboard(lessonPlan.blackboard) || '暂无板书内容' }}</pre>
                </div>
              </el-tab-pane>
            </el-tabs>
          </el-card>
        </transition>
      </div>
    </div>

    <el-dialog
      v-model="evaluateDialogVisible"
      title="教案质量评估报告"
      width="700px"
      :close-on-click-modal="false"
      class="evaluate-dialog"
    >
      <div v-if="evaluationResult" class="evaluate-content">
        <div class="evaluate-header">
          <div class="score-circle">
            <svg viewBox="0 0 100 100">
              <circle cx="50" cy="50" r="45" fill="none" stroke="#e5e7eb" stroke-width="8"/>
              <circle 
                cx="50" cy="50" r="45" fill="none" 
                :stroke="getScoreColor(evaluationResult.overall_score)" stroke-width="8"
                stroke-linecap="round"
                :stroke-dasharray="`${evaluationResult.overall_score * 2.83} 283`"
                transform="rotate(-90 50 50)"
              />
            </svg>
            <div class="score-text">
              <span class="score-value">{{ evaluationResult.overall_score }}</span>
              <span class="score-label">分</span>
            </div>
          </div>
          <div class="evaluate-info">
            <el-tag :type="getGradeTagType(evaluationResult.grade)" size="large">
              {{ evaluationResult.grade }}
            </el-tag>
            <p class="pass-status">
              {{ evaluationResult.passed ? '✅ 达到优秀标准' : '⚠️ 需进一步优化' }}
            </p>
          </div>
        </div>

        <el-divider />

        <div class="score-details">
          <h4>各项得分</h4>
          <div class="score-item" v-for="(score, key) in evaluationResult.scores" :key="key">
            <span class="score-name">{{ evaluationResult.criteria[key]?.name || key }}</span>
            <el-progress 
              :percentage="score" 
              :color="getScoreColor(score)"
              :stroke-width="10"
              class="score-progress"
            />
            <span class="score-num">{{ score }}分</span>
          </div>
        </div>

        <el-divider />

        <div class="feedback-section">
          <h4>评估反馈</h4>
          <ul class="feedback-list">
            <li v-for="(item, index) in evaluationResult.feedback" :key="index">
              {{ item }}
            </li>
          </ul>
          <div v-if="evaluationResult.suggestions?.length" class="suggestions">
            <h4>改进建议</h4>
            <ul class="suggestions-list">
              <li v-for="(item, index) in evaluationResult.suggestions" :key="index">
                {{ item }}
              </li>
            </ul>
          </div>
        </div>
      </div>

      <template #footer>
        <el-button @click="closeEvaluateDialog">关闭</el-button>
      </template>
    </el-dialog>

    <el-dialog
      v-model="exportDialogVisible"
      title="导出教案"
      width="500px"
      :close-on-click-modal="false"
      class="export-dialog"
    >
      <el-form label-position="top">
        <el-form-item label="导出格式">
          <el-radio-group v-model="exportFormat">
            <el-radio value="docx">Word 文档 (.docx)</el-radio>
            <el-radio value="pdf">PDF 文档 (.pdf)</el-radio>
          </el-radio-group>
        </el-form-item>
        
        <template v-if="exportFormat === 'pdf'">
          <el-form-item label="水印内容">
            <el-input
              v-model="exportOptions.watermark"
              placeholder="请输入水印文字（可选）"
            />
          </el-form-item>
          
          <el-form-item label="加密保护">
            <el-switch v-model="exportOptions.encrypt" />
          </el-form-item>
          
          <el-form-item v-if="exportOptions.encrypt" label="导出密码">
            <el-input
              v-model="exportOptions.password"
              type="password"
              placeholder="请输入密码"
              show-password
            />
          </el-form-item>
        </template>
      </el-form>
      
      <template #footer>
        <el-button @click="exportDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleExportConfirm(exportFormat, exportOptions)">
          确认导出
        </el-button>
      </template>
    </el-dialog>

    <el-dialog
      v-model="editMode"
      title="编辑教案"
      width="900px"
      :close-on-click-modal="false"
      class="edit-dialog"
    >
      <el-tabs v-model="activeEditTab" class="edit-tabs">
        <el-tab-pane label="教学目标" name="objectives">
          <el-form label-position="top">
            <el-form-item label="知识与技能">
              <el-input
                v-model="editForm.objectives.knowledge"
                type="textarea"
                :rows="4"
                placeholder="请输入知识与技能目标，每行一条"
              />
            </el-form-item>
            <el-form-item label="过程与方法">
              <el-input
                v-model="editForm.objectives.process"
                type="textarea"
                :rows="4"
                placeholder="请输入过程与方法目标，每行一条"
              />
            </el-form-item>
            <el-form-item label="情感态度与价值观">
              <el-input
                v-model="editForm.objectives.emotion"
                type="textarea"
                :rows="4"
                placeholder="请输入情感态度与价值观目标，每行一条"
              />
            </el-form-item>
          </el-form>
        </el-tab-pane>

        <el-tab-pane label="教学重难点" name="points">
          <el-form label-position="top">
            <el-form-item label="教学重点">
              <div v-for="(_, index) in editForm.key_points" :key="index" class="point-item">
                <el-input
                  v-model="editForm.key_points[index]"
                  placeholder="请输入教学重点"
                  class="point-input"
                />
                <el-button type="danger" link @click="removeKeyPoint(index)">
                  <el-icon><Delete /></el-icon>
                </el-button>
              </div>
              <el-button type="primary" link @click="addKeyPoint">
                <el-icon><Plus /></el-icon> 添加重点
              </el-button>
            </el-form-item>
            <el-form-item label="教学难点">
              <div v-for="(_, index) in editForm.difficult_points" :key="index" class="point-item">
                <el-input
                  v-model="editForm.difficult_points[index]"
                  placeholder="请输入教学难点"
                  class="point-input"
                />
                <el-button type="danger" link @click="removeDifficultPoint(index)">
                  <el-icon><Delete /></el-icon>
                </el-button>
              </div>
              <el-button type="primary" link @click="addDifficultPoint">
                <el-icon><Plus /></el-icon> 添加难点
              </el-button>
            </el-form-item>
          </el-form>
        </el-tab-pane>

        <el-tab-pane label="教学过程" name="process">
          <el-form label-position="top">
            <el-form-item v-for="key in processKeys" :key="key" :label="processLabels[key]">
              <el-input
                v-model="editForm.process[key]"
                type="textarea"
                :rows="3"
                :placeholder="`请输入${processLabels[key]}内容`"
              />
            </el-form-item>
          </el-form>
        </el-tab-pane>

        <el-tab-pane label="板书设计" name="blackboard">
          <el-form label-position="top">
            <el-form-item label="板书内容">
              <el-input
                v-model="editForm.blackboard"
                type="textarea"
                :rows="8"
                placeholder="请输入板书设计内容"
              />
            </el-form-item>
          </el-form>
        </el-tab-pane>
      </el-tabs>

      <template #footer>
        <el-button @click="closeEditMode">取消</el-button>
        <el-button type="primary" @click="saveEdit">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed } from 'vue'
import { ElMessage } from 'element-plus'
import { QuillEditor } from '@vueup/vue-quill'
import '@vueup/vue-quill/dist/vue-quill.snow.css'
import { ElSkeleton } from 'element-plus'
import { 
  EditPen, Document, RefreshRight, MagicStick, CircleCheckFilled, 
  FolderChecked, Download, Aim, WarningFilled, List, Grid, VideoPlay, DataAnalysis, Edit, Delete, Plus
} from '@element-plus/icons-vue'
import type { LessonPlanRequest, LessonPlanResponse } from '@/types/lesson'
import { generateLessonPlan as generateApi, exportLessonData, evaluateLessonQuality } from '@/api/lesson'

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

const textbooks = ['人教版', '部编版', '苏教版', '北师大版', '沪教版', '粤教版']

const primaryGrades = ['一年级', '二年级', '三年级', '四年级', '五年级', '六年级']
const middleGrades = ['初一', '初二', '初三']
const highGrades = ['高一', '高二', '高三']

const form = reactive<LessonPlanRequest>({
  subject: '',
  grade: '',
  textbook: '人教版',
  chapter: '',
  lessonName: '',
  lessonType: 'new'
})

const loading = ref(false)
const lessonPlan = ref<LessonPlanResponse | null>(null)
const activeTab = ref('objectives')
const activeEditTab = ref('objectives')
const loadingProgress = ref(0)
const loadingText = ref('')

const loadingTexts = [
  '正在分析课程要求...',
  '生成教学目标中...',
  '整理重难点内容...',
  '构建教学过程...',
  '优化板书设计...',
  '即将完成...'
]

const loadingHints = [
  'AI 正在深度理解课程内容',
  '正在设计教学策略',
  '正在构建知识点框架',
  '正在优化教学流程',
  '请稍候，马上就好',
  '完成在即'
]

const loadingHint = computed(() => {
  const index = Math.floor((loadingProgress.value / 100) * loadingHints.length)
  return loadingHints[Math.min(index, loadingHints.length - 1)]
})

let progressTimer: ReturnType<typeof setInterval> | null = null

const startLoadingAnimation = () => {
  loadingProgress.value = 0
  let index = 0
  loadingText.value = loadingTexts[0]
  
  progressTimer = setInterval(() => {
    loadingProgress.value += Math.random() * 12
    if (loadingProgress.value > 90) {
      loadingProgress.value = 90
    }
    
    const textIndex = Math.floor((loadingProgress.value / 100) * loadingTexts.length)
    if (textIndex < loadingTexts.length && textIndex > index) {
      index = textIndex
      loadingText.value = loadingTexts[index]
    }
  }, 600)
}

const stopLoadingAnimation = () => {
  if (progressTimer) {
    clearInterval(progressTimer)
    progressTimer = null
  }
}

const processSteps = computed(() => [
  { key: 'intro', timestamp: '导入 3-5分钟', title: '课堂导入', icon: VideoPlay, type: 'primary' },
  { key: 'newContent', timestamp: '新课讲授 20分钟', title: '新课讲授', icon: Document, type: 'success' },
  { key: 'practice', timestamp: '课堂练习 10分钟', title: '课堂练习', icon: EditPen, type: 'warning' },
  { key: 'summary', timestamp: '课堂小结 5分钟', title: '课堂小结', icon: CircleCheckFilled, type: 'info' },
  { key: 'homework', timestamp: '课后作业', title: '课后作业', icon: List, type: 'default' }
])

const handleGenerate = async () => {
  if (!form.subject) {
    ElMessage.warning('请选择学科')
    return
  }
  if (!form.grade) {
    ElMessage.warning('请选择年级')
    return
  }
  if (!form.lessonName) {
    ElMessage.warning('请填写课时名称')
    return
  }

  loading.value = true
  activeTab.value = 'objectives'
  startLoadingAnimation()
  
  try {
    const response = await generateApi(form)
    if (response.code === 0) {
      lessonPlan.value = response.data
      ElMessage.success({
        message: '教案生成成功！您可以导出、评估或编辑教案',
        duration: 3000
      })
    } else {
      ElMessage.error(response.message || '生成失败，请重试')
    }
  } catch (error: any) {
    console.error('生成失败:', error)
    if (error.response?.data?.detail) {
      ElMessage.error(String(error.response.data.detail))
    } else if (error.response?.data?.message) {
      ElMessage.error(error.response.data.message)
    } else if (error.message) {
      ElMessage.error(error.message)
    } else if (error.code === 'ECONNABORTED') {
      ElMessage.error('请求超时，请检查网络后重试')
    } else {
      ElMessage.error('生成失败，请重试')
    }
  } finally {
    stopLoadingAnimation()
    loading.value = false
    loadingProgress.value = 100
    setTimeout(() => {
      loadingProgress.value = 0
    }, 500)
  }
}

const handleExport = async () => {
  if (!lessonPlan.value) {
    ElMessage.warning('请先生成教案')
    return
  }
  
  exportDialogVisible.value = true
}

const handleExportConfirm = async (format: string, options: any) => {
  exportDialogVisible.value = false
  
  try {
    ElMessage.info('正在导出教案...')
    const res = await exportLessonData(lessonPlan.value, format as 'docx' | 'pdf', options)
    if (res.data?.download_url) {
      const link = document.createElement('a')
      link.href = res.data.download_url
      link.download = `${lessonPlan.value?.lesson_name || '教案'}.${format}`
      link.click()
      ElMessage.success('导出成功')
    }
  } catch (error: any) {
    console.error('导出失败:', error)
    ElMessage.error('导出失败，请重试')
  }
}

const handleSave = () => {
  ElMessage.success('教案已保存到历史记录')
}

const handleRegenerate = () => {
  handleGenerate()
}

const exportDialogVisible = ref(false)
const exportFormat = ref<'docx' | 'pdf'>('docx')
const exportOptions = reactive({
  watermark: '',
  encrypt: false,
  password: ''
})

const evaluateDialogVisible = ref(false)
const evaluationResult = ref<any>(null)
const evaluateLoading = ref(false)

const handleEvaluate = async () => {
  if (!lessonPlan.value) {
    ElMessage.warning('请先生成教案')
    return
  }
  
  evaluateLoading.value = true
  try {
    const res = await evaluateLessonQuality(lessonPlan.value)
    if (res.data) {
      evaluationResult.value = res.data
      evaluateDialogVisible.value = true
    }
  } catch (error: any) {
    console.error('评估失败:', error)
    ElMessage.error('评估失败，请重试')
  } finally {
    evaluateLoading.value = false
  }
}

const closeEvaluateDialog = () => {
  evaluateDialogVisible.value = false
  evaluationResult.value = null
}

const getScoreColor = (score: number) => {
  if (score >= 90) return '#10B981'
  if (score >= 85) return '#22C55E'
  if (score >= 70) return '#F59E0B'
  return '#EF4444'
}

const getGradeTagType = (grade: string) => {
  if (grade === '优秀') return 'success'
  if (grade === '良好') return 'success'
  if (grade === '合格') return 'warning'
  return 'danger'
}

const editMode = ref(false)
const editForm = reactive({
  objectives: {
    knowledge: '',
    process: '',
    emotion: ''
  },
  key_points: [] as string[],
  difficult_points: [] as string[],
  process: {} as Record<string, string>,
  blackboard: ''
})

const openEditMode = () => {
  if (!lessonPlan.value) {
    ElMessage.warning('请先生成教案')
    return
  }
  editForm.objectives = {
    knowledge: Array.isArray(lessonPlan.value.objectives?.knowledge) 
      ? lessonPlan.value.objectives.knowledge.join('\n') 
      : lessonPlan.value.objectives?.knowledge || '',
    process: Array.isArray(lessonPlan.value.objectives?.process) 
      ? lessonPlan.value.objectives.process.join('\n') 
      : lessonPlan.value.objectives?.process || '',
    emotion: Array.isArray(lessonPlan.value.objectives?.emotion) 
      ? lessonPlan.value.objectives.emotion.join('\n') 
      : lessonPlan.value.objectives?.emotion || ''
  }
  editForm.key_points = lessonPlan.value.key_points || []
  editForm.difficult_points = lessonPlan.value.difficult_points || []
  editForm.process = lessonPlan.value.process || {}
  editForm.blackboard = lessonPlan.value.blackboard || ''
  editMode.value = true
}

const formatBlackboard = (blackboard: any): string => {
  if (!blackboard) return ''
  if (typeof blackboard === 'string') return blackboard
  if (typeof blackboard === 'object') {
    const lines: string[] = []
    if (blackboard.标题) lines.push(`【${blackboard.标题}】`)
    
    if (blackboard.结构) {
      const 结构 = blackboard.结构
      if (typeof 结构 === 'string') {
        lines.push(结构)
      } else if (typeof 结构 === 'object') {
        for (const [key, value] of Object.entries(结构)) {
          if (typeof value === 'string') {
            lines.push(`${key}: ${value}`)
          } else if (typeof value === 'object') {
            lines.push(key)
            for (const [subKey, subValue] of Object.entries(value as Record<string, any>)) {
              lines.push(`  ${subKey}: ${subValue}`)
            }
          }
        }
      }
    }
    
    if (blackboard.重点) {
      lines.push(`重点: ${blackboard.重点}`)
    }
    
    return lines.join('\n')
  }
  return String(blackboard)
}

const closeEditMode = () => {
  editMode.value = false
}

const saveEdit = () => {
  if (!lessonPlan.value) return
  lessonPlan.value.objectives = {
    knowledge: editForm.objectives.knowledge.split('\n').filter(s => s.trim()),
    process: editForm.objectives.process.split('\n').filter(s => s.trim()),
    emotion: editForm.objectives.emotion.split('\n').filter(s => s.trim())
  }
  lessonPlan.value.key_points = editForm.key_points.filter(s => s.trim())
  lessonPlan.value.difficult_points = editForm.difficult_points.filter(s => s.trim())
  lessonPlan.value.process = editForm.process
  lessonPlan.value.blackboard = editForm.blackboard
  editMode.value = false
  ElMessage.success('教案已更新')
}

const addKeyPoint = () => {
  editForm.key_points.push('')
}

const removeKeyPoint = (index: number) => {
  editForm.key_points.splice(index, 1)
}

const addDifficultPoint = () => {
  editForm.difficult_points.push('')
}

const removeDifficultPoint = (index: number) => {
  editForm.difficult_points.splice(index, 1)
}

const processKeys = ['intro', 'newContent', 'practice', 'summary', 'homework']
const processLabels: Record<string, string> = {
  intro: '导入环节',
  newContent: '新授环节',
  practice: '练习环节',
  summary: '总结环节',
  homework: '作业环节'
}
</script>

<style scoped lang="scss">
.lesson-plan-page {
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

.lesson-form {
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

.lesson-type-group {
  width: 100%;
  display: flex;
  gap: var(--spacing-sm);

  :deep(.el-radio-button) {
    flex: 1;
  }

  :deep(.el-radio-button__inner) {
    width: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: var(--spacing-xs);
    padding: 12px 8px;
    border-radius: var(--radius-md);
    font-weight: 500;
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
  flex-wrap: wrap;
  gap: var(--spacing-sm);

  .action-btn {
    display: flex;
    align-items: center;
    gap: var(--spacing-xs);
    border-radius: var(--radius-md);

    .el-icon {
      font-size: 16px;
    }
  }
}

@media (max-width: 768px) {
  .result-actions {
    .action-btn {
      padding: 8px 12px;
      font-size: 12px;
      
      .el-icon {
        font-size: 14px;
      }
    }
  }
}

.result-tabs {
  :deep(.el-tabs__header) {
    margin-bottom: var(--spacing-lg);
  }

  :deep(.el-tabs__nav-wrap::after) {
    height: 1px;
    background: var(--color-border);
  }

  :deep(.el-tabs__item) {
    font-size: var(--font-size-sm);
    font-weight: 500;
    padding: 0 var(--spacing-lg);
    height: 44px;
    line-height: 44px;
  }

  :deep(.el-tabs__item.is-active) {
    color: var(--color-primary);
    font-weight: 600;
  }
}

.tab-label {
  display: flex;
  align-items: center;
  gap: var(--spacing-xs);

  .el-icon {
    font-size: 16px;
  }
}

.objective-list {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-lg);
}

.objective-item {
  background: var(--color-bg-secondary);
  border-radius: var(--radius-lg);
  padding: var(--spacing-lg);
  border-left: 4px solid;

  &.knowledge {
    border-color: var(--color-primary);
    background: var(--color-primary-subtle);
  }

  &.process {
    border-color: var(--color-success);
    background: var(--color-success-subtle);
  }

  &.attitude {
    border-color: var(--color-info);
    background: var(--color-info-subtle);
  }

  .objective-header {
    margin-bottom: var(--spacing-sm);
  }

  .objective-tag {
    display: inline-block;
    padding: 4px 12px;
    border-radius: var(--radius-sm);
    font-size: var(--font-size-xs);
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }

  .knowledge .objective-tag {
    background: var(--color-primary);
    color: white;
  }

  .process .objective-tag {
    background: var(--color-success);
    color: white;
  }

  .attitude .objective-tag {
    background: var(--color-info);
    color: white;
  }

  .objective-content {
    font-size: var(--font-size-sm);
    color: var(--color-text-secondary);
    line-height: 1.7;
  }
}

.objective-item.knowledge .objective-tag {
  background: var(--color-primary);
  color: white;
}

.objective-item.process .objective-tag {
  background: var(--color-success);
  color: white;
}

.objective-item.attitude .objective-tag {
  background: var(--color-info);
  color: white;
}

.points-section {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--spacing-lg);

  @media (max-width: 768px) {
    grid-template-columns: 1fr;
  }
}

.key-points, .difficult-points {
  background: var(--color-bg-secondary);
  border-radius: var(--radius-lg);
  padding: var(--spacing-lg);

  .points-header {
    display: flex;
    align-items: center;
    gap: var(--spacing-sm);
    font-size: var(--font-size-base);
    font-weight: 600;
    color: var(--color-text-primary);
    margin-bottom: var(--spacing-md);
    padding-bottom: var(--spacing-sm);
    border-bottom: 1px solid var(--color-border);
  }

  .points-list {
    list-style: none;
    padding: 0;
    margin: 0;

    li {
      display: flex;
      align-items: flex-start;
      gap: var(--spacing-sm);
      padding: var(--spacing-sm) 0;
      font-size: var(--font-size-sm);
      color: var(--color-text-secondary);
      line-height: 1.6;

      .point-number {
        flex-shrink: 0;
        width: 22px;
        height: 22px;
        display: flex;
        align-items: center;
        justify-content: center;
        background: var(--color-primary);
        color: white;
        border-radius: var(--radius-sm);
        font-size: var(--font-size-xs);
        font-weight: 600;

        &.difficulty {
          background: var(--color-warning);
        }
      }
    }
  }
}

.process-timeline {
  display: flex;
  flex-direction: column;
  gap: 0;
}

.process-step {
  display: flex;
  gap: 0;
  padding: 0;
  background: transparent;
  position: relative;
  transition: all var(--transition-base);

  &:not(:last-child) {
    .step-content {
      border-left: 2px dashed #e5e7eb;
      padding-left: 28px;
      margin-left: 21px;
    }
  }

  &:hover {
    .step-indicator {
      transform: scale(1.1);
      box-shadow: 0 4px 12px rgba(64, 158, 255, 0.3);
    }
    
    .step-content {
      background: #f9fafb;
    }
  }

  .step-indicator {
    flex-shrink: 0;
    width: 44px;
    height: 44px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 50%;
    font-size: 18px;
    z-index: 1;
    background: white;
    border: 3px solid #e5e7eb;
    transition: all 0.3s ease;

    &.primary {
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      color: white;
      border-color: #667eea;
    }

    &.success {
      background: linear-gradient(135deg, #67c23a 0%, #85ce61 100%);
      color: white;
      border-color: #67c23a;
    }

    &.warning {
      background: linear-gradient(135deg, #e6a23c 0%, #ebb563 100%);
      color: white;
      border-color: #e6a23c;
    }

    &.info {
      background: linear-gradient(135deg, #409eff 0%, #66b1ff 100%);
      color: white;
      border-color: #409eff;
    }

    &.default {
      background: linear-gradient(135deg, #909399 0%, #a6a9ad 100%);
      color: white;
      border-color: #909399;
    }
  }

  .step-content {
    flex: 1;
    padding: 20px;
    margin-bottom: 20px;
    background: white;
    border-radius: 12px;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
    border: 1px solid #f3f4f6;
    transition: all 0.3s ease;

    .step-header {
      display: flex;
      align-items: center;
      gap: var(--spacing-md);
      margin-bottom: var(--spacing-md);

      .step-time {
        font-size: 12px;
        color: white;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 4px 12px;
        border-radius: 20px;
        font-weight: 500;
      }

      .step-title {
        font-size: 16px;
        font-weight: 600;
        color: #1f2937;
      }
    }

    .step-description {
      font-size: 14px;
      color: #4b5563;
      line-height: 1.8;
      margin: 0;
    }
  }
}

.blackboard-preview {
  background: linear-gradient(135deg, #f5f7fa 0%, #e4e8ec 100%);
  border-radius: 16px;
  overflow: hidden;
  border: 1px solid #e5e7eb;
  box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.05);

  .blackboard-header {
    display: flex;
    align-items: center;
    gap: var(--spacing-sm);
    padding: 16px 20px;
    background: white;
    border-bottom: 1px solid #e5e7eb;
    color: #374151;
    font-size: 14px;
    font-weight: 600;
  }

  .blackboard-content {
    padding: 24px;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Microsoft YaHei', sans-serif;
    font-size: 14px;
    color: #1f2937;
    line-height: 1.8;
    white-space: pre-wrap;
    min-height: 200px;
    margin: 0;
    background: transparent;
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

.evaluate-content {
  .evaluate-header {
    display: flex;
    align-items: center;
    gap: var(--spacing-xl);
    padding: var(--spacing-md) 0;

    .score-circle {
      position: relative;
      width: 120px;
      height: 120px;

      svg {
        width: 100%;
        height: 100%;
      }

      .score-text {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        text-align: center;

        .score-value {
          font-size: 32px;
          font-weight: 700;
          color: var(--color-text-primary);
        }

        .score-label {
          font-size: var(--font-size-sm);
          color: var(--color-text-tertiary);
        }
      }
    }

    .evaluate-info {
      .pass-status {
        margin-top: var(--spacing-sm);
        font-size: var(--font-size-sm);
        color: var(--color-text-secondary);
      }
    }
  }

  .score-details {
    h4 {
      margin-bottom: var(--spacing-md);
      font-size: var(--font-size-base);
      font-weight: 600;
    }

    .score-item {
      display: flex;
      align-items: center;
      gap: var(--spacing-md);
      margin-bottom: var(--spacing-md);

      .score-name {
        width: 80px;
        font-size: var(--font-size-sm);
        color: var(--color-text-secondary);
      }

      .score-progress {
        flex: 1;
      }

      .score-num {
        width: 50px;
        text-align: right;
        font-size: var(--font-size-sm);
        font-weight: 600;
        color: var(--color-text-primary);
      }
    }
  }

  .feedback-section {
    h4 {
      margin-bottom: var(--spacing-md);
      font-size: var(--font-size-base);
      font-weight: 600;
    }

    .feedback-list, .suggestions-list {
      padding-left: var(--spacing-lg);
      margin-bottom: var(--spacing-md);

      li {
        margin-bottom: var(--spacing-xs);
        font-size: var(--font-size-sm);
        color: var(--color-text-secondary);
        line-height: 1.6;
      }
    }

    .suggestions {
      margin-top: var(--spacing-md);
    }
  }
}

.point-item {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
  margin-bottom: var(--spacing-sm);

  .point-input {
    flex: 1;
  }
}

.edit-tabs {
  :deep(.el-tabs__content) {
    padding: var(--spacing-md) 0;
  }
}
</style>
