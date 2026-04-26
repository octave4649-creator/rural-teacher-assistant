<template>
  <div class="notifications-page">
    <div class="page-header">
      <div class="header-content">
        <div class="header-icon-wrapper">
          <el-icon :size="28"><Bell /></el-icon>
        </div>
        <div class="header-text">
          <h1 class="page-title">通知中心</h1>
          <p class="page-description">查看系统通知和消息提醒</p>
        </div>
      </div>
      <div class="header-decoration"></div>
    </div>

    <div class="content-section">
      <el-card class="filter-card" shadow="never">
        <div class="filter-bar">
          <el-radio-group v-model="filterType" size="default">
            <el-radio-button label="all">全部</el-radio-button>
            <el-radio-button label="system">系统通知</el-radio-button>
            <el-radio-button label="homework">作业提醒</el-radio-button>
            <el-radio-button label="ai">AI 助手</el-radio-button>
          </el-radio-group>
          <el-button type="primary" plain size="small" @click="markAllRead">
            <el-icon><Check /></el-icon>
            全部已读
          </el-button>
        </div>
      </el-card>

      <div class="notification-list">
        <div 
          v-for="item in filteredNotifications" 
          :key="item.id"
          class="notification-item"
          :class="{ unread: !item.read }"
        >
          <div class="notification-icon" :class="item.type">
            <el-icon>
              <component :is="getIcon(item.type)" />
            </el-icon>
          </div>
          <div class="notification-content">
            <div class="notification-header">
              <span class="notification-title">{{ item.title }}</span>
              <span class="notification-time">{{ item.time }}</span>
            </div>
            <p class="notification-message">{{ item.message }}</p>
          </div>
          <div class="notification-actions">
            <el-button v-if="!item.read" text size="small" @click="markRead(item.id)">
              标记已读
            </el-button>
          </div>
        </div>
      </div>

      <el-empty v-if="!filteredNotifications.length" description="暂无通知" :image-size="120" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { ElMessage } from 'element-plus'
import { Bell, Check, Setting, Tickets, MagicStick } from '@element-plus/icons-vue'

interface Notification {
  id: number
  type: 'system' | 'homework' | 'ai'
  title: string
  message: string
  time: string
  read: boolean
}

const filterType = ref('all')

const notifications = ref<Notification[]>([
  {
    id: 1,
    type: 'system',
    title: '系统升级通知',
    message: '系统将于今晚22:00进行升级维护，预计持续30分钟，请提前保存工作内容。',
    time: '2024-01-15 14:30',
    read: false
  },
  {
    id: 2,
    type: 'homework',
    title: '作业提交提醒',
    message: '一年级(1)班有15名学生尚未提交今日数学作业，请及时督促。',
    time: '2024-01-15 11:20',
    read: false
  },
  {
    id: 3,
    type: 'ai',
    title: 'AI 助手建议',
    message: '根据最近作业批改数据分析，建议加强"分数运算"知识点的练习。',
    time: '2024-01-15 10:00',
    read: true
  },
  {
    id: 4,
    type: 'system',
    title: '新功能上线',
    message: '学情分析功能已上线，欢迎体验全新的数据可视化分析工具。',
    time: '2024-01-14 16:00',
    read: true
  },
  {
    id: 5,
    type: 'homework',
    title: '批改完成通知',
    message: '您上传的50份作业已全部批改完成，点击查看详细批改结果。',
    time: '2024-01-14 15:30',
    read: true
  }
])

const filteredNotifications = computed(() => {
  if (filterType.value === 'all') {
    return notifications.value
  }
  return notifications.value.filter(item => item.type === filterType.value)
})

const getIcon = (type: string) => {
  const iconMap: Record<string, any> = {
    system: Setting,
    homework: Tickets,
    ai: MagicStick
  }
  return iconMap[type] || Bell
}

const markRead = (id: number) => {
  const notification = notifications.value.find(item => item.id === id)
  if (notification) {
    notification.read = true
    ElMessage.success('已标记为已读')
  }
}

const markAllRead = () => {
  notifications.value.forEach(item => {
    item.read = true
  })
  ElMessage.success('已全部标记为已读')
}
</script>

<style scoped lang="scss">
.notifications-page {
  max-width: 900px;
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

.content-section {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-lg);
}

.filter-card {
  border: none;
  border-radius: var(--radius-lg);

  :deep(.el-card__body) {
    padding: var(--spacing-md);
  }
}

.filter-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.notification-list {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-md);
}

.notification-item {
  display: flex;
  align-items: flex-start;
  gap: var(--spacing-md);
  padding: var(--spacing-lg);
  background: var(--color-bg-card);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  transition: all var(--transition-base);

  &:hover {
    box-shadow: var(--shadow-md);
  }

  &.unread {
    background: var(--color-primary-subtle);
    border-left: 4px solid var(--color-primary);
  }

  .notification-icon {
    width: 44px;
    height: 44px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: var(--radius-md);
    font-size: 20px;
    flex-shrink: 0;

    &.system {
      background: var(--color-info-subtle);
      color: var(--color-info);
    }

    &.homework {
      background: var(--color-warning-subtle);
      color: var(--color-warning);
    }

    &.ai {
      background: var(--color-success-subtle);
      color: var(--color-success);
    }
  }

  .notification-content {
    flex: 1;
    min-width: 0;

    .notification-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: var(--spacing-xs);

      .notification-title {
        font-size: var(--font-size-base);
        font-weight: 600;
        color: var(--color-text-primary);
      }

      .notification-time {
        font-size: var(--font-size-xs);
        color: var(--color-text-tertiary);
      }
    }

    .notification-message {
      font-size: var(--font-size-sm);
      color: var(--color-text-secondary);
      line-height: 1.6;
    }
  }

  .notification-actions {
    flex-shrink: 0;
  }
}
</style>
