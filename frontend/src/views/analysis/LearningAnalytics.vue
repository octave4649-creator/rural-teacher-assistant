<template>
  <div class="analysis-page">
    <div class="page-header">
      <div class="header-content">
        <div class="header-icon-wrapper">
          <el-icon :size="28"><DataAnalysis /></el-icon>
        </div>
        <div class="header-text">
          <h1 class="page-title">学情分析</h1>
          <p class="page-description">可视化展示学生学习数据，精准把握班级学情</p>
        </div>
      </div>
      <div class="header-decoration"></div>
    </div>

    <div class="stats-grid" v-loading="loading">
      <div class="stat-card">
        <div class="stat-icon students">
          <el-icon><User /></el-icon>
        </div>
        <div class="stat-content">
          <span class="stat-value">{{ stats.total_students || 0 }}</span>
          <span class="stat-label">学生总数</span>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-icon exercises">
          <el-icon><Document /></el-icon>
        </div>
        <div class="stat-content">
          <span class="stat-value">{{ stats.total_homeworks || 0 }}</span>
          <span class="stat-label">完成作业</span>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-icon avg-score">
          <el-icon><TrendCharts /></el-icon>
        </div>
        <div class="stat-content">
          <span class="stat-value">{{ stats.average_score || 0 }}</span>
          <span class="stat-label">平均分数</span>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-icon rate">
          <el-icon><SuccessFilled /></el-icon>
        </div>
        <div class="stat-content">
          <span class="stat-value">{{ stats.completion_rate || 0 }}%</span>
          <span class="stat-label">作业提交率</span>
        </div>
      </div>
    </div>

    <div class="charts-grid">
      <el-card class="chart-card" shadow="never">
        <template #header>
          <div class="chart-header">
            <span class="chart-title">成绩趋势</span>
            <el-radio-group v-model="timeRange" size="small" class="time-selector" @change="fetchData">
              <el-radio-button label="7">本周</el-radio-button>
              <el-radio-button label="30">本月</el-radio-button>
              <el-radio-button label="90">本学期</el-radio-button>
            </el-radio-group>
          </div>
        </template>
        <div class="chart-container">
          <div class="real-chart score-trend" v-if="stats.score_trend && stats.score_trend.length > 0">
            <div class="chart-bars">
              <div 
                class="bar" 
                v-for="(item, index) in stats.score_trend" 
                :key="index"
                :style="{ height: (item.score / 100 * 100) + '%' }"
                :title="`${item.date}: ${item.score}分`"
              >
                <span class="bar-value">{{ item.score }}</span>
              </div>
            </div>
            <div class="chart-labels">
              <span v-for="item in stats.score_trend" :key="item.date">{{ item.date.slice(5) }}</span>
            </div>
          </div>
          <div v-else class="empty-chart">
            <el-empty description="暂无成绩趋势数据" :image-size="80" />
          </div>
        </div>
      </el-card>

      <el-card class="chart-card" shadow="never">
        <template #header>
          <div class="chart-header">
            <span class="chart-title">知识点掌握情况</span>
          </div>
        </template>
        <div class="chart-container">
          <div class="knowledge-chart" v-if="stats.subject_distribution && stats.subject_distribution.length > 0">
            <div 
              class="knowledge-item" 
              v-for="(item, index) in stats.subject_distribution" 
              :key="item.name"
            >
              <div class="knowledge-info">
                <span class="knowledge-name">{{ item.name }}</span>
                <span class="knowledge-rate">{{ item.value }}</span>
              </div>
              <el-progress 
                :percentage="getSubjectPercentage(item.value)" 
                :stroke-width="10"
                :show-text="false"
                :color="subjectColors[index % subjectColors.length]"
              />
            </div>
          </div>
          <div v-else class="empty-chart">
            <el-empty description="暂无知识点数据" :image-size="80" />
          </div>
        </div>
      </el-card>

      <el-card class="chart-card wide" shadow="never">
        <template #header>
          <div class="chart-header">
            <span class="chart-title">最近活动</span>
          </div>
        </template>
        <div class="chart-container">
          <div class="recent-activities" v-if="stats.recent_activities && stats.recent_activities.length > 0">
            <div 
              class="activity-item" 
              v-for="(activity, index) in stats.recent_activities" 
              :key="index"
            >
              <div class="activity-icon" :class="activity.type">
                <el-icon v-if="activity.type === 'homework'"><Document /></el-icon>
                <el-icon v-else-if="activity.type === 'lesson'"><Reading /></el-icon>
                <el-icon v-else><EditPen /></el-icon>
              </div>
              <div class="activity-content">
                <div class="activity-title">{{ activity.title }}</div>
                <div class="activity-meta">
                  <span v-if="activity.student">{{ activity.student }}</span>
                  <span v-if="activity.score">得分: {{ activity.score }}</span>
                  <span>{{ formatDate(activity.created_at) }}</span>
                </div>
              </div>
            </div>
          </div>
          <div v-else class="empty-chart">
            <el-empty description="暂无活动记录" :image-size="80" />
          </div>
        </div>
      </el-card>

      <el-card class="chart-card" shadow="never">
        <template #header>
          <div class="chart-header">
            <span class="chart-title">数据统计</span>
          </div>
        </template>
        <div class="chart-container">
          <div class="data-summary">
            <div class="summary-item">
              <span class="summary-label">教案数量</span>
              <span class="summary-value">{{ stats.total_lessons || 0 }}</span>
            </div>
            <div class="summary-item">
              <span class="summary-label">习题数量</span>
              <span class="summary-value">{{ stats.total_exercises || 0 }}</span>
            </div>
            <div class="summary-item">
              <span class="summary-label">作业数量</span>
              <span class="summary-value">{{ stats.total_homeworks || 0 }}</span>
            </div>
            <div class="summary-item">
              <span class="summary-label">学生数量</span>
              <span class="summary-value">{{ stats.total_students || 0 }}</span>
            </div>
          </div>
        </div>
      </el-card>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { 
  DataAnalysis, User, Document, TrendCharts, SuccessFilled, 
  Reading, EditPen
} from '@element-plus/icons-vue'
import { getAnalysisStats, type AnalysisStats } from '@/api/analysis'

const loading = ref(false)
const timeRange = ref('30')

const stats = reactive<AnalysisStats>({
  total_students: 0,
  total_homeworks: 0,
  total_lessons: 0,
  total_exercises: 0,
  average_score: 0,
  completion_rate: 0,
  recent_activities: [],
  subject_distribution: [],
  score_trend: []
})

const subjectColors = ['#10B981', '#3B82F6', '#8B5CF6', '#F59E0B', '#EF4444', '#EC4899']

const fetchData = async () => {
  loading.value = true
  try {
    const days = parseInt(timeRange.value)
    const response = await getAnalysisStats({ days })
    if (response.data && response.data.data) {
      Object.assign(stats, response.data.data)
    }
  } catch (error: any) {
    ElMessage.error(error.message || '获取数据失败')
  } finally {
    loading.value = false
  }
}

const getSubjectPercentage = (value: number) => {
  if (!stats.subject_distribution || stats.subject_distribution.length === 0) return 0
  const maxValue = Math.max(...stats.subject_distribution.map(s => s.value))
  return maxValue > 0 ? Math.round((value / maxValue) * 100) : 0
}

const formatDate = (dateStr: string) => {
  if (!dateStr) return '-'
  const date = new Date(dateStr)
  return date.toLocaleString('zh-CN', {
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
.analysis-page {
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

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: var(--spacing-lg);
  margin-bottom: var(--spacing-xl);

  @media (max-width: 1200px) {
    grid-template-columns: repeat(2, 1fr);
  }

  @media (max-width: 600px) {
    grid-template-columns: 1fr;
  }
}

.stat-card {
  background: white;
  border-radius: var(--radius-lg);
  padding: var(--spacing-lg);
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  transition: transform 0.2s, box-shadow 0.2s;

  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  }

  .stat-icon {
    width: 48px;
    height: 48px;
    border-radius: var(--radius-md);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;

    &.students {
      background: #EEF2FF;
      color: #4F46E5;
    }

    &.exercises {
      background: #F0FDF4;
      color: #10B981;
    }

    &.avg-score {
      background: #FEF3C7;
      color: #F59E0B;
    }

    &.rate {
      background: #DBEAFE;
      color: #3B82F6;
    }
  }

  .stat-content {
    flex: 1;

    .stat-value {
      display: block;
      font-size: var(--font-size-2xl);
      font-weight: 600;
      color: var(--color-text-primary);
      line-height: 1.2;
    }

    .stat-label {
      font-size: var(--font-size-sm);
      color: var(--color-text-secondary);
    }
  }
}

.charts-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: var(--spacing-lg);

  @media (max-width: 900px) {
    grid-template-columns: 1fr;
  }
}

.chart-card {
  &.wide {
    grid-column: span 2;

    @media (max-width: 900px) {
      grid-column: span 1;
    }
  }

  :deep(.el-card__header) {
    padding: var(--spacing-md) var(--spacing-lg);
    border-bottom: 1px solid var(--color-border);
  }

  .chart-header {
    display: flex;
    justify-content: space-between;
    align-items: center;

    .chart-title {
      font-size: var(--font-size-base);
      font-weight: 600;
      color: var(--color-text-primary);
    }
  }

  .chart-container {
    min-height: 250px;
  }
}

.real-chart {
  height: 200px;
  display: flex;
  flex-direction: column;

  .chart-bars {
    flex: 1;
    display: flex;
    align-items: flex-end;
    gap: 8px;
    padding: 0 10px;

    .bar {
      flex: 1;
      background: linear-gradient(180deg, #4F46E5 0%, #818CF8 100%);
      border-radius: 4px 4px 0 0;
      min-height: 20px;
      position: relative;
      transition: all 0.3s;
      cursor: pointer;

      &:hover {
        background: linear-gradient(180deg, #4338CA 0%, #6366F1 100%);

        .bar-value {
          opacity: 1;
        }
      }

      .bar-value {
        position: absolute;
        top: -24px;
        left: 50%;
        transform: translateX(-50%);
        font-size: 12px;
        color: #4F46E5;
        font-weight: 600;
        opacity: 0;
        transition: opacity 0.2s;
      }
    }
  }

  .chart-labels {
    display: flex;
    justify-content: space-around;
    padding: 8px 10px 0;
    font-size: 12px;
    color: var(--color-text-secondary);
  }
}

.empty-chart {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 200px;
}

.knowledge-chart {
  .knowledge-item {
    margin-bottom: var(--spacing-md);

    &:last-child {
      margin-bottom: 0;
    }

    .knowledge-info {
      display: flex;
      justify-content: space-between;
      margin-bottom: 6px;

      .knowledge-name {
        font-size: var(--font-size-sm);
        color: var(--color-text-primary);
      }

      .knowledge-rate {
        font-size: var(--font-size-sm);
        color: var(--color-text-secondary);
      }
    }
  }
}

.recent-activities {
  .activity-item {
    display: flex;
    align-items: center;
    gap: var(--spacing-md);
    padding: var(--spacing-md) 0;
    border-bottom: 1px solid var(--color-border-light);

    &:last-child {
      border-bottom: none;
    }

    .activity-icon {
      width: 40px;
      height: 40px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 18px;

      &.homework {
        background: #F0FDF4;
        color: #10B981;
      }

      &.lesson {
        background: #EEF2FF;
        color: #4F46E5;
      }

      &.exercise {
        background: #FEF3C7;
        color: #F59E0B;
      }
    }

    .activity-content {
      flex: 1;

      .activity-title {
        font-size: var(--font-size-sm);
        font-weight: 500;
        color: var(--color-text-primary);
        margin-bottom: 4px;
      }

      .activity-meta {
        font-size: 12px;
        color: var(--color-text-secondary);
        display: flex;
        gap: var(--spacing-sm);

        span {
          &:not(:first-child)::before {
            content: '•';
            margin-right: 6px;
          }
        }
      }
    }
  }
}

.data-summary {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: var(--spacing-lg);

  .summary-item {
    text-align: center;
    padding: var(--spacing-lg);
    background: var(--color-bg-secondary);
    border-radius: var(--radius-md);

    .summary-label {
      display: block;
      font-size: var(--font-size-sm);
      color: var(--color-text-secondary);
      margin-bottom: var(--spacing-xs);
    }

    .summary-value {
      font-size: var(--font-size-2xl);
      font-weight: 600;
      color: var(--color-text-primary);
    }
  }
}
</style>
