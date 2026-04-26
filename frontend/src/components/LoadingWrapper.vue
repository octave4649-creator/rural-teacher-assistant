<template>
  <div class="loading-wrapper" v-if="loading">
    <div class="loading-content">
      <LoadingSpinner :size="spinnerSize" :text="text" />
    </div>
  </div>
  <slot v-else></slot>
</template>

<script setup lang="ts">
interface Props {
  loading: boolean
  text?: string
  fullscreen?: boolean
  size?: 'small' | 'default' | 'large'
}

const props = withDefaults(defineProps<Props>(), {
  text: '加载中...',
  fullscreen: false,
  size: 'default'
})

const spinnerSize = props.size
</script>

<style scoped lang="scss">
.loading-wrapper {
  position: relative;
  min-height: 100px;

  .loading-content {
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 40px;
  }
}
</style>
