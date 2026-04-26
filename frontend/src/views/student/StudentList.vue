<template>
  <div class="student-page">
    <div class="page-header">
      <div class="header-content">
        <div class="header-icon-wrapper">
          <el-icon :size="28"><User /></el-icon>
        </div>
        <div class="header-text">
          <h1 class="page-title">学生管理</h1>
          <p class="page-description">管理学生信息，查看学习数据</p>
        </div>
      </div>
      <div class="header-decoration"></div>
    </div>

    <el-card class="filter-card" shadow="never">
      <div class="filter-bar">
        <div class="search-box">
          <el-input
            v-model="filters.keyword"
            placeholder="搜索学生姓名..."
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
        </div>
      </div>
    </el-card>

    <el-card class="table-card" shadow="never">
      <div class="table-header">
        <el-button type="primary" @click="handleAdd">
          <el-icon><Plus /></el-icon>
          添加学生
        </el-button>
        <el-button type="danger" :disabled="selectedRows.length === 0" @click="handleBatchDelete">
          <el-icon><Delete /></el-icon>
          批量删除 ({{ selectedRows.length }})
        </el-button>
      </div>
      <el-table 
        :data="studentList" 
        v-loading="loading" 
        style="width: 100%"
        @selection-change="handleSelectionChange"
        :header-cell-style="{ background: 'var(--color-bg-secondary)', color: 'var(--color-text-primary)' }"
      >
        <el-table-column type="selection" width="50" />
        <el-table-column prop="student_name" label="姓名" min-width="120">
          <template #default="{ row }">
            <div class="student-name-cell">
              <el-icon class="student-icon"><User /></el-icon>
              <span>{{ row.student_name }}</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="grade" label="年级" width="120">
          <template #default="{ row }">
            <el-tag size="small" type="primary">{{ row.grade || '未设置' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="subjects" label="学科" min-width="180">
          <template #default="{ row }">
            <el-tag 
              v-for="subject in (row.subjects || [])" 
              :key="subject" 
              size="small" 
              type="info"
              class="subject-tag"
            >
              {{ subject }}
            </el-tag>
            <span v-if="!row.subjects || row.subjects.length === 0" class="no-subjects">未设置</span>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="添加时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" text @click="handleEdit(row)">
              <el-icon><Edit /></el-icon>
              编辑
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

    <el-dialog
      v-model="dialogVisible"
      :title="isEdit ? '编辑学生' : '添加学生'"
      width="500px"
      :close-on-click-modal="false"
    >
      <el-form ref="formRef" :model="form" :rules="rules" label-width="80px">
        <el-form-item label="姓名" prop="student_name">
          <el-input v-model="form.student_name" placeholder="请输入学生姓名" />
        </el-form-item>
        <el-form-item label="年级" prop="grade">
          <el-select v-model="form.grade" placeholder="请选择年级" style="width: 100%">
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
        </el-form-item>
        <el-form-item label="学科">
          <el-select v-model="form.subjects" multiple placeholder="请选择学科" style="width: 100%">
            <el-option v-for="subject in subjectOptions" :key="subject" :label="subject" :value="subject" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="submitLoading">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox, type FormInstance } from 'element-plus'
import { User, Search, Plus, Edit, Delete } from '@element-plus/icons-vue'
import { getStudents, createStudent, updateStudent, deleteStudent, type Student } from '@/api/student'

const loading = ref(false)
const studentList = ref<Student[]>([])
const total = ref(0)
const selectedRows = ref<Student[]>([])
const dialogVisible = ref(false)
const isEdit = ref(false)
const submitLoading = ref(false)
const formRef = ref<FormInstance>()

const pagination = reactive({
  page: 1,
  size: 10
})

const filters = reactive({
  keyword: '',
  grade: ''
})

const form = reactive({
  id: '',
  student_name: '',
  grade: '',
  subjects: [] as string[]
})

const rules = {
  student_name: [{ required: true, message: '请输入学生姓名', trigger: 'blur' }]
}

const primaryGrades = ['一年级', '二年级', '三年级', '四年级', '五年级', '六年级']
const middleGrades = ['初一', '初二', '初三']
const highGrades = ['高一', '高二', '高三']
const subjectOptions = ['语文', '数学', '英语', '物理', '化学', '生物', '历史', '地理', '政治']

const fetchData = async () => {
  loading.value = true
  try {
    const response = await getStudents({
      page: pagination.page,
      size: pagination.size,
      keyword: filters.keyword || undefined,
      grade: filters.grade || undefined
    })
    if (response.data && response.data.data) {
      studentList.value = response.data.data.items || []
      total.value = response.data.data.total || 0
    }
  } catch (error: any) {
    ElMessage.error(error.message || '获取数据失败')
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
  fetchData()
}

const handleSelectionChange = (rows: Student[]) => {
  selectedRows.value = rows
}

const handleAdd = () => {
  isEdit.value = false
  form.id = ''
  form.student_name = ''
  form.grade = ''
  form.subjects = []
  dialogVisible.value = true
}

const handleEdit = (row: Student) => {
  isEdit.value = true
  form.id = row.id
  form.student_name = row.student_name
  form.grade = row.grade || ''
  form.subjects = row.subjects || []
  dialogVisible.value = true
}

const handleSubmit = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (!valid) return
    
    submitLoading.value = true
    try {
      if (isEdit.value) {
        await updateStudent(form.id, {
          student_name: form.student_name,
          grade: form.grade || undefined,
          subjects: form.subjects.length > 0 ? form.subjects : undefined
        })
        ElMessage.success('更新成功')
      } else {
        await createStudent({
          student_name: form.student_name,
          grade: form.grade || undefined,
          subjects: form.subjects.length > 0 ? form.subjects : undefined
        })
        ElMessage.success('添加成功')
      }
      dialogVisible.value = false
      fetchData()
    } catch (error: any) {
      ElMessage.error(error.message || '操作失败')
    } finally {
      submitLoading.value = false
    }
  })
}

const handleDelete = async (row: Student) => {
  try {
    await ElMessageBox.confirm('确定要删除该学生吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await deleteStudent(row.id)
    ElMessage.success('删除成功')
    fetchData()
  } catch (error: any) {
    if (error !== 'cancel') {
      ElMessage.error(error.message || '删除失败')
    }
  }
}

const handleBatchDelete = async () => {
  if (selectedRows.value.length === 0) return
  
  try {
    await ElMessageBox.confirm(`确定要删除选中的 ${selectedRows.value.length} 名学生吗？`, '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    for (const row of selectedRows.value) {
      await deleteStudent(row.id)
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

onMounted(() => {
  fetchData()
})
</script>

<style scoped lang="scss">
@import '@/assets/styles/variables.scss';

.student-page {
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
      width: 150px;
    }

    .date-picker {
      width: 260px;
    }
  }
}

.table-card {
  border: none;
  border-radius: var(--radius-lg);

  .table-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: var(--spacing-md);
  }

  .student-name-cell {
    display: flex;
    align-items: center;
    gap: var(--spacing-sm);

    .student-icon {
      color: var(--color-primary);
    }
  }

  .subject-tag {
    margin-right: 4px;
    margin-bottom: 2px;
  }

  .no-subjects {
    color: var(--color-text-secondary);
    font-size: var(--font-size-sm);
  }
}

.pagination-wrapper {
  margin-top: var(--spacing-lg);
  display: flex;
  justify-content: flex-end;
}
</style>
