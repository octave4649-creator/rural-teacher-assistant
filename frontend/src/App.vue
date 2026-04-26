<template>
  <div id="app">
    <el-config-provider :locale="zhCn">
      <router-view v-slot="{ Component, route }">
        <component :is="Component" :key="route.fullPath" />
      </router-view>
    </el-config-provider>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import zhCn from 'element-plus/dist/locale/zh-cn.mjs'
import { useTheme } from '@/composables/useTheme'
import { useGlobalShortcuts } from '@/composables/useKeyboardShortcuts'

const { initTheme } = useTheme()
useGlobalShortcuts()

onMounted(() => {
  initTheme()
})
</script>

<style lang="scss">
#app {
  width: 100%;
  min-height: 100vh;
  background-color: var(--color-bg-page);
  transition: background-color 0.3s ease;
}

.dark {
  color-scheme: dark;
  
  .el-card {
    --el-card-bg-color: var(--color-bg-card);
    --el-card-border-color: var(--color-border);
  }
  
  .el-input__wrapper {
    background-color: var(--color-bg-secondary);
    box-shadow: 0 0 0 1px var(--color-border) inset;
  }
  
  .el-button {
    --el-button-bg-color: var(--color-bg-secondary);
    --el-button-border-color: var(--color-border);
    --el-button-text-color: var(--color-text-primary);
  }
  
  .el-dropdown-menu {
    background-color: var(--color-bg-card);
    border-color: var(--color-border);
  }
  
  .el-dropdown-menu__item {
    color: var(--color-text-primary);
    
    &:hover {
      background-color: var(--color-bg-secondary);
    }
  }
}
</style>
