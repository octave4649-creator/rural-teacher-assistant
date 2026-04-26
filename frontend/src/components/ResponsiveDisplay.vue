<template>
  <div class="responsive-container">
    <slot v-if="showContent" />
    <div v-else class="responsive-fallback">
      <slot name="fallback">
        <div class="fallback-content">
          <el-icon :size="48" class="fallback-icon"><component :icon="fallbackIcon" /></el-icon>
          <p class="fallback-text">{{ fallbackText }}</p>
        </div>
      </slot>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useWindowSize } from './useUtils'

interface Props {
  minWidth?: number
  maxWidth?: number
  minHeight?: number
  maxHeight?: number
  showOn?: 'mobile' | 'tablet' | 'desktop' | 'all'
  hideOn?: 'mobile' | 'tablet' | 'desktop' | 'all'
  fallbackText?: string
  fallbackIcon?: any
}

const props = withDefaults(defineProps<Props>(), {
  minWidth: 0,
  maxWidth: Infinity,
  minHeight: 0,
  maxHeight: Infinity,
  showOn: 'all',
  hideOn: 'all',
  fallbackText: '当前屏幕尺寸不支持显示此内容',
  fallbackIcon: 'Monitor'
})

const windowSize = useWindowSize()

const showContent = computed(() => {
  const { width, height, isMobile, isTablet, isDesktop } = windowSize.value

  if (width < props.minWidth || width > props.maxWidth) return false
  if (height < props.minHeight || height > props.maxHeight) return false

  if (props.showOn === 'mobile' && !isMobile) return false
  if (props.showOn === 'tablet' && !isTablet) return false
  if (props.showOn === 'desktop' && !isDesktop) return false

  if (props.hideOn === 'mobile' && isMobile) return false
  if (props.hideOn === 'tablet' && isTablet) return false
  if (props.hideOn === 'desktop' && isDesktop) return false

  return true
})
</script>

<style scoped lang="scss">
.responsive-container {
  width: 100%;
}

.responsive-fallback {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 200px;
  padding: 24px;
}

.fallback-content {
  text-align: center;
  color: var(--color-text-secondary, #999);
}

.fallback-icon {
  margin-bottom: 16px;
  color: var(--color-text-tertiary, #ccc);
}

.fallback-text {
  font-size: 14px;
  margin: 0;
}
</style>
