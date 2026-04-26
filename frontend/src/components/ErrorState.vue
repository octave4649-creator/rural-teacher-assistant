<template>
  <div class="error-state" :class="[type]">
    <div class="error-icon">
      <el-icon :size="iconSize"><component :is="icon" /></el-icon>
    </div>
    <div class="error-title">{{ title }}</div>
    <div class="error-description" v-if="description">{{ description }}</div>
    <div class="error-details" v-if="showDetails && error">
      <pre>{{ error.message || error }}</pre>
    </div>
    <div class="error-action">
      <slot name="action">
        <el-button :type="buttonType" @click="handleRetry" v-if="showRetry">
          {{ retryText }}
        </el-button>
        <el-button @click="handleBack" v-if="showBack">
          {{ backText }}
        </el-button>
      </slot>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { 
  WarningFilled, 
  ConnectionError, 
  DocumentDelete, 
  Time,
  Lock
} from '@element-plus/icons-vue'

interface Props {
  type?: 'network' | 'server' | 'not-found' | 'permission' | 'timeout' | 'default'
  title?: string
  description?: string
  error?: Error | string
  showDetails?: boolean
  showRetry?: boolean
  showBack?: boolean
  retryText?: string
  backText?: string
}

const props = withDefaults(defineProps<Props>(), {
  type: 'default',
  title: '',
  description: '',
  error: undefined,
  showDetails: false,
  showRetry: true,
  showBack: true,
  retryText: '重试',
  backText: '返回首页'
})

const emit = defineEmits(['retry', 'back'])

const iconMap: Record<string, any> = {
  network: ConnectionError,
  server: WarningFilled,
  'not-found': DocumentDelete,
  permission: Lock,
  timeout: Time,
  default: WarningFilled
}

const icon = computed(() => iconMap[props.type] || WarningFilled)

const iconSize = 80

const titleMap: Record<string, string> = {
  network: '网络连接失败',
  server: '服务器错误',
  'not-found': '页面不存在',
  permission: '无权访问',
  timeout: '请求超时',
  default: '出错了'
}

const descriptionMap: Record<string, string> = {
  network: '请检查您的网络连接后重试',
  server: '服务器暂时无法处理您的请求，请稍后重试',
  'not-found': '您访问的页面不存在或已被删除',
  permission: '您没有权限访问此页面',
  timeout: '请求超时，请检查网络后重试',
  default: '发生了未知错误，请稍后重试'
}

const computedTitle = computed(() => props.title || titleMap[props.type])
const computedDescription = computed(() => props.description || descriptionMap[props.type])

const buttonType = computed(() => {
  const typeMap: Record<string, any> = {
    network: 'primary',
    server: 'warning',
    'not-found': 'primary',
    permission: 'primary',
    timeout: 'primary',
    default: 'primary'
  }
  return typeMap[props.type] || 'primary'
})

const handleRetry = () => {
  emit('retry')
}

const handleBack = () => {
  emit('back')
}
</script>

<style scoped lang="scss">
.error-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60px 20px;
  text-align: center;

  .error-icon {
    margin-bottom: 24px;
    color: var(--color-text-tertiary, #c0c4cc);
  }

  .error-title {
    font-size: 20px;
    font-weight: 600;
    color: var(--color-text-primary, #303133);
    margin-bottom: 12px;
  }

  .error-description {
    font-size: 14px;
    color: var(--color-text-secondary, #909399);
    max-width: 400px;
    margin-bottom: 24px;
    line-height: 1.6;
  }

  .error-details {
    background: var(--color-bg-secondary, #f5f7fa);
    padding: 16px;
    border-radius: 8px;
    margin-bottom: 24px;
    max-width: 500px;
    width: 100%;
    text-align: left;
    overflow-x: auto;

    pre {
      margin: 0;
      font-size: 12px;
      font-family: monospace;
      color: var(--color-danger, #f56c6c);
      white-space: pre-wrap;
      word-break: break-all;
    }
  }

  .error-action {
    display: flex;
    gap: 12px;
  }

  &.network .error-icon {
    color: var(--color-primary, #409eff);
  }

  &.server .error-icon {
    color: var(--color-warning, #e6a23c);
  }

  &.permission .error-icon {
    color: var(--color-danger, #f56c6c);
  }

  &.timeout .error-icon {
    color: var(--color-info, #909399);
  }

  &.not-found .error-icon {
    color: var(--color-text-tertiary, #c0c4cc);
  }
}
</style>
