<template>
  <div class="performance-monitor" v-if="showPanel">
    <div class="monitor-header" @click="toggleExpand">
      <span class="monitor-title">性能监控</span>
      <el-icon :class="{ expanded: isExpanded }"><ArrowDown /></el-icon>
    </div>
    <div class="monitor-content" v-show="isExpanded">
      <div class="metric-item">
        <span class="metric-label">FP:</span>
        <span class="metric-value">{{ metrics.firstPaint }}ms</span>
      </div>
      <div class="metric-item">
        <span class="metric-label">FCP:</span>
        <span class="metric-value">{{ metrics.firstContentfulPaint }}ms</span>
      </div>
      <div class="metric-item">
        <span class="metric-label">LCP:</span>
        <span class="metric-value">{{ metrics.largestContentfulPaint }}ms</span>
      </div>
      <div class="metric-item">
        <span class="metric-label">TTFB:</span>
        <span class="metric-value">{{ metrics.timeToFirstByte }}ms</span>
      </div>
      <div class="metric-item">
        <span class="metric-label">CLS:</span>
        <span class="metric-value">{{ metrics.cumulativeLayoutShift.toFixed(3) }}</span>
      </div>
      <div class="metric-item">
        <span class="metric-label">FID:</span>
        <span class="metric-value">{{ metrics.firstInputDelay }}ms</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ArrowDown } from '@element-plus/icons-vue'

interface PerformanceMetrics {
  firstPaint: number
  firstContentfulPaint: number
  largestContentfulPaint: number
  timeToFirstByte: number
  cumulativeLayoutShift: number
  firstInputDelay: number
}

const showPanel = ref(false)
const isExpanded = ref(false)

const metrics = reactive<PerformanceMetrics>({
  firstPaint: 0,
  firstContentfulPaint: 0,
  largestContentfulPaint: 0,
  timeToFirstByte: 0,
  cumulativeLayoutShift: 0,
  firstInputDelay: 0
})

const toggleExpand = () => {
  isExpanded.value = !isExpanded.value
}

const collectPerformanceMetrics = () => {
  if (!window.performance) return

  const performance = window.performance

  const navigation = performance.getEntriesByType('navigation')[0] as PerformanceNavigationTiming
  if (navigation) {
    metrics.timeToFirstByte = navigation.responseStart
  }

  const paintEntries = performance.getEntriesByType('paint')
  paintEntries.forEach((entry) => {
    if (entry.name === 'first-paint') {
      metrics.firstPaint = entry.startTime
    } else if (entry.name === 'first-contentful-paint') {
      metrics.firstContentfulPaint = entry.startTime
    }
  })

  const lcpEntries = performance.getEntriesByType('largest-contentful-paint')
  if (lcpEntries.length > 0) {
    metrics.largestContentfulPaint = lcpEntries[lcpEntries.length - 1].startTime
  }

  const clsEntries = performance.getEntriesByType('layout-shift')
  if (clsEntries.length > 0) {
    let cls = 0
    clsEntries.forEach((entry: any) => {
      if (!entry.hadRecentInput) {
        cls += entry.value
      }
    })
    metrics.cumulativeLayoutShift = cls
  }
}

const collectFID = () => {
  if ('PerformanceObserver' in window) {
    try {
      const fidObserver = new PerformanceObserver((list) => {
        for (const entry of list.getEntries()) {
          const event = entry as any
          metrics.firstInputDelay = event.processingStart - event.startTime
        }
      })
      fidObserver.observe({ type: 'first-input', buffered: true })
    } catch (e) {
      console.warn('FID not supported')
    }
  }
}

onMounted(() => {
  if (import.meta.env.DEV) {
    showPanel.value = true
  }

  if (document.readyState === 'complete') {
    collectPerformanceMetrics()
  } else {
    window.addEventListener('load', collectPerformanceMetrics)
  }

  collectFID()
})
</script>

<style scoped lang="scss">
.performance-monitor {
  position: fixed;
  bottom: 20px;
  right: 20px;
  background: var(--color-bg-card, #fff);
  border: 1px solid var(--color-border, #e4e7ed);
  border-radius: 8px;
  box-shadow: var(--shadow-md);
  z-index: 9999;
  font-size: 12px;
  min-width: 180px;
}

.monitor-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 12px;
  cursor: pointer;
  background: var(--color-primary);
  color: white;
  border-radius: 8px 8px 0 0;

  .monitor-title {
    font-weight: 500;
  }

  .el-icon {
    transition: transform 0.3s;

    &.expanded {
      transform: rotate(180deg);
    }
  }
}

.monitor-content {
  padding: 12px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.metric-item {
  display: flex;
  justify-content: space-between;
  align-items: center;

  .metric-label {
    color: var(--color-text-secondary, #606266);
  }

  .metric-value {
    font-weight: 500;
    font-family: monospace;
  }
}
</style>
