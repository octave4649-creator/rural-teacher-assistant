<template>
  <div class="homework-history-page">
    <div class="page-header">
      <div class="header-content">
        <div class="header-icon-wrapper">
          <el-icon :size="28"><Clock /></el-icon>
        </div>
        <div class="header-text">
          <h1 class="page-title">作业历史</h1>
          <p class="page-description">查看和管理已批改的作业记录</p>
        </div>
      </div>
      <div class="header-decoration"></div>
    </div>

    <el-card class="filter-card" shadow="never">
      <div class="filter-bar">
        <div class="search-box">
          <el-input
            v-model="filters.keyword"
            placeholder="搜索班级..."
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
        :data="homeworkList" 
        v-loading="loading" 
        style="width: 100%"
        @selection-change="handleSelectionChange"
        :header-cell-style="{ background: 'var(--color-bg-secondary)', color: 'var(--color-text-primary)' }"
      >
        <el-table-column type="selection" width="50" />
        <el-table-column prop="class_name" label="班级" min-width="120">
          <template #default="{ row }">
            <div class="homework-name-cell">
              <el-icon class="homework-icon"><School /></el-icon>
              <span>{{ row.class_name }}</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="subject" label="学科" width="100">
          <template #default="{ row }">
            <el-tag size="small" type="primary">{{ row.subject }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="total_score" label="总分" width="80">
          <template #default="{ row }">
            <span class="score-text">{{ row.total_score || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="correct_count" label="正确" width="80">
          <template #default="{ row }">
            <el-tag size="small" type="success">{{ row.correct_count || 0 }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="incorrect_count" label="错误" width="80">
          <template #default="{ row }">
            <el-tag size="small" type="danger">{{ row.incorrect_count || 0 }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="批改时间" width="180">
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
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Search, Clock, School, View, Delete, Download } from '@element-plus/icons-vue'
import { getHomeworkHistory, deleteHomework, exportHomeworkReport } from '@/api/homework'

const router = useRouter()

const loading = ref(false)
const homeworkList = ref<any[]>([])
const total = ref(0)
const selectedRows = ref<any[]>([])

const pagination = reactive({
  page: 1,
  size: 10
})

const filters = reactive({
  keyword: '',
  subject: '',
  dateRange: [] as string[]
})

const subjectOptions = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治']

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

const fetchData = async () => {
  loading.value = true
  try {
    const response = await getHomeworkHistory({
      page: pagination.page,
      size: pagination.size,
      subject: filters.subject || undefined,
      keyword: filters.keyword || undefined
    })
    
    homeworkList.value = response.data.items || []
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

const handleView = (row: any) => {
  router.push({ 
    path: '/homework', 
    query: { id: row.id } 
  })
}

const handleExport = async (row: any) => {
  try {
    const response = await exportHomeworkReport(row.id)
    const blob = new Blob([response.data as any], { type: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' })
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = `作业报告_${row.class_name}_${formatDate(row.created_at)}.docx`
    link.click()
    window.URL.revokeObjectURL(url)
    ElMessage.success('导出成功')
  } catch (error) {
    ElMessage.error('导出失败')
  }
}

const handleDelete = async (row: any) => {
  try {
    await ElMessageBox.confirm('确定要删除这条作业记录吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    const response = await deleteHomework(row.id)
    if (response.data.code === 0) {
      ElMessage.success('删除成功')
      fetchData()
    } else {
      ElMessage.error(response.data.message || '删除失败')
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
    await ElMessageBox.confirm(`确定要删除选中的 ${selectedRows.value.length} 条作业记录吗？`, '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    for (const row of selectedRows.value) {
      await deleteHomework(row.id)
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

onMounted(() => {
  fetchData()
})
</script>

<style scoped lang="scss">
@import '@/assets/styles/variables.scss';

.homework-history-page {
  max-width: 1400px;
  margin: 0 auto;
}

.page-header {
  position: relative;
  margin-bottom: var(--spacing-xl);
  padding: var(--spacing-xl);
  background: var(--gradient-warning);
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

.table-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: var(--spacing-md);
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
}

.homework-name-cell {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);

  .homework-icon {
    color: var(--color-warning);
  }
}

.score-text {
  font-weight: 600;
  color: var(--color-primary);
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
