<template>
  <div class="lazy-image" :class="{ loaded: isLoaded, error: hasError }">
    <img
      v-if="shouldShow"
      :src="currentSrc"
      :alt="alt"
      @load="handleLoad"
      @error="handleError"
      :style="imageStyle"
      class="lazy-image__img"
    />
    <div v-else class="lazy-image__placeholder" :style="placeholderStyle">
      <slot name="placeholder">
        <div class="placeholder-content">
          <el-icon v-if="loading" class="loading-icon"><Loading /></el-icon>
          <el-icon v-else-if="hasError" class="error-icon"><PictureFilled /></el-icon>
        </div>
      </slot>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted, watch } from 'vue'
import { Loading, PictureFilled } from '@element-plus/icons-vue'

interface Props {
  src: string
  alt?: string
  placeholder?: string
  errorSrc?: string
  lazy?: boolean
  width?: string | number
  height?: string | number
  fit?: 'contain' | 'cover' | 'fill' | 'none' | 'scale-down'
  threshold?: number
}

const props = withDefaults(defineProps<Props>(), {
  alt: '',
  lazy: true,
  fit: 'cover',
  threshold: 100
})

const isVisible = ref(!props.lazy)
const isLoaded = ref(false)
const hasError = ref(false)
const loading = ref(true)

const currentSrc = computed(() => {
  if (hasError.value && props.errorSrc) {
    return props.errorSrc
  }
  return props.src
})

const imageStyle = computed(() => ({
  objectFit: props.fit,
  opacity: isLoaded.value ? 1 : 0
}))

const placeholderStyle = computed(() => ({
  width: typeof props.width === 'number' ? `${props.width}px` : props.width,
  height: typeof props.height === 'number' ? `${props.height}px` : props.height
}))

const shouldShow = computed(() => {
  if (!props.lazy) return true
  return isVisible.value
})

let observer: IntersectionObserver | null = null

const handleLoad = () => {
  loading.value = false
  isLoaded.value = true
}

const handleError = () => {
  loading.value = false
  hasError.value = true
}

const setupObserver = () => {
  if (!props.lazy || !('IntersectionObserver' in window)) {
    isVisible.value = true
    return
  }

  observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          isVisible.value = true
          observer?.disconnect()
        }
      })
    },
    {
      rootMargin: `${props.threshold}px`
    }
  )

  const element = document.querySelector('.lazy-image')
  if (element) {
    observer.observe(element)
  }
}

watch(() => props.src, () => {
  isLoaded.value = false
  hasError.value = false
  loading.value = true
})

onMounted(() => {
  setupObserver()
})

onUnmounted(() => {
  observer?.disconnect()
})
</script>

<style scoped lang="scss">
.lazy-image {
  position: relative;
  display: inline-block;
  overflow: hidden;

  &__img {
    width: 100%;
    height: 100%;
    transition: opacity 0.3s ease;
  }

  &__placeholder {
    display: flex;
    align-items: center;
    justify-content: center;
    background-color: var(--color-bg-secondary, #f5f5f5);
    min-height: 100px;
  }
}

.placeholder-content {
  display: flex;
  align-items: center;
  justify-content: center;
}

.loading-icon {
  font-size: 24px;
  color: var(--color-text-secondary, #999);
  animation: spin 1s linear infinite;
}

.error-icon {
  font-size: 32px;
  color: var(--color-text-tertiary, #ccc);
}

@keyframes spin {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}
</style>
