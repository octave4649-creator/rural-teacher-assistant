<template>
  <div class="lesson-history-page">
    <div class="page-header">
      <div class="header-content">
        <div class="header-icon-wrapper">
          <el-icon :size="28"><Clock /></el-icon>
        </div>
        <div class="header-text">
          <h1 class="page-title">教案历史</h1>
          <p class="page-description">查看和管理已生成的教案记录</p>
        </div>
      </div>
      <div class="header-decoration"></div>
    </div>

    <el-card class="filter-card" shadow="never">
      <div class="filter-bar">
        <div class="search-box">
          <el-input
            v-model="filters.keyword"
            placeholder="搜索教案名称..."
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
        :data="lessonList" 
        v-loading="loading" 
        style="width: 100%"
        @selection-change="handleSelectionChange"
        :header-cell-style="{ background: 'var(--color-bg-secondary)', color: 'var(--color-text-primary)' }"
      >
        <el-table-column type="selection" width="50" />
        <el-table-column prop="lesson_name" label="课时名称" min-width="180">
          <template #default="{ row }">
            <div class="lesson-name-cell">
              <el-icon class="lesson-icon"><Document /></el-icon>
              <span>{{ row.lesson_name }}</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="subject" label="学科" width="100">
          <template #default="{ row }">
            <el-tag size="small" type="primary">{{ row.subject }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="grade" label="年级" width="100" />
        <el-table-column prop="textbook" label="教材版本" width="120" />
        <el-table-column prop="lesson_type" label="类型" width="100">
          <template #default="{ row }">
            <el-tag size="small" :type="getLessonTypeTag(row.lesson_type)">
              {{ getLessonTypeText(row.lesson_type) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" text @click="handleView(row)">
              <el-icon><View /></el-icon>
              查看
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

    <el-dialog v-model="detailVisible" title="教案详情" width="900px" destroy-on-close>
      <div v-if="currentLesson" class="lesson-detail">
        <div class="detail-header">
          <h2>{{ currentLesson.lesson_name }}</h2>
          <div class="detail-tags">
            <el-tag>{{ currentLesson.subject }}</el-tag>
            <el-tag type="success">{{ currentLesson.grade }}</el-tag>
            <el-tag type="info">{{ currentLesson.textbook }}</el-tag>
          </div>
        </div>
        
        <el-tabs v-model="activeDetailTab">
          <el-tab-pane label="教学目标" name="objectives">
            <div class="detail-section">
              <div v-if="currentLesson.objectives">
                <h4>知识与技能</h4>
                <ul><li v-for="(item, idx) in currentLesson.objectives.knowledge" :key="idx">{{ item }}</li></ul>
                <h4>过程与方法</h4>
                <ul><li v-for="(item, idx) in currentLesson.objectives.process" :key="idx">{{ item }}</li></ul>
                <h4>情感态度与价值观</h4>
                <ul><li v-for="(item, idx) in currentLesson.objectives.emotion" :key="idx">{{ item }}</li></ul>
              </div>
            </div>
          </el-tab-pane>
          
          <el-tab-pane label="教学重点" name="keypoints">
            <div class="detail-section">
              <ul><li v-for="(item, idx) in currentLesson.key_points" :key="idx">{{ item }}</li></ul>
            </div>
          </el-tab-pane>
          
          <el-tab-pane label="教学难点" name="difficultpoints">
            <div class="detail-section">
              <ul><li v-for="(item, idx) in currentLesson.difficult_points" :key="idx">{{ item }}</li></ul>
            </div>
          </el-tab-pane>
          
          <el-tab-pane label="教学过程" name="process">
            <div class="detail-section">
              <div v-if="currentLesson.process">
                <div v-if="currentLesson.process.intro" class="process-item">
                  <h4>导入</h4>
                  <p>{{ currentLesson.process.intro }}</p>
                </div>
                <div v-if="currentLesson.process.newContent" class="process-item">
                  <h4>新授</h4>
                  <p>{{ currentLesson.process.newContent }}</p>
                </div>
                <div v-if="currentLesson.process.practice" class="process-item">
                  <h4>练习</h4>
                  <p>{{ currentLesson.process.practice }}</p>
                </div>
                <div v-if="currentLesson.process.summary" class="process-item">
                  <h4>小结</h4>
                  <p>{{ currentLesson.process.summary }}</p>
                </div>
                <div v-if="currentLesson.process.homework" class="process-item">
                  <h4>作业</h4>
                  <p>{{ currentLesson.process.homework }}</p>
                </div>
              </div>
            </div>
          </el-tab-pane>
          
          <el-tab-pane label="板书设计" name="blackboard">
            <div class="detail-section">
              <pre class="blackboard-content">{{ currentLesson.blackboard }}</pre>
            </div>
          </el-tab-pane>
        </el-tabs>
      </div>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Search, Clock, Document, View, Delete } from '@element-plus/icons-vue'
import type { LessonPlanResponse } from '@/types/lesson'
import { getLessonHistory, deleteLesson, getLessonDetail } from '@/api/lesson'

const router = useRouter()

const loading = ref(false)
const lessonList = ref<LessonPlanResponse[]>([])
const total = ref(0)

const detailVisible = ref(false)
const currentLesson = ref<LessonPlanResponse | null>(null)
const activeDetailTab = ref('objectives')
const selectedRows = ref<LessonPlanResponse[]>([])

const handleSelectionChange = (rows: LessonPlanResponse[]) => {
  selectedRows.value = rows
}

const handleBatchDelete = async () => {
  if (selectedRows.value.length === 0) return
  
  try {
    await ElMessageBox.confirm(`确定要删除选中的 ${selectedRows.value.length} 条教案记录吗？`, '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    const ids = selectedRows.value.map(row => row.id)
    for (const id of ids) {
      await deleteLesson(id)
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

const getLessonTypeTag = (type: string) => {
  const tagMap: Record<string, string> = {
    'new': 'primary',
    'review': 'success',
    'practice': 'warning'
  }
  return tagMap[type] || 'info'
}

const getLessonTypeText = (type: string) => {
  const textMap: Record<string, string> = {
    'new': '新授课',
    'review': '复习课',
    'practice': '练习课'
  }
  return textMap[type] || type
}

const fetchData = async () => {
  loading.value = true
  try {
    const response = await getLessonHistory({
      page: pagination.page,
      size: pagination.size,
      subject: filters.subject || undefined,
      grade: filters.grade || undefined,
      keyword: filters.keyword || undefined
    })
    
    lessonList.value = response.data.data?.items || response.data.items || []
    total.value = response.data.data?.total || response.data.total || 0
  } catch (error: any) {
    console.error('获取历史记录失败:', error)
    const errorMsg = error.response?.data?.message || error.message || '获取数据失败'
    ElMessage.error(`获取历史记录失败: ${errorMsg}`)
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

const handleView = async (row: LessonPlanResponse) => {
  try {
    const response = await getLessonDetail(row.id)
    if (response.code === 0 && response.data) {
      currentLesson.value = response.data
      detailVisible.value = true
      activeDetailTab.value = 'objectives'
    } else {
      ElMessage.error(response.message || '获取教案详情失败')
    }
  } catch (error) {
    console.error('获取教案详情失败:', error)
    ElMessage.error('获取教案详情失败')
  }
}

const handleDelete = async (row: LessonPlanResponse) => {
  try {
    await ElMessageBox.confirm('确定要删除这条教案记录吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    const response = await deleteLesson(row.id)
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

onMounted(() => {
  fetchData()
})
</script>

<style scoped lang="scss">
@import '@/assets/styles/variables.scss';

.lesson-history-page {
  max-width: 1400px;
  margin: 0 auto;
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

.lesson-name-cell {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);

  .lesson-icon {
    color: var(--color-primary);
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

.lesson-detail {
  .detail-header {
    margin-bottom: 20px;
    h2 {
      margin: 0 0 10px;
      font-size: 20px;
    }
    .detail-tags {
      display: flex;
      gap: 8px;
    }
  }
  
  .detail-section {
    h4 {
      margin: 15px 0 8px;
      color: #409eff;
      font-size: 14px;
    }
    ul {
      margin: 0;
      padding-left: 20px;
      li {
        margin: 5px 0;
        line-height: 1.8;
      }
    }
    .process-item {
      margin-bottom: 15px;
      padding: 10px;
      background: #f5f7fa;
      border-radius: 8px;
      h4 {
        margin: 0 0 8px;
        color: #67c23a;
      }
      p {
        margin: 0;
        line-height: 1.8;
      }
    }
    .blackboard-content {
      padding: 15px;
      background: #f5f7fa;
      border-radius: 8px;
      white-space: pre-wrap;
      font-family: inherit;
    }
  }
}
</style>
