<template>
  <div class="loading-spinner" :class="[size, { centered: centered }]">
    <div class="spinner" :style="{ width: spinnerSize, height: spinnerSize }">
      <svg viewBox="0 0 50 50">
        <circle
          cx="25"
          cy="25"
          r="20"
          fill="none"
          stroke-width="4"
        />
      </svg>
    </div>
    <span v-if="text" class="loading-text">{{ text }}</span>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'

interface Props {
  size?: 'small' | 'default' | 'large'
  text?: string
  centered?: boolean
}

const props = withDefaults(defineProps<Props>(), {
  size: 'default',
  text: '',
  centered: false
})

const spinnerSize = computed(() => {
  const sizeMap = {
    small: '24px',
    default: '40px',
    large: '60px'
  }
  return sizeMap[props.size]
})
</script>

<style scoped lang="scss">
.loading-spinner {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;

  &.centered {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
  }

  &.small .spinner {
    width: 24px;
    height: 24px;
  }

  &.large .spinner {
    width: 60px;
    height: 60px;
  }
}

.spinner {
  animation: rotate 1.5s linear infinite;

  svg {
    width: 100%;
    height: 100%;
  }

  circle {
    stroke: var(--color-primary, #409eff);
    stroke-linecap: round;
    stroke-dasharray: 90, 150;
    stroke-dashoffset: 0;
    animation: dash 1.5s ease-in-out infinite;
  }
}

.loading-text {
  font-size: 14px;
  color: var(--color-text-secondary, #606266);
}

@keyframes rotate {
  100% {
    transform: rotate(360deg);
  }
}

@keyframes dash {
  0% {
    stroke-dasharray: 1, 150;
    stroke-dashoffset: 0;
  }
  50% {
    stroke-dasharray: 90, 150;
    stroke-dashoffset: -35;
  }
  100% {
    stroke-dasharray: 90, 150;
    stroke-dashoffset: -124;
  }
}
</style>
