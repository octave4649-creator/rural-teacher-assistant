<template>
  <div class="error-boundary">
    <slot v-if="!hasError" />
    <div v-else class="error-container">
      <div class="error-content">
        <el-icon :size="64" class="error-icon">
          <WarningFilled />
        </el-icon>
        <h2 class="error-title">页面出错了</h2>
        <p class="error-message">{{ errorMessage }}</p>
        <div class="error-actions">
          <el-button type="primary" @click="handleRetry">
            <el-icon><RefreshRight /></el-icon>
            重试
          </el-button>
          <el-button @click="handleBack">
            <el-icon><Back /></el-icon>
            返回
          </el-button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onErrorCaptured } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { WarningFilled, RefreshRight, Back } from '@element-plus/icons-vue'

interface Props {
  fallbackMessage?: string
}

const props = withDefaults(defineProps<Props>(), {
  fallbackMessage: '抱歉，页面发生了错误，请稍后重试'
})

const router = useRouter()
const hasError = ref(false)
const errorMessage = ref('')

onErrorCaptured((err: Error) => {
  console.error('Error captured:', err)
  hasError.value = true
  errorMessage.value = props.fallbackMessage
  return false
})

const handleRetry = () => {
  hasError.value = false
  errorMessage.value = ''
  window.location.reload()
}

const handleBack = () => {
  router.back()
}
</script>

<style scoped lang="scss">
.error-boundary {
  width: 100%;
  min-height: 100%;
}

.error-container {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 400px;
  padding: 40px 20px;
}

.error-content {
  text-align: center;
  max-width: 400px;
}

.error-icon {
  color: var(--el-color-warning);
  margin-bottom: 24px;
}

.error-title {
  font-size: 20px;
  font-weight: 600;
  color: var(--el-text-color-primary);
  margin: 0 0 12px;
}

.error-message {
  font-size: 14px;
  color: var(--el-text-color-regular);
  margin: 0 0 32px;
  line-height: 1.6;
}

.error-actions {
  display: flex;
  gap: 16px;
  justify-content: center;
}
</style>
