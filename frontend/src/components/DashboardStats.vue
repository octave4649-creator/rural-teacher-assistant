<template>
  <div class="dashboard-stats">
    <el-row :gutter="20">
      <el-col :xs="12" :sm="12" :md="6" :lg="6" :xl="6" v-for="stat in stats" :key="stat.key">
        <div class="stat-card" :class="stat.type">
          <div class="stat-icon">
            <el-icon :size="28"><component :is="stat.icon" /></el-icon>
          </div>
          <div class="stat-content">
            <div class="stat-value">{{ stat.value }}</div>
            <div class="stat-label">{{ stat.label }}</div>
            <div class="stat-trend" v-if="stat.trend">
              <span :class="stat.trend > 0 ? 'up' : 'down'">
                <el-icon><component :is="stat.trend > 0 ? 'ArrowUp' : 'ArrowDown'" /></el-icon>
                {{ Math.abs(stat.trend) }}%
              </span>
              <span class="trend-label">较上周</span>
            </div>
          </div>
        </div>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="chart-row">
      <el-col :xs="24" :lg="16">
        <el-card class="chart-card">
          <template #header>
            <div class="card-header">
              <span>使用趋势</span>
              <el-radio-group v-model="trendPeriod" size="small">
                <el-radio-button label="week">本周</el-radio-button>
                <el-radio-button label="month">本月</el-radio-button>
                <el-radio-button label="year">本年</el-radio-button>
              </el-radio-group>
            </div>
          </template>
          <div class="chart-container" ref="trendChartRef"></div>
        </el-card>
      </el-col>
      <el-col :xs="24" :lg="8">
        <el-card class="chart-card">
          <template #header>
            <div class="card-header">
              <span>内容分布</span>
            </div>
          </template>
          <div class="chart-container" ref="pieChartRef"></div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20">
      <el-col :xs="24" :lg="12">
        <el-card class="activity-card">
          <template #header>
            <div class="card-header">
              <span>最近活动</span>
            </div>
          </template>
          <div class="activity-list">
            <div class="activity-item" v-for="item in recentActivities" :key="item.id">
              <div class="activity-icon" :class="item.type">
                <el-icon><component :is="getActivityIcon(item.type)" /></el-icon>
              </div>
              <div class="activity-content">
                <div class="activity-title">{{ item.title }}</div>
                <div class="activity-time">{{ item.time }}</div>
              </div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :xs="24" :lg="12">
        <el-card class="quick-actions-card">
          <template #header>
            <div class="card-header">
              <span>快捷操作</span>
            </div>
          </template>
          <div class="quick-actions">
            <div class="action-item" v-for="action in quickActions" :key="action.key" @click="handleAction(action)">
              <div class="action-icon" :style="{ background: action.color }">
                <el-icon :size="24"><component :is="action.icon" /></el-icon>
              </div>
              <div class="action-label">{{ action.label }}</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, watch } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { 
  Document, 
  List, 
  Ticket, 
  User, 
  ArrowUp, 
  ArrowDown,
  Plus,
  Edit,
  DataAnalysis,
  Clock
} from '@element-plus/icons-vue'
import { getDashboardStats, getRecentActivities } from '@/api/dashboard'

const router = useRouter()
const trendPeriod = ref('week')
const trendChartRef = ref<HTMLElement>()
const pieChartRef = ref<HTMLElement>()
const loading = ref(false)

const stats = ref([
  { key: 'lessons', label: '教案总数', value: 0, icon: Document, type: 'primary', trend: 0 },
  { key: 'exercises', label: '习题总数', value: 0, icon: List, type: 'success', trend: 0 },
  { key: 'homework', label: '批改作业', value: 0, icon: Ticket, type: 'warning', trend: 0 },
  { key: 'users', label: '当前用户', value: 1, icon: User, type: 'info', trend: 0 }
])

const recentActivities = ref<Array<{id: number | string; type: string; title: string; time: string}>>([])

const loadStats = async () => {
  try {
    loading.value = true
    const [statsRes, activitiesRes] = await Promise.all([
      getDashboardStats(),
      getRecentActivities(5)
    ])
    
    if (statsRes.data.code === 0) {
      const data = statsRes.data.data.stats
      stats.value = [
        { key: 'lessons', label: '教案总数', value: data.lessons.total, icon: Document, type: 'primary', trend: data.lessons.trend },
        { key: 'exercises', label: '习题总数', value: data.exercises.total, icon: List, type: 'success', trend: data.exercises.trend },
        { key: 'homework', label: '批改作业', value: data.homework.total, icon: Ticket, type: 'warning', trend: data.homework.trend },
        { key: 'users', label: '当前用户', value: data.users.active, icon: User, type: 'info', trend: data.users.trend }
      ]
    }
    
    if (activitiesRes.data.code === 0) {
      recentActivities.value = activitiesRes.data.data.activities.map((item: any, index: number) => ({
        id: item.id || index,
        type: item.type,
        title: item.title,
        time: item.time_str
      }))
    }
  } catch (error) {
    console.error('加载统计数据失败:', error)
    recentActivities.value = []
  } finally {
    loading.value = false
  }
}

const quickActions = [
  { key: 'lesson', label: '新建教案', icon: Edit, color: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)' },
  { key: 'exercise', label: '生成习题', icon: Plus, color: 'linear-gradient(135deg, #67c23a 0%, #85ce61 100%)' },
  { key: 'homework', label: '批改作业', icon: Ticket, color: 'linear-gradient(135deg, #e6a23c 0%, #ebb563 100%)' },
  { key: 'analysis', label: '学情分析', icon: DataAnalysis, color: 'linear-gradient(135deg, #409eff 0%, #66b1ff 100%)' }
]

const getActivityIcon = (type: string) => {
  const iconMap: Record<string, any> = {
    lesson: Document,
    exercise: List,
    homework: Ticket,
    analysis: DataAnalysis
  }
  return iconMap[type] || Clock
}

const handleAction = (action: any) => {
  const routeMap: Record<string, string> = {
    lesson: '/lesson',
    exercise: '/exercise',
    homework: '/homework',
    analysis: '/analysis'
  }
  router.push(routeMap[action.key])
}

const initCharts = () => {
  console.log('Charts initialized')
}

onMounted(() => {
  loadStats()
  initCharts()
})

watch(trendPeriod, () => {
  initCharts()
})
</script>

<style scoped lang="scss">
.dashboard-stats {
  padding: 20px;
}

.stat-card {
  display: flex;
  align-items: center;
  padding: 20px;
  background: var(--color-bg-card);
  border-radius: 12px;
  margin-bottom: 20px;
  box-shadow: var(--shadow-sm);
  transition: transform 0.3s, box-shadow 0.3s;
  cursor: pointer;

  &:hover {
    transform: translateY(-4px);
    box-shadow: var(--shadow-md);
  }

  .stat-icon {
    width: 60px;
    height: 60px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-right: 16px;
    color: white;
  }

  &.primary .stat-icon { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
  &.success .stat-icon { background: linear-gradient(135deg, #67c23a 0%, #85ce61 100%); }
  &.warning .stat-icon { background: linear-gradient(135deg, #e6a23c 0%, #ebb563 100%); }
  &.info .stat-icon { background: linear-gradient(135deg, #909399 0%, #a6a9ad 100%); }

  .stat-content {
    flex: 1;
  }

  .stat-value {
    font-size: 28px;
    font-weight: 600;
    color: var(--color-text-primary);
  }

  .stat-label {
    font-size: 14px;
    color: var(--color-text-secondary);
    margin-top: 4px;
  }

  .stat-trend {
    display: flex;
    align-items: center;
    margin-top: 8px;
    font-size: 12px;

    .up { color: #67c23a; }
    .down { color: #f56c6c; }

    .trend-label {
      color: var(--color-text-tertiary);
      margin-left: 8px;
    }
  }
}

.chart-row {
  margin-bottom: 20px;
}

.chart-card, .activity-card, .quick-actions-card {
  height: 100%;
  margin-bottom: 20px;

  :deep(.el-card__header) {
    padding: 14px 20px;
    border-bottom: 1px solid var(--color-border-light);
  }
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: 500;
}

.chart-container {
  height: 300px;
}

.activity-list {
  .activity-item {
    display: flex;
    align-items: center;
    padding: 12px 0;
    border-bottom: 1px solid var(--color-border-light);

    &:last-child {
      border-bottom: none;
    }
  }

  .activity-icon {
    width: 36px;
    height: 36px;
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-right: 12px;
    color: white;

    &.lesson { background: #667eea; }
    &.exercise { background: #67c23a; }
    &.homework { background: #e6a23c; }
    &.analysis { background: #409eff; }
  }

  .activity-title {
    font-size: 14px;
    color: var(--color-text-primary);
  }

  .activity-time {
    font-size: 12px;
    color: var(--color-text-tertiary);
    margin-top: 4px;
  }
}

.quick-actions {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;

  .action-item {
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 20px;
    background: var(--color-bg-secondary);
    border-radius: 12px;
    cursor: pointer;
    transition: transform 0.3s;

    &:hover {
      transform: scale(1.02);
    }
  }

  .action-icon {
    width: 56px;
    height: 56px;
    border-radius: 16px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 12px;
    color: white;
  }

  .action-label {
    font-size: 14px;
    color: var(--color-text-primary);
    font-weight: 500;
  }
}
</style>
