<template>
  <div class="exercise-history-page">
    <div class="page-header">
      <div class="header-content">
        <div class="header-icon-wrapper">
          <el-icon :size="28"><Clock /></el-icon>
        </div>
        <div class="header-text">
          <h1 class="page-title">习题历史</h1>
          <p class="page-description">查看和管理已生成的习题记录</p>
        </div>
      </div>
      <div class="header-decoration"></div>
    </div>

    <el-card class="filter-card" shadow="never">
      <div class="filter-bar">
        <div class="search-box">
          <el-input
            v-model="filters.keyword"
            placeholder="搜索知识点..."
            clearable
            @clear="handleSearch"
            @keyup.enter="handleSearch"
            class="search-input"
          >
            <template #prefix>
              <el-icon><Search /></el-icon>
            </template>
            <template #append>
              <el-button @click="handleSearch">搜索</el-button>
            </template>
          </el-input>
        </div>
        
        <div class="filter-options">
          <el-select v-model="filters.subject" placeholder="全部学科" clearable @change="handleSearch" class="filter-select">
            <el-option v-for="subject in subjectOptions" :key="subject" :label="subject" :value="subject" />
          </el-select>
          
          <el-select v-model="filters.grade" placeholder="全部年级" clearable @change="handleSearch" class="filter-select">
            <el-option-group label="小学">
              <el-option v-for="item in primaryGrades" :key="item" :label="item" :value="item" />
            </el-option-group>
            <el-option-group label="初中">
              <el-option v-for="item in middleGrades" :key="item" :label="item" :value="item" />
            </el-option-group>
            <el-option-group label="高中">
              <el-option v-for="item in highGrades" :key="item" :label="item" :value="item" />
            </el-option-group>
          </el-select>
          
          <el-date-picker
            v-model="filters.dateRange"
            type="daterange"
            range-separator="至"
            start-placeholder="开始日期"
            end-placeholder="结束日期"
            @change="handleSearch"
            class="date-picker"
            value-format="YYYY-MM-DD"
          />
        </div>
      </div>
    </el-card>

    <el-card class="table-card" shadow="never">
      <div class="table-header">
        <el-button type="danger" :disabled="selectedRows.length === 0" @click="handleBatchDelete">
          <el-icon><Delete /></el-icon>
          批量删除 ({{ selectedRows.length }})
        </el-button>
      </div>
      <el-table 
        :data="exerciseList" 
        v-loading="loading" 
        style="width: 100%"
        @selection-change="handleSelectionChange"
        :header-cell-style="{ background: 'var(--color-bg-secondary)', color: 'var(--color-text-primary)' }"
      >
        <el-table-column type="selection" width="50" />
        <el-table-column prop="knowledge" label="知识点" min-width="180">
          <template #default="{ row }">
            <div class="exercise-name-cell">
              <el-icon class="exercise-icon"><Document /></el-icon>
              <span>{{ row.knowledge }}</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="subject" label="学科" width="100">
          <template #default="{ row }">
            <el-tag size="small" type="primary">{{ row.subject }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="grade" label="年级" width="100" />
        <el-table-column prop="difficulty" label="难度" width="80">
          <template #default="{ row }">
            <el-tag size="small" :type="getDifficultyTag(row.difficulty)">
              {{ getDifficultyText(row.difficulty) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="question_count" label="题数" width="80" />
        <el-table-column prop="created_at" label="创建时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" text @click="handleView(row)">
              <el-icon><View /></el-icon>
              查看
            </el-button>
            <el-button type="warning" size="small" text @click="handleRegenerate(row)">
              <el-icon><Refresh /></el-icon>
              重新生成
            </el-button>
            <el-button type="success" size="small" text @click="handleExport(row)">
              <el-icon><Download /></el-icon>
              导出
            </el-button>
            <el-button type="danger" size="small" text @click="handleDelete(row)">
              <el-icon><Delete /></el-icon>
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <div class="pagination-wrapper">
        <el-pagination
          v-model:current-page="pagination.page"
          v-model:page-size="pagination.size"
          :page-sizes="[10, 20, 50]"
          :total="total"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="handleSizeChange"
          @current-change="handlePageChange"
          background
        />
      </div>
    </el-card>

    <el-dialog v-model="detailVisible" title="习题详情" width="900px" destroy-on-close>
      <div v-if="currentExercise" class="exercise-detail">
        <div class="detail-header">
          <h2>{{ currentExercise.knowledge }}</h2>
          <div class="detail-tags">
            <el-tag>{{ currentExercise.subject }}</el-tag>
            <el-tag type="success">{{ currentExercise.grade }}</el-tag>
            <el-tag type="info">{{ getDifficultyText(currentExercise.difficulty) }}</el-tag>
          </div>
        </div>
        
        <div class="exercise-list-detail">
          <div 
            v-for="(item, index) in currentExercise.questions" 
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
      </div>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Search, Clock, Document, View, Delete, Download, CircleCheckFilled, InfoFilled, Refresh } from '@element-plus/icons-vue'
import { getExerciseHistory, getExerciseDetail, deleteExercise, exportExercises, generateExercises } from '@/api/exercise'

const router = useRouter()

const loading = ref(false)
const exerciseList = ref<any[]>([])
const total = ref(0)
const selectedRows = ref<any[]>([])
const detailVisible = ref(false)
const currentExercise = ref<any>(null)

const pagination = reactive({
  page: 1,
  size: 10
})

const filters = reactive({
  keyword: '',
  subject: '',
  grade: '',
  dateRange: [] as string[]
})

const subjectOptions = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治']
const primaryGrades = ['一年级', '二年级', '三年级', '四年级', '五年级', '六年级']
const middleGrades = ['七年级', '八年级', '九年级']
const highGrades = ['高一', '高二', '高三']

const formatDate = (dateStr: string) => {
  if (!dateStr) return '-'
  const date = new Date(dateStr)
  return date.toLocaleString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

const getDifficultyTag = (difficulty: string) => {
  const tagMap: Record<string, string> = {
    'easy': 'success',
    'medium': 'warning',
    'hard': 'danger'
  }
  return tagMap[difficulty] || 'info'
}

const getDifficultyText = (difficulty: string) => {
  const textMap: Record<string, string> = {
    'easy': '简单',
    'medium': '中等',
    'hard': '困难'
  }
  return textMap[difficulty] || difficulty
}

const fetchData = async () => {
  loading.value = true
  try {
    const response = await getExerciseHistory({
      page: pagination.page,
      size: pagination.size,
      subject: filters.subject || undefined,
      grade: filters.grade || undefined,
      keyword: filters.keyword || undefined
    })
    
    exerciseList.value = response.data.items || response.data.list || []
    total.value = response.data.total || 0
  } catch (error: any) {
    console.error('获取历史记录失败:', error)
    ElMessage.error('获取数据失败，请稍后重试')
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  pagination.page = 1
  fetchData()
}

const handlePageChange = (page: number) => {
  pagination.page = page
  fetchData()
}

const handleSizeChange = (size: number) => {
  pagination.size = size
  pagination.page = 1
  fetchData()
}

const handleView = async (row: any) => {
  try {
    const response = await getExerciseDetail(row.id)
    if (response.code === 0 && response.data) {
      currentExercise.value = response.data
      detailVisible.value = true
    } else {
      ElMessage.error(response.message || '获取详情失败')
    }
  } catch (error: any) {
    ElMessage.error(error.message || '获取详情失败')
  }
}

const handleExport = async (row: any) => {
  try {
    const res = await exportExercises(row.id)
    const blob = new Blob([res.data], { type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' })
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = `习题_${row.knowledge}_${formatDate(row.created_at)}.docx`
    link.click()
    window.URL.revokeObjectURL(url)
    ElMessage.success('导出成功')
  } catch (error) {
    ElMessage.error('导出失败')
  }
}

const handleRegenerate = (row: any) => {
  router.push({ 
    path: '/exercise', 
    query: { regenerate: 'true', subject: row.subject, grade: row.grade, knowledge: row.knowledge, difficulty: row.difficulty }
  })
}

const handleDelete = async (row: any) => {
  try {
    await ElMessageBox.confirm('确定要删除这条习题记录吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    const response = await deleteExercise(row.id)
    if (response.code === 0) {
      ElMessage.success('删除成功')
      fetchData()
    } else {
      ElMessage.error(response.message || '删除失败')
    }
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error(error.message || '删除失败')
    }
  }
}

const handleSelectionChange = (rows: any[]) => {
  selectedRows.value = rows
}

const handleBatchDelete = async () => {
  if (selectedRows.value.length === 0) return
  
  try {
    await ElMessageBox.confirm(`确定要删除选中的 ${selectedRows.value.length} 条习题记录吗？`, '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    for (const row of selectedRows.value) {
      await deleteExercise(row.id)
    }
    ElMessage.success('批量删除成功')
    selectedRows.value = []
    fetchData()
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error(error.message || '删除失败')
    }
  }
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

const getTypeTag = (type: string) => {
  const map: Record<string, string> = {
    choice: 'primary',
    fill: 'success',
    judge: 'warning',
    subjective: 'info'
  }
  return map[type] || 'info'
}

onMounted(() => {
  fetchData()
})
</script>

<style scoped lang="scss">
@import '@/assets/styles/variables.scss';

.exercise-history-page {
  max-width: 1400px;
  margin: 0 auto;
}

.page-header {
  position: relative;
  margin-bottom: var(--spacing-xl);
  padding: var(--spacing-xl);
  background: var(--gradient-success);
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

.filter-card {
  margin-bottom: var(--spacing-lg);
  border: none;
  border-radius: var(--radius-lg);

  :deep(.el-card__body) {
    padding: var(--spacing-lg);
  }
}

.filter-bar {
  display: flex;
  flex-wrap: wrap;
  gap: var(--spacing-md);
  align-items: center;

  .search-box {
    flex: 1;
    min-width: 280px;

    .search-input {
      max-width: 400px;
    }
  }

  .filter-options {
    display: flex;
    gap: var(--spacing-md);
    flex-wrap: wrap;

    .filter-select {
      width: 140px;
    }

    .date-picker {
      width: 280px;
    }
  }
}

.table-card {
  border: none;
  border-radius: var(--radius-lg);

  :deep(.el-card__body) {
    padding: 0;
  }

  .table-header {
    padding: 15px 20px;
    border-bottom: 1px solid #eee;
  }
}

.exercise-name-cell {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);

  .exercise-icon {
    color: var(--color-success);
  }
}

.exercise-detail {
  .detail-header {
    margin-bottom: 20px;
    padding-bottom: 15px;
    border-bottom: 1px solid #eee;

    h2 {
      margin: 0 0 10px;
      font-size: 20px;
      color: var(--color-text-primary);
    }

    .detail-tags {
      display: flex;
      gap: 8px;
    }
  }

  .exercise-list-detail {
    max-height: 60vh;
    overflow-y: auto;
  }

  .exercise-item {
    padding: 20px;
    margin-bottom: 15px;
    background: var(--color-bg-card);
    border: 1px solid var(--color-border);
    border-radius: var(--radius-md);

    .exercise-header {
      display: flex;
      align-items: center;
      gap: 12px;
      margin-bottom: 12px;

      .exercise-number {
        color: var(--color-text-secondary);
        font-size: 14px;
      }
    }

    .exercise-question {
      font-size: 15px;
      color: var(--color-text-primary);
      line-height: 1.7;
      margin-bottom: 15px;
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
      background: var(--color-bg-secondary);
      border: 1px solid var(--color-border);
      border-radius: var(--radius-md);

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
        color: var(--color-text-primary);
      }

      .correct-icon {
        color: var(--color-success);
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

    .exercise-analysis {
      margin-top: 15px;
      border: none;
      background: transparent;

      :deep(.el-collapse-item__header) {
        background: transparent;
        border: none;
        font-size: 14px;
      }

      :deep(.el-collapse-item__wrap) {
        background: transparent;
        border: none;
      }

      .analysis-header {
        display: flex;
        align-items: center;
        gap: var(--spacing-xs);
        color: var(--color-primary);
      }

      .analysis-content {
        font-size: var(--font-size-sm);
        color: var(--color-text-secondary);
        line-height: 1.7;
      }
    }
  }
}

.pagination-wrapper {
  padding: var(--spacing-lg);
  display: flex;
  justify-content: flex-end;
  background: var(--color-bg-card);
  border-radius: 0 0 var(--radius-lg) var(--radius-lg);
}

@media (max-width: 768px) {
  .filter-bar {
    flex-direction: column;
    align-items: stretch;

    .search-box {
      min-width: 100%;
    }

    .filter-options {
      .filter-select,
      .date-picker {
        width: 100%;
      }
    }
  }
}
</style>
